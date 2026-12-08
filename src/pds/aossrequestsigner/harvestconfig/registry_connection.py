# /Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/registry_connection.py
# -*- coding: utf-8 -*-
# PyXB bindings for NM:e92452c8d3e28a9e27abfc9994d2007779e7f4c9
# Generated 2026-12-08 14:00:02.792571 by PyXB version 1.2.6 using Python 3.13.1.final.0
# Namespace AbsentNamespace0
from __future__ import unicode_literals

import io
import sys

import pyxb.binding.saxer
import pyxb.utils.domutils
import pyxb.utils.six as _six
import pyxb.utils.utility
# Unique identifier for bindings created at the same time
_GenerationUID = pyxb.utils.utility.UniqueIdentifier('urn:uuid:345d98b5-e2ea-4c05-b74e-693d322daf69')

# Version of PyXB used to generate the bindings
_PyXBVersion = '1.2.6'

# A holder for module-level binding classes so we can access them from
# inside class definitions where property names may conflict.
_module_typeBindings = pyxb.utils.utility.Object()

# Import bindings for namespaces imported into schema
import pyxb.binding.datatypes

# NOTE: All namespace declarations are reserved within the binding
Namespace = pyxb.namespace.CreateAbsentNamespace()
Namespace.configureCategories(['typeBinding', 'elementBinding'])

def CreateFromDocument (xml_text, fallback_namespace=None, location_base=None, default_namespace=None):
    """Parse the given XML and use the document element to create a
    Python instance.

    @param xml_text An XML document.  This should be data (Python 2
    str or Python 3 bytes), or a text (Python 2 unicode or Python 3
    str) in the L{pyxb._InputEncoding} encoding.

    @keyword fallback_namespace An absent L{pyxb.Namespace} instance
    to use for unqualified names when there is no default namespace in
    scope.  If unspecified or C{None}, the namespace of the module
    containing this function will be used, if it is an absent
    namespace.

    @keyword location_base: An object to be recorded as the base of all
    L{pyxb.utils.utility.Location} instances associated with events and
    objects handled by the parser.  You might pass the URI from which
    the document was obtained.

    @keyword default_namespace An alias for @c fallback_namespace used
    in PyXB 1.1.4 through 1.2.6.  It behaved like a default namespace
    only for absent namespaces.
    """

    if pyxb.XMLStyle_saxer != pyxb._XMLStyle:
        dom = pyxb.utils.domutils.StringToDOM(xml_text)
        return CreateFromDOM(dom.documentElement)
    if fallback_namespace is None:
        fallback_namespace = default_namespace
    if fallback_namespace is None:
        fallback_namespace = Namespace.fallbackNamespace()
    saxer = pyxb.binding.saxer.make_parser(fallback_namespace=fallback_namespace, location_base=location_base)
    handler = saxer.getContentHandler()
    xmld = xml_text
    if isinstance(xmld, _six.text_type):
        xmld = xmld.encode(pyxb._InputEncoding)
    saxer.parse(io.BytesIO(xmld))
    instance = handler.rootObject()
    return instance

def CreateFromDOM (node, fallback_namespace=None, default_namespace=None):
    """Create a Python instance from the given DOM node.
    The node tag must correspond to an element declaration in this module.

    @deprecated: Forcing use of DOM interface is unnecessary; use L{CreateFromDocument}."""
    if fallback_namespace is None:
        fallback_namespace = default_namespace
    if fallback_namespace is None:
        fallback_namespace = Namespace.fallbackNamespace()
    return pyxb.binding.basis.element.AnyCreateFromDOM(node, fallback_namespace)


# Atomic simple type: sdk_version_enum
class sdk_version_enum (pyxb.binding.datatypes.positiveInteger, pyxb.binding.basis.enumeration_mixin):

    """An atomic simple type."""

    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'sdk_version_enum')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 104, 2)
    _Documentation = None
sdk_version_enum._CF_enumeration = pyxb.binding.facets.CF_enumeration(enum_prefix=None, value_datatype=sdk_version_enum)
sdk_version_enum._CF_enumeration.addEnumeration(unicode_value='1', tag=None)
sdk_version_enum._CF_enumeration.addEnumeration(unicode_value='2', tag=None)
sdk_version_enum._InitializeFacetMap(sdk_version_enum._CF_enumeration)
Namespace.addCategoryObject('typeBinding', 'sdk_version_enum', sdk_version_enum)
_module_typeBindings.sdk_version_enum = sdk_version_enum

