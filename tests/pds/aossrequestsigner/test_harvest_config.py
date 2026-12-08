import pytest
from pds.aossrequestsigner.errors import HarvestConfigError
from pds.aossrequestsigner.errors import MissingSettingError
from pds.aossrequestsigner.harvestconfig.reader import connection_uri_to_path
from pds.aossrequestsigner.harvestconfig.reader import read_harvest_config
from pds.aossrequestsigner.harvestconfig.reader import read_properties
from pds.aossrequestsigner.utils import get_setting

HARVEST_TEMPLATE = """<harvest>
  <registry auth="{auth}">{connection}</registry>
  <load><directories><path>/path/to/data</path></directories></load>
</harvest>
"""

COGNITO_CONNECTION = """<registry_connection index="test-registry">
  <cognitoClientId endpoint="https://aoss.example.com"
                   gateway="https://gateway.example.com/prod/credentials"
                   IDP="https://idp.example.com">example-client-id</cognitoClientId>
</registry_connection>
"""


@pytest.fixture
def config_dir(tmp_path):
    (tmp_path / "connection.xml").write_text(COGNITO_CONNECTION)
    (tmp_path / "auth.properties").write_text("# credentials\nuser=example-user\npassword = example-password\n")
    return tmp_path


def write_harvest(config_dir, connection):
    path = config_dir / "harvest.xml"
    path.write_text(HARVEST_TEMPLATE.format(auth=config_dir / "auth.properties", connection=connection))
    return str(path)


def test_reads_all_values_with_file_uri(config_dir):
    settings = read_harvest_config(write_harvest(config_dir, (config_dir / "connection.xml").as_uri()))

    assert settings.index == "test-registry"
    assert settings.client_id == "example-client-id"
    assert settings.endpoint == "https://aoss.example.com"
    assert settings.gateway == "https://gateway.example.com/prod/credentials"
    assert settings.idp == "https://idp.example.com"
    assert settings.user == "example-user"
    assert settings.password == "example-password"  # pragma: allowlist secret


def test_reads_connection_given_as_relative_path(config_dir):
    settings = read_harvest_config(write_harvest(config_dir, "connection.xml"))

    assert settings.client_id == "example-client-id"


def test_direct_connection_uses_server_url(config_dir):
    (config_dir / "connection.xml").write_text(
        '<registry_connection><server_url trust_self_signed="true">https://localhost:9200</server_url>'
        "</registry_connection>"
    )

    settings = read_harvest_config(write_harvest(config_dir, "connection.xml"))

    assert settings.endpoint == "https://localhost:9200"
    assert settings.client_id is None
    assert settings.index == "registry"


def test_app_connection_is_rejected(config_dir):
    with pytest.raises(HarvestConfigError, match="app://known/cognito/test.xml"):
        read_harvest_config(write_harvest(config_dir, "app://known/cognito/test.xml"))


def test_missing_harvest_config_is_rejected(tmp_path):
    with pytest.raises(HarvestConfigError, match="harvest configuration file"):
        read_harvest_config(str(tmp_path / "missing.xml"))


def test_invalid_harvest_config_is_rejected(tmp_path):
    path = tmp_path / "harvest.xml"
    path.write_text("<harvest><unexpected/></harvest>")

    with pytest.raises(HarvestConfigError, match="Invalid harvest configuration"):
        read_harvest_config(str(path))


def test_missing_auth_file_is_rejected(config_dir):
    (config_dir / "auth.properties").unlink()

    with pytest.raises(HarvestConfigError, match="authorization file"):
        read_harvest_config(write_harvest(config_dir, "connection.xml"))


def test_connection_uri_to_path():
    assert connection_uri_to_path("file:///path/to/connection.xml") == "/path/to/connection.xml"
    assert connection_uri_to_path("/path/to/connection.xml") == "/path/to/connection.xml"


def test_read_properties(tmp_path):
    path = tmp_path / "auth.properties"
    path.write_text("! comment\n\nuser: alice\npassword=s3cret=value\nother value\n")  # pragma: allowlist secret

    assert read_properties(str(path)) == {
        "user": "alice",
        "password": "s3cret=value",  # pragma: allowlist secret
        "other": "value",
    }


def test_get_setting_prefers_environment(monkeypatch):
    monkeypatch.setenv("EXAMPLE_SETTING", "from-env")

    assert get_setting("EXAMPLE_SETTING", "from-config") == "from-env"


def test_get_setting_falls_back_to_config(monkeypatch):
    monkeypatch.delenv("EXAMPLE_SETTING", raising=False)

    assert get_setting("EXAMPLE_SETTING", "from-config") == "from-config"


def test_get_setting_missing_raises(monkeypatch):
    monkeypatch.delenv("EXAMPLE_SETTING", raising=False)

    with pytest.raises(MissingSettingError, match="EXAMPLE_SETTING"):
        get_setting("EXAMPLE_SETTING")
