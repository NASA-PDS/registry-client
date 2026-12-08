"""reader.py.

Read a PDS Harvest configuration file (and the registry connection and authorization files it references)
and expose the values registry-client needs to talk to the registry.
"""
import os
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Dict
from typing import Optional

from pds.aossrequestsigner.errors import HarvestConfigError  # type: ignore
from pds.aossrequestsigner.harvestconfig import harvest_configuration  # type: ignore
from pds.aossrequestsigner.harvestconfig import registry_connection  # type: ignore
from pyxb.exceptions_ import PyXBException


@dataclass(frozen=True)
class RegistrySettings:
    """Registry values found in a harvest configuration.

    Only the values that exist in the harvest configuration, the registry connection file and the
    authorization file are populated. Everything else is None.
    """

    index: Optional[str] = None
    user: Optional[str] = None
    password: Optional[str] = None
    client_id: Optional[str] = None
    endpoint: Optional[str] = None
    gateway: Optional[str] = None
    idp: Optional[str] = None


def connection_uri_to_path(uri: str) -> str:
    """Convert the registry connection reference of a harvest configuration to a local file path.

    Accepts ``file://`` URIs and plain filesystem paths. ``app://`` references point at resources packaged inside the
    Java harvest application and cannot be resolved here.
    """
    parsed = urllib.parse.urlparse(uri)
    if parsed.scheme in ("", "file"):
        path = urllib.request.url2pathname(parsed.path) if parsed.scheme == "file" else uri
        return os.path.expanduser(path)
    raise HarvestConfigError(
        f"Unsupported registry connection reference '{uri}': use a file:// URI or a filesystem path "
        f"to a registry connection XML file"
    )


def read_properties(path: str) -> Dict[str, str]:
    """Read a Java properties file (key=value, key:value or key value lines; # and ! comments)."""
    properties: Dict[str, str] = {}
    try:
        with open(path, encoding="utf-8") as properties_file:
            lines = properties_file.read().splitlines()
    except OSError as err:
        raise HarvestConfigError(f"Cannot read authorization file '{path}': {err}") from err

    for raw_line in lines:
        line = raw_line.strip()
        if not line or line[0] in "#!":
            continue
        separator_index = min((i for i in (line.find("="), line.find(":")) if i >= 0), default=-1)
        if separator_index < 0:
            key, _, value = line.partition(" ")
        else:
            key, value = line[:separator_index], line[separator_index + 1:]
        properties[key.strip()] = value.strip()
    return properties


def _read_xml(path: str, description: str) -> str:
    try:
        with open(path, encoding="utf-8") as xml_file:
            return xml_file.read()
    except OSError as err:
        raise HarvestConfigError(f"Cannot read {description} '{path}': {err}") from err


def _read_connection(path: str) -> Dict[str, Optional[str]]:
    try:
        connection = registry_connection.CreateFromDocument(_read_xml(path, "registry connection file"))
    except PyXBException as err:
        raise HarvestConfigError(f"Invalid registry connection file '{path}': {err}") from err

    values: Dict[str, Optional[str]] = {"index": connection.index}
    if connection.cognitoClientId is not None:
        cognito = connection.cognitoClientId
        values.update(
            client_id=cognito.value(),
            endpoint=cognito.endpoint,
            gateway=cognito.gateway,
            idp=cognito.IDP,
        )
    elif connection.server_url is not None:
        values["endpoint"] = connection.server_url.value()
    elif connection.ec2_credential_url is not None:
        values["endpoint"] = connection.ec2_credential_url.endpoint
    return values


def read_harvest_config(harvest_config_path: str) -> RegistrySettings:
    """Read the registry settings referenced by a harvest configuration file.

    Args:
        harvest_config_path: path to a harvest configuration file, e.g. ``~/.pds/registry-harvest-config-<node>.xml``

    Returns:
        The settings found in the registry connection file and authorization file the configuration points at.

    Raises:
        HarvestConfigError: a file cannot be read or parsed, or the connection reference cannot be resolved.
    """
    config_path = os.path.expanduser(harvest_config_path)
    try:
        config = harvest_configuration.CreateFromDocument(_read_xml(config_path, "harvest configuration file"))
    except PyXBException as err:
        raise HarvestConfigError(f"Invalid harvest configuration file '{config_path}': {err}") from err

    registry = config.registry
    values: Dict[str, Optional[str]] = {}

    connection_path = connection_uri_to_path(registry.value())
    if not os.path.isabs(connection_path):
        connection_path = os.path.join(os.path.dirname(os.path.abspath(config_path)), connection_path)
    values.update(_read_connection(connection_path))

    properties = read_properties(os.path.expanduser(registry.auth))
    values["user"] = properties.get("user")
    values["password"] = properties.get("password")

    return RegistrySettings(**values)