# Complex type cognito_type with content type SIMPLE
class cognito_type (pyxb.binding.basis.complexTypeDefinition):
    """
        Currently, cognito to serverless opensearh requires three bits of
        information:
          1. clientID: magic ID which must be given and is not a secret but
             sure looks like one
          3. endpoint: the endpoint for serverless opensearch
          2. @gateway: an endpoint that exchanges the cognito authentication
                       to an IAM role used for access control with serverless
                       opensearch on AWS
          3. @IDP: the cognito authentication endpoint that exchanges the
                   username/password to a set of tokens used by the gateway.
      """
    _TypeDefinition = pyxb.binding.datatypes.normalizedString
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_SIMPLE
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'cognito_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 29, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.normalizedString

    # Attribute endpoint uses Python identifier endpoint
    __endpoint = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'endpoint'), 'endpoint', '__AbsentNamespace0_cognito_type_endpoint', pyxb.binding.datatypes.normalizedString)
    __endpoint._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 46, 8)
    __endpoint._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 46, 8)

    endpoint = property(__endpoint.value, __endpoint.set, None, None)


    # Attribute gateway uses Python identifier gateway
    __gateway = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'gateway'), 'gateway', '__AbsentNamespace0_cognito_type_gateway', pyxb.binding.datatypes.normalizedString)
    __gateway._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 47, 8)
    __gateway._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 47, 8)

    gateway = property(__gateway.value, __gateway.set, None, None)


    # Attribute IDP uses Python identifier IDP
    __IDP = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'IDP'), 'IDP', '__AbsentNamespace0_cognito_type_IDP', pyxb.binding.datatypes.normalizedString, unicode_default='https://cognito-idp.us-west-2.amazonaws.com')
    __IDP._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 48, 8)
    __IDP._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 48, 8)

    IDP = property(__IDP.value, __IDP.set, None, None)

    _ElementMap.update({

    })
    _AttributeMap.update({
        __endpoint.name() : __endpoint,
        __gateway.name() : __gateway,
        __IDP.name() : __IDP
    })
_module_typeBindings.cognito_type = cognito_type
Namespace.addCategoryObject('typeBinding', 'cognito_type', cognito_type)


# Complex type ec2_type with content type SIMPLE
class ec2_type (pyxb.binding.basis.complexTypeDefinition):
    """
        EC2 instances that have their IAM roles setup to match the cognito
        information when instantiated can use TCP/IP to share their credentials
        directly with their subprocess. They have no need to contact cognito
        nor the application gateway. They need only get the credentials from the
        EC2 instance.

        The value of this element should be the URL. For instance, these two
        URLs would normally resolve the same:

        https://localhost:54321/AWS_CONTAINER_CREDENTIALS_RELATIVE_URI
        https://127.0.0.1:54321/AWS_CONTAINER_CREDENTIALS_RELATIVE_URI
      """
    _TypeDefinition = pyxb.binding.datatypes.normalizedString
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_SIMPLE
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'ec2_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 81, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.normalizedString

    # Attribute endpoint uses Python identifier endpoint
    __endpoint = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'endpoint'), 'endpoint', '__AbsentNamespace0_ec2_type_endpoint', pyxb.binding.datatypes.normalizedString)
    __endpoint._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 99, 8)
    __endpoint._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 99, 8)

    endpoint = property(__endpoint.value, __endpoint.set, None, None)

    _ElementMap.update({

    })
    _AttributeMap.update({
        __endpoint.name() : __endpoint
    })
_module_typeBindings.ec2_type = ec2_type
Namespace.addCategoryObject('typeBinding', 'ec2_type', ec2_type)


# Complex type [anonymous] with content type ELEMENT_ONLY
class CTD_ANON (pyxb.binding.basis.complexTypeDefinition):
    """
          This terrible construct is so that xjc can autodetect this as the
          root node for processing. Many things would be better but this is
          the most workable solution especially if the making of the binding
          code is automated in the pom. The only other real solution is to
          modify one of the classes generated by hand.
        """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_ELEMENT_ONLY
    _Abstract = False
    _ExpandedName = None
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 112, 4)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Element cognitoClientId uses Python identifier cognitoClientId
    __cognitoClientId = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'cognitoClientId'), 'cognitoClientId', '__AbsentNamespace0_CTD_ANON_cognitoClientId', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 135, 8), )


    cognitoClientId = property(__cognitoClientId.value, __cognitoClientId.set, None, None)


    # Element ec2_credential_url uses Python identifier ec2_credential_url
    __ec2_credential_url = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'ec2_credential_url'), 'ec2_credential_url', '__AbsentNamespace0_CTD_ANON_ec2_credential_url', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 136, 8), )


    ec2_credential_url = property(__ec2_credential_url.value, __ec2_credential_url.set, None, None)


    # Element server_url uses Python identifier server_url
    __server_url = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'server_url'), 'server_url', '__AbsentNamespace0_CTD_ANON_server_url', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 137, 8), )


    server_url = property(__server_url.value, __server_url.set, None, None)


    # Attribute index uses Python identifier index
    __index = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'index'), 'index', '__AbsentNamespace0_CTD_ANON_index', pyxb.binding.datatypes.normalizedString, unicode_default='registry')
    __index._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 139, 6)
    __index._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 139, 6)

    index = property(__index.value, __index.set, None, None)

    _ElementMap.update({
        __cognitoClientId.name() : __cognitoClientId,
        __ec2_credential_url.name() : __ec2_credential_url,
        __server_url.name() : __server_url
    })
    _AttributeMap.update({
        __index.name() : __index
    })
_module_typeBindings.CTD_ANON = CTD_ANON


# Complex type direct_type with content type SIMPLE
class direct_type (pyxb.binding.basis.complexTypeDefinition):
    """
        Currently, connecting to an opensearch service directly requires just
        two pieces of information:
          1. URL: the URL to directly contact an opensearch instance and its
                  API to include authentication
          2. @trustSelfSigned: when running locally for testing or development
                               it is often necessary to use self signed
                               certificates. Setting this option to true
                               will all for self signed certificates.

        An optional 3rd piece of information @sdk is the Java SDK version to use
        for the connection. The traditional SDK is 1. The newer SDK 2 was
        introduced with the serverless opensearch development and beyond can
        also be used. The default is 2 as we are deprecating the use of 1.
      """
    _TypeDefinition = pyxb.binding.datatypes.normalizedString
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_SIMPLE
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'direct_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 54, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.normalizedString

    # Attribute sdk uses Python identifier sdk
    __sdk = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'sdk'), 'sdk', '__AbsentNamespace0_direct_type_sdk', _module_typeBindings.sdk_version_enum, unicode_default='2')
    __sdk._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 74, 8)
    __sdk._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 74, 8)

    sdk = property(__sdk.value, __sdk.set, None, None)


    # Attribute trust_self_signed uses Python identifier trust_self_signed
    __trust_self_signed = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'trust_self_signed'), 'trust_self_signed', '__AbsentNamespace0_direct_type_trust_self_signed', pyxb.binding.datatypes.boolean, unicode_default='false')
    __trust_self_signed._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 75, 8)
    __trust_self_signed._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 75, 8)

    trust_self_signed = property(__trust_self_signed.value, __trust_self_signed.set, None, None)

    _ElementMap.update({

    })
    _AttributeMap.update({
        __sdk.name() : __sdk,
        __trust_self_signed.name() : __trust_self_signed
    })
_module_typeBindings.direct_type = direct_type
Namespace.addCategoryObject('typeBinding', 'direct_type', direct_type)


registry_connection = pyxb.binding.basis.element(pyxb.namespace.ExpandedName(Namespace, 'registry_connection'), CTD_ANON, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 111, 2))
Namespace.addCategoryObject('elementBinding', registry_connection.name().localName(), registry_connection)



CTD_ANON._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'cognitoClientId'), cognito_type, scope=CTD_ANON, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 135, 8)))

CTD_ANON._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'ec2_credential_url'), ec2_type, scope=CTD_ANON, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 136, 8)))

CTD_ANON._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'server_url'), direct_type, scope=CTD_ANON, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 137, 8)))

def _BuildAutomaton ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton
    del _BuildAutomaton
    import pyxb.utils.fac as fac

    counters = set()
    states = []
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(CTD_ANON._UseForTag(pyxb.namespace.ExpandedName(None, 'cognitoClientId')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 135, 8))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(CTD_ANON._UseForTag(pyxb.namespace.ExpandedName(None, 'ec2_credential_url')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 136, 8))
    st_1 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_1)
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(CTD_ANON._UseForTag(pyxb.namespace.ExpandedName(None, 'server_url')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/registry-connection.xsd', 137, 8))
    st_2 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_2)
    transitions = []
    st_0._set_transitionSet(transitions)
    transitions = []
    st_1._set_transitionSet(transitions)
    transitions = []
    st_2._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=None)
CTD_ANON._Automaton = _BuildAutomaton()
