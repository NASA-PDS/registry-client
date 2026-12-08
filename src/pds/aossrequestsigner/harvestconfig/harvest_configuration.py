# /Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/harvest_configuration.py
# -*- coding: utf-8 -*-
# PyXB bindings for NM:e92452c8d3e28a9e27abfc9994d2007779e7f4c9
# Generated 2026-12-08 14:00:00.974538 by PyXB version 1.2.6 using Python 3.13.1.final.0
# Namespace AbsentNamespace0
from __future__ import unicode_literals

import io
import sys

import pyxb.binding.saxer
import pyxb.utils.domutils
import pyxb.utils.six as _six
import pyxb.utils.utility
# Unique identifier for bindings created at the same time
_GenerationUID = pyxb.utils.utility.UniqueIdentifier('urn:uuid:37584f9c-21f0-4108-824c-cb99196fceec')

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


# Complex type autogen_fields_type with content type ELEMENT_ONLY
class autogen_fields_type (pyxb.binding.basis.complexTypeDefinition):
    """
        Determines how items found in the products should be indexed in the
        registry. Do not define this tag for normal, expected behavior.
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_ELEMENT_ONLY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'autogen_fields_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 29, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Element classFilter uses Python identifier classFilter
    __classFilter = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'classFilter'), 'classFilter', '__AbsentNamespace0_autogen_fields_type_classFilter', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 37, 6), )


    classFilter = property(__classFilter.value, __classFilter.set, None, None)


    # Attribute generate uses Python identifier generate
    __generate = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'generate'), 'generate', '__AbsentNamespace0_autogen_fields_type_generate', pyxb.binding.datatypes.boolean, unicode_default='true')
    __generate._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 39, 4)
    __generate._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 39, 4)

    generate = property(__generate.value, __generate.set, None, None)

    _ElementMap.update({
        __classFilter.name() : __classFilter
    })
    _AttributeMap.update({
        __generate.name() : __generate
    })
_module_typeBindings.autogen_fields_type = autogen_fields_type
Namespace.addCategoryObject('typeBinding', 'autogen_fields_type', autogen_fields_type)


# Complex type bundle_type with content type ELEMENT_ONLY
class bundle_type (pyxb.binding.basis.complexTypeDefinition):
    """
        Describe the bundle to be processed.

        @dir: must supply the directory that contains the bundle XML file
        @versions: a comma separated list of values but "all", the default,
                   will ingest all versions.

        collection: list of collections to include but if not specified, then
                    all collections found and referenced by the bundle will be
                    included.
        product: list of product directories. Reason???
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_ELEMENT_ONLY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'bundle_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 42, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Element collection uses Python identifier collection
    __collection = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'collection'), 'collection', '__AbsentNamespace0_bundle_type_collection', True, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 58, 6), )


    collection = property(__collection.value, __collection.set, None, None)


    # Element product uses Python identifier product
    __product = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'product'), 'product', '__AbsentNamespace0_bundle_type_product', True, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 60, 6), )


    product = property(__product.value, __product.set, None, None)


    # Attribute dir uses Python identifier dir
    __dir = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'dir'), 'dir', '__AbsentNamespace0_bundle_type_dir', pyxb.binding.datatypes.normalizedString, required=True)
    __dir._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 63, 4)
    __dir._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 63, 4)

    dir = property(__dir.value, __dir.set, None, None)


    # Attribute versions uses Python identifier versions
    __versions = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'versions'), 'versions', '__AbsentNamespace0_bundle_type_versions', pyxb.binding.datatypes.normalizedString, unicode_default='all')
    __versions._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 64, 4)
    __versions._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 64, 4)

    versions = property(__versions.value, __versions.set, None, None)

    _ElementMap.update({
        __collection.name() : __collection,
        __product.name() : __product
    })
    _AttributeMap.update({
        __dir.name() : __dir,
        __versions.name() : __versions
    })
_module_typeBindings.bundle_type = bundle_type
Namespace.addCategoryObject('typeBinding', 'bundle_type', bundle_type)


# Complex type bundles_type with content type ELEMENT_ONLY
class bundles_type (pyxb.binding.basis.complexTypeDefinition):
    """
        Unnecessary object to keep legacy format.
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_ELEMENT_ONLY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'bundles_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 67, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Element bundle uses Python identifier bundle
    __bundle = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'bundle'), 'bundle', '__AbsentNamespace0_bundles_type_bundle', True, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 74, 6), )


    bundle = property(__bundle.value, __bundle.set, None, None)

    _ElementMap.update({
        __bundle.name() : __bundle
    })
    _AttributeMap.update({

    })
_module_typeBindings.bundles_type = bundles_type
Namespace.addCategoryObject('typeBinding', 'bundles_type', bundles_type)


# Complex type collection_type with content type EMPTY
class collection_type (pyxb.binding.basis.complexTypeDefinition):
    """
        The collection's LID or LIDVID.

        DEV notes:

        Unfortunately, cannot define mutually exclusive attributes
        without schematron and trying to avoid schematron.

        It may be better to ditch either lid or lidvid then if :: is found
        treat it as lidvid otherwise lid. Doing that would allow for the
        attribute lid as required but accept lidvids.
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_EMPTY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'collection_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 78, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Attribute lid uses Python identifier lid
    __lid = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'lid'), 'lid', '__AbsentNamespace0_collection_type_lid', pyxb.binding.datatypes.normalizedString, unicode_default='')
    __lid._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 93, 4)
    __lid._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 93, 4)

    lid = property(__lid.value, __lid.set, None, None)


    # Attribute lidvid uses Python identifier lidvid
    __lidvid = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'lidvid'), 'lidvid', '__AbsentNamespace0_collection_type_lidvid', pyxb.binding.datatypes.normalizedString, unicode_default='')
    __lidvid._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 94, 4)
    __lidvid._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 94, 4)

    lidvid = property(__lidvid.value, __lidvid.set, None, None)

    _ElementMap.update({

    })
    _AttributeMap.update({
        __lid.name() : __lid,
        __lidvid.name() : __lidvid
    })
_module_typeBindings.collection_type = collection_type
Namespace.addCategoryObject('typeBinding', 'collection_type', collection_type)


# Complex type dirs_type with content type ELEMENT_ONLY
class dirs_type (pyxb.binding.basis.complexTypeDefinition):
    """
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_ELEMENT_ONLY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'dirs_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 97, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Element path uses Python identifier path
    __path = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'path'), 'path', '__AbsentNamespace0_dirs_type_path', True, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 103, 6), )


    path = property(__path.value, __path.set, None, None)

    _ElementMap.update({
        __path.name() : __path
    })
    _AttributeMap.update({

    })
_module_typeBindings.dirs_type = dirs_type
Namespace.addCategoryObject('typeBinding', 'dirs_type', dirs_type)


# Complex type file_info_type with content type ELEMENT_ONLY
class file_info_type (pyxb.binding.basis.complexTypeDefinition):
    """
        Used to rename file locations from a local space to the install space.
        For instance, change /home/username/pdsfiles to
        https://public.space.com/pdsfiles,

        @processDataFiles:
        @storeJsonLabels:
        @storeLabels:
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_ELEMENT_ONLY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'file_info_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 107, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Element fileRef uses Python identifier fileRef
    __fileRef = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'fileRef'), 'fileRef', '__AbsentNamespace0_file_info_type_fileRef', True, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 120, 6), )


    fileRef = property(__fileRef.value, __fileRef.set, None, None)


    # Attribute processDataFiles uses Python identifier processDataFiles
    __processDataFiles = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'processDataFiles'), 'processDataFiles', '__AbsentNamespace0_file_info_type_processDataFiles', pyxb.binding.datatypes.boolean, unicode_default='true')
    __processDataFiles._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 122, 4)
    __processDataFiles._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 122, 4)

    processDataFiles = property(__processDataFiles.value, __processDataFiles.set, None, None)


    # Attribute storeJsonLabels uses Python identifier storeJsonLabels
    __storeJsonLabels = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'storeJsonLabels'), 'storeJsonLabels', '__AbsentNamespace0_file_info_type_storeJsonLabels', pyxb.binding.datatypes.boolean, unicode_default='true')
    __storeJsonLabels._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 123, 4)
    __storeJsonLabels._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 123, 4)

    storeJsonLabels = property(__storeJsonLabels.value, __storeJsonLabels.set, None, None)


    # Attribute storeLabels uses Python identifier storeLabels
    __storeLabels = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'storeLabels'), 'storeLabels', '__AbsentNamespace0_file_info_type_storeLabels', pyxb.binding.datatypes.boolean, unicode_default='true')
    __storeLabels._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 124, 4)
    __storeLabels._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 124, 4)

    storeLabels = property(__storeLabels.value, __storeLabels.set, None, None)

    _ElementMap.update({
        __fileRef.name() : __fileRef
    })
    _AttributeMap.update({
        __processDataFiles.name() : __processDataFiles,
        __storeJsonLabels.name() : __storeJsonLabels,
        __storeLabels.name() : __storeLabels
    })
_module_typeBindings.file_info_type = file_info_type
Namespace.addCategoryObject('typeBinding', 'file_info_type', file_info_type)


# Complex type file_ref_type with content type EMPTY
class file_ref_type (pyxb.binding.basis.complexTypeDefinition):
    """
        Describe the prefix of the filename to replace with new content.

        @replacePrefix: the string to find in the filename starting with the
                        first character of the filename (no regex or globbing)
        @with: the replacement content

        Example:
           filename = /home/username/pdsfiles/someproduct.xml
           replacePrefix = /home/username/pdsfiles
           with = https://public.com/pdsfiles/root

           After this fileRef is used, filename would be:
              https://public.com/pdsfiles/root/someproduct.xml
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_EMPTY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'file_ref_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 127, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Attribute replacePrefix uses Python identifier replacePrefix
    __replacePrefix = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'replacePrefix'), 'replacePrefix', '__AbsentNamespace0_file_ref_type_replacePrefix', pyxb.binding.datatypes.normalizedString, required=True)
    __replacePrefix._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 145, 4)
    __replacePrefix._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 145, 4)

    replacePrefix = property(__replacePrefix.value, __replacePrefix.set, None, None)


    # Attribute with uses Python identifier with_
    __with = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'with'), 'with_', '__AbsentNamespace0_file_ref_type_with', pyxb.binding.datatypes.normalizedString, required=True)
    __with._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 147, 4)
    __with._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 147, 4)

    with_ = property(__with.value, __with.set, None, None)

    _ElementMap.update({

    })
    _AttributeMap.update({
        __replacePrefix.name() : __replacePrefix,
        __with.name() : __with
    })
_module_typeBindings.file_ref_type = file_ref_type
Namespace.addCategoryObject('typeBinding', 'file_ref_type', file_ref_type)


# Complex type files_type with content type ELEMENT_ONLY
class files_type (pyxb.binding.basis.complexTypeDefinition):
    """
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_ELEMENT_ONLY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'files_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 150, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Element manifest uses Python identifier manifest
    __manifest = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'manifest'), 'manifest', '__AbsentNamespace0_files_type_manifest', True, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 156, 6), )


    manifest = property(__manifest.value, __manifest.set, None, None)

    _ElementMap.update({
        __manifest.name() : __manifest
    })
    _AttributeMap.update({

    })
_module_typeBindings.files_type = files_type
Namespace.addCategoryObject('typeBinding', 'files_type', files_type)


# Complex type filter_type with content type ELEMENT_ONLY
class filter_type (pyxb.binding.basis.complexTypeDefinition):
    """
        A simple container to hold two lists of strings, One for inclusion and
        the other for exclusion,
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_ELEMENT_ONLY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'filter_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 160, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Element exclude uses Python identifier exclude
    __exclude = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'exclude'), 'exclude', '__AbsentNamespace0_filter_type_exclude', True, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 168, 6), )


    exclude = property(__exclude.value, __exclude.set, None, None)


    # Element include uses Python identifier include
    __include = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'include'), 'include', '__AbsentNamespace0_filter_type_include', True, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 170, 6), )


    include = property(__include.value, __include.set, None, None)

    _ElementMap.update({
        __exclude.name() : __exclude,
        __include.name() : __include
    })
    _AttributeMap.update({

    })
_module_typeBindings.filter_type = filter_type
Namespace.addCategoryObject('typeBinding', 'filter_type', filter_type)


# Complex type harvest_configuration_type with content type ELEMENT_ONLY
class harvest_configuration_type (pyxb.binding.basis.complexTypeDefinition):
    """
        These are the basic options for the harvest configuration file.


        autogenFields: should not be used except in development testing
        load: tells where and how to harvest PDS4 labels
        fileInfo: option allowing filename prefixes to be replaced
        productFilter: should not be used except in development testing
        registry: define the server harvest should use
        xpathMaps: allow constraints in the PDS4 label to control harvesting
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_ELEMENT_ONLY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'harvest_configuration_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 175, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Element autogenFields uses Python identifier autogenFields
    __autogenFields = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'autogenFields'), 'autogenFields', '__AbsentNamespace0_harvest_configuration_type_autogenFields', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 190, 6), )


    autogenFields = property(__autogenFields.value, __autogenFields.set, None, None)


    # Element load uses Python identifier load
    __load = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'load'), 'load', '__AbsentNamespace0_harvest_configuration_type_load', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 192, 6), )


    load = property(__load.value, __load.set, None, None)


    # Element fileInfo uses Python identifier fileInfo
    __fileInfo = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'fileInfo'), 'fileInfo', '__AbsentNamespace0_harvest_configuration_type_fileInfo', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 193, 6), )


    fileInfo = property(__fileInfo.value, __fileInfo.set, None, None)


    # Element productFilter uses Python identifier productFilter
    __productFilter = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'productFilter'), 'productFilter', '__AbsentNamespace0_harvest_configuration_type_productFilter', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 194, 6), )


    productFilter = property(__productFilter.value, __productFilter.set, None, None)


    # Element registry uses Python identifier registry
    __registry = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'registry'), 'registry', '__AbsentNamespace0_harvest_configuration_type_registry', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 195, 6), )


    registry = property(__registry.value, __registry.set, None, None)


    # Element xpathMaps uses Python identifier xpathMaps
    __xpathMaps = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'xpathMaps'), 'xpathMaps', '__AbsentNamespace0_harvest_configuration_type_xpathMaps', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 196, 6), )


    xpathMaps = property(__xpathMaps.value, __xpathMaps.set, None, None)

    _ElementMap.update({
        __autogenFields.name() : __autogenFields,
        __load.name() : __load,
        __fileInfo.name() : __fileInfo,
        __productFilter.name() : __productFilter,
        __registry.name() : __registry,
        __xpathMaps.name() : __xpathMaps
    })
    _AttributeMap.update({

    })
_module_typeBindings.harvest_configuration_type = harvest_configuration_type
Namespace.addCategoryObject('typeBinding', 'harvest_configuration_type', harvest_configuration_type)


# Complex type load_type with content type ELEMENT_ONLY
class load_type (pyxb.binding.basis.complexTypeDefinition):
    """
        DEV notes:

        Had to bury this one deeper because cannot have a choice in an all.
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_ELEMENT_ONLY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'load_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 200, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Element bundles uses Python identifier bundles
    __bundles = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'bundles'), 'bundles', '__AbsentNamespace0_load_type_bundles', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 209, 6), )


    bundles = property(__bundles.value, __bundles.set, None, None)


    # Element directories uses Python identifier directories
    __directories = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'directories'), 'directories', '__AbsentNamespace0_load_type_directories', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 210, 6), )


    directories = property(__directories.value, __directories.set, None, None)


    # Element files uses Python identifier files
    __files = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'files'), 'files', '__AbsentNamespace0_load_type_files', False, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 211, 6), )


    files = property(__files.value, __files.set, None, None)

    _ElementMap.update({
        __bundles.name() : __bundles,
        __directories.name() : __directories,
        __files.name() : __files
    })
    _AttributeMap.update({

    })
_module_typeBindings.load_type = load_type
Namespace.addCategoryObject('typeBinding', 'load_type', load_type)


# Complex type product_type with content type EMPTY
class product_type (pyxb.binding.basis.complexTypeDefinition):
    """
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_EMPTY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'product_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 215, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Attribute dir uses Python identifier dir
    __dir = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'dir'), 'dir', '__AbsentNamespace0_product_type_dir', pyxb.binding.datatypes.normalizedString, required=True)
    __dir._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 220, 4)
    __dir._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 220, 4)

    dir = property(__dir.value, __dir.set, None, None)

    _ElementMap.update({

    })
    _AttributeMap.update({
        __dir.name() : __dir
    })
_module_typeBindings.product_type = product_type
Namespace.addCategoryObject('typeBinding', 'product_type', product_type)


# Complex type references_type with content type EMPTY
class references_type (pyxb.binding.basis.complexTypeDefinition):
    """
        Seems like a forgotten idea
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_EMPTY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'references_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 223, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Attribute primaryOnly uses Python identifier primaryOnly
    __primaryOnly = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'primaryOnly'), 'primaryOnly', '__AbsentNamespace0_references_type_primaryOnly', pyxb.binding.datatypes.boolean, unicode_default='false')
    __primaryOnly._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 229, 4)
    __primaryOnly._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 229, 4)

    primaryOnly = property(__primaryOnly.value, __primaryOnly.set, None, None)

    _ElementMap.update({

    })
    _AttributeMap.update({
        __primaryOnly.name() : __primaryOnly
    })
_module_typeBindings.references_type = references_type
Namespace.addCategoryObject('typeBinding', 'references_type', references_type)


# Complex type registry_type with content type SIMPLE
class registry_type (pyxb.binding.basis.complexTypeDefinition):
    """
        Define the connection to the registry, security for the connection, and
        the index within the registry. The value of this tag is a pointer to
        a registry connection like app://known/direct/localhost.xml or
        app://known/cognito/first_test.xml

        @auth: a java property file containing a username and password
       """
    _TypeDefinition = pyxb.binding.datatypes.normalizedString
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_SIMPLE
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'registry_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 232, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.normalizedString

    # Attribute auth uses Python identifier auth
    __auth = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'auth'), 'auth', '__AbsentNamespace0_registry_type_auth', pyxb.binding.datatypes.normalizedString, required=True)
    __auth._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 245, 8)
    __auth._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 245, 8)

    auth = property(__auth.value, __auth.set, None, None)

    _ElementMap.update({

    })
    _AttributeMap.update({
        __auth.name() : __auth
    })
_module_typeBindings.registry_type = registry_type
Namespace.addCategoryObject('typeBinding', 'registry_type', registry_type)


# Complex type xpath_map_type with content type EMPTY
class xpath_map_type (pyxb.binding.basis.complexTypeDefinition):
    """
        Point at an xpath file to apply against PDS4 labels. If @rootElement
        is the default value, then the xpath file will be applied to labels.
        Otherwise only those labels with matching @rootElement will have the
        xpath file applied.

        @filePath: location of the xpath file
        @rootElement: name of the root element to apply xpath file with default
                      being all.
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_EMPTY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'xpath_map_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 250, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Attribute filePath uses Python identifier filePath
    __filePath = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'filePath'), 'filePath', '__AbsentNamespace0_xpath_map_type_filePath', pyxb.binding.datatypes.normalizedString, required=True)
    __filePath._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 263, 4)
    __filePath._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 263, 4)

    filePath = property(__filePath.value, __filePath.set, None, None)


    # Attribute rootElement uses Python identifier rootElement
    __rootElement = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'rootElement'), 'rootElement', '__AbsentNamespace0_xpath_map_type_rootElement', pyxb.binding.datatypes.normalizedString, unicode_default='')
    __rootElement._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 264, 4)
    __rootElement._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 264, 4)

    rootElement = property(__rootElement.value, __rootElement.set, None, None)

    _ElementMap.update({

    })
    _AttributeMap.update({
        __filePath.name() : __filePath,
        __rootElement.name() : __rootElement
    })
_module_typeBindings.xpath_map_type = xpath_map_type
Namespace.addCategoryObject('typeBinding', 'xpath_map_type', xpath_map_type)


# Complex type xpath_maps_type with content type ELEMENT_ONLY
class xpath_maps_type (pyxb.binding.basis.complexTypeDefinition):
    """
        The xpaths to apply to PDS4 labels for determining harvesting.
      """
    _TypeDefinition = None
    _ContentTypeTag = pyxb.binding.basis.complexTypeDefinition._CT_ELEMENT_ONLY
    _Abstract = False
    _ExpandedName = pyxb.namespace.ExpandedName(Namespace, 'xpath_maps_type')
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 267, 2)
    _ElementMap = {}
    _AttributeMap = {}
    # Base type is pyxb.binding.datatypes.anyType

    # Element xpathMap uses Python identifier xpathMap
    __xpathMap = pyxb.binding.content.ElementDeclaration(pyxb.namespace.ExpandedName(None, 'xpathMap'), 'xpathMap', '__AbsentNamespace0_xpath_maps_type_xpathMap', True, pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 274, 6), )


    xpathMap = property(__xpathMap.value, __xpathMap.set, None, None)


    # Attribute baseDir uses Python identifier baseDir
    __baseDir = pyxb.binding.content.AttributeUse(pyxb.namespace.ExpandedName(None, 'baseDir'), 'baseDir', '__AbsentNamespace0_xpath_maps_type_baseDir', pyxb.binding.datatypes.normalizedString, required=True)
    __baseDir._DeclarationLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 276, 4)
    __baseDir._UseLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 276, 4)

    baseDir = property(__baseDir.value, __baseDir.set, None, None)

    _ElementMap.update({
        __xpathMap.name() : __xpathMap
    })
    _AttributeMap.update({
        __baseDir.name() : __baseDir
    })
_module_typeBindings.xpath_maps_type = xpath_maps_type
Namespace.addCategoryObject('typeBinding', 'xpath_maps_type', xpath_maps_type)


# Complex type [anonymous] with content type ELEMENT_ONLY
class CTD_ANON (harvest_configuration_type):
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
    _XSDLocation = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 281, 4)
    _ElementMap = harvest_configuration_type._ElementMap.copy()
    _AttributeMap = harvest_configuration_type._AttributeMap.copy()
    # Base type is harvest_configuration_type

    # Element autogenFields (autogenFields) inherited from harvest_configuration_type

    # Element load (load) inherited from harvest_configuration_type

    # Element fileInfo (fileInfo) inherited from harvest_configuration_type

    # Element productFilter (productFilter) inherited from harvest_configuration_type

    # Element registry (registry) inherited from harvest_configuration_type

    # Element xpathMaps (xpathMaps) inherited from harvest_configuration_type
    _ElementMap.update({

    })
    _AttributeMap.update({

    })
_module_typeBindings.CTD_ANON = CTD_ANON


harvest = pyxb.binding.basis.element(pyxb.namespace.ExpandedName(Namespace, 'harvest'), CTD_ANON, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 280, 2))
Namespace.addCategoryObject('elementBinding', harvest.name().localName(), harvest)



autogen_fields_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'classFilter'), filter_type, scope=autogen_fields_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 37, 6)))

def _BuildAutomaton ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton
    del _BuildAutomaton
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 37, 6))
    counters.add(cc_0)
    states = []
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_0, False))
    symbol = pyxb.binding.content.ElementUse(autogen_fields_type._UseForTag(pyxb.namespace.ExpandedName(None, 'classFilter')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 37, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
        fac.UpdateInstruction(cc_0, True) ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, True, containing_state=None)
autogen_fields_type._Automaton = _BuildAutomaton()




bundle_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'collection'), collection_type, scope=bundle_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 58, 6)))

bundle_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'product'), product_type, scope=bundle_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 60, 6)))

def _BuildAutomaton_ ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_
    del _BuildAutomaton_
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=None, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 58, 6))
    counters.add(cc_0)
    cc_1 = fac.CounterCondition(min=0, max=None, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 60, 6))
    counters.add(cc_1)
    states = []
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_0, False))
    symbol = pyxb.binding.content.ElementUse(bundle_type._UseForTag(pyxb.namespace.ExpandedName(None, 'collection')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 58, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_1, False))
    symbol = pyxb.binding.content.ElementUse(bundle_type._UseForTag(pyxb.namespace.ExpandedName(None, 'product')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 60, 6))
    st_1 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_1)
    transitions = []
    transitions.append(fac.Transition(st_0, [
        fac.UpdateInstruction(cc_0, True) ]))
    transitions.append(fac.Transition(st_1, [
        fac.UpdateInstruction(cc_0, False) ]))
    st_0._set_transitionSet(transitions)
    transitions = []
    transitions.append(fac.Transition(st_1, [
        fac.UpdateInstruction(cc_1, True) ]))
    st_1._set_transitionSet(transitions)
    return fac.Automaton(states, counters, True, containing_state=None)
bundle_type._Automaton = _BuildAutomaton_()




bundles_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'bundle'), bundle_type, scope=bundles_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 74, 6)))

def _BuildAutomaton_2 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_2
    del _BuildAutomaton_2
    import pyxb.utils.fac as fac

    counters = set()
    states = []
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(bundles_type._UseForTag(pyxb.namespace.ExpandedName(None, 'bundle')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 74, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
         ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=None)
bundles_type._Automaton = _BuildAutomaton_2()




dirs_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'path'), pyxb.binding.datatypes.normalizedString, scope=dirs_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 103, 6)))

def _BuildAutomaton_3 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_3
    del _BuildAutomaton_3
    import pyxb.utils.fac as fac

    counters = set()
    states = []
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(dirs_type._UseForTag(pyxb.namespace.ExpandedName(None, 'path')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 103, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
         ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=None)
dirs_type._Automaton = _BuildAutomaton_3()




file_info_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'fileRef'), file_ref_type, scope=file_info_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 120, 6)))

def _BuildAutomaton_4 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_4
    del _BuildAutomaton_4
    import pyxb.utils.fac as fac

    counters = set()
    states = []
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(file_info_type._UseForTag(pyxb.namespace.ExpandedName(None, 'fileRef')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 120, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
         ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=None)
file_info_type._Automaton = _BuildAutomaton_4()




files_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'manifest'), pyxb.binding.datatypes.normalizedString, scope=files_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 156, 6)))

def _BuildAutomaton_5 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_5
    del _BuildAutomaton_5
    import pyxb.utils.fac as fac

    counters = set()
    states = []
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(files_type._UseForTag(pyxb.namespace.ExpandedName(None, 'manifest')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 156, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
         ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=None)
files_type._Automaton = _BuildAutomaton_5()




filter_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'exclude'), pyxb.binding.datatypes.normalizedString, scope=filter_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 168, 6)))

filter_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'include'), pyxb.binding.datatypes.normalizedString, scope=filter_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 170, 6)))

def _BuildAutomaton_6 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_6
    del _BuildAutomaton_6
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=None, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 168, 6))
    counters.add(cc_0)
    cc_1 = fac.CounterCondition(min=0, max=None, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 170, 6))
    counters.add(cc_1)
    states = []
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_0, False))
    symbol = pyxb.binding.content.ElementUse(filter_type._UseForTag(pyxb.namespace.ExpandedName(None, 'exclude')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 168, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_1, False))
    symbol = pyxb.binding.content.ElementUse(filter_type._UseForTag(pyxb.namespace.ExpandedName(None, 'include')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 170, 6))
    st_1 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_1)
    transitions = []
    transitions.append(fac.Transition(st_0, [
        fac.UpdateInstruction(cc_0, True) ]))
    transitions.append(fac.Transition(st_1, [
        fac.UpdateInstruction(cc_0, False) ]))
    st_0._set_transitionSet(transitions)
    transitions = []
    transitions.append(fac.Transition(st_1, [
        fac.UpdateInstruction(cc_1, True) ]))
    st_1._set_transitionSet(transitions)
    return fac.Automaton(states, counters, True, containing_state=None)
filter_type._Automaton = _BuildAutomaton_6()




harvest_configuration_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'autogenFields'), autogen_fields_type, scope=harvest_configuration_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 190, 6)))

harvest_configuration_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'load'), load_type, scope=harvest_configuration_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 192, 6)))

harvest_configuration_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'fileInfo'), file_info_type, scope=harvest_configuration_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 193, 6)))

harvest_configuration_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'productFilter'), filter_type, scope=harvest_configuration_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 194, 6)))

harvest_configuration_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'registry'), registry_type, scope=harvest_configuration_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 195, 6)))

harvest_configuration_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'xpathMaps'), xpath_maps_type, scope=harvest_configuration_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 196, 6)))

def _BuildAutomaton_8 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_8
    del _BuildAutomaton_8
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 190, 6))
    counters.add(cc_0)
    states = []
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_0, False))
    symbol = pyxb.binding.content.ElementUse(harvest_configuration_type._UseForTag(pyxb.namespace.ExpandedName(None, 'autogenFields')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 190, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
        fac.UpdateInstruction(cc_0, True) ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, True, containing_state=st_0)

def _BuildAutomaton_9 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_9
    del _BuildAutomaton_9
    import pyxb.utils.fac as fac

    counters = set()
    states = []
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(harvest_configuration_type._UseForTag(pyxb.namespace.ExpandedName(None, 'load')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 192, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=st_0)

def _BuildAutomaton_10 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_10
    del _BuildAutomaton_10
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 193, 6))
    counters.add(cc_0)
    states = []
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_0, False))
    symbol = pyxb.binding.content.ElementUse(harvest_configuration_type._UseForTag(pyxb.namespace.ExpandedName(None, 'fileInfo')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 193, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
        fac.UpdateInstruction(cc_0, True) ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, True, containing_state=st_0)

def _BuildAutomaton_11 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_11
    del _BuildAutomaton_11
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 194, 6))
    counters.add(cc_0)
    states = []
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_0, False))
    symbol = pyxb.binding.content.ElementUse(harvest_configuration_type._UseForTag(pyxb.namespace.ExpandedName(None, 'productFilter')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 194, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
        fac.UpdateInstruction(cc_0, True) ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, True, containing_state=st_0)

def _BuildAutomaton_12 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_12
    del _BuildAutomaton_12
    import pyxb.utils.fac as fac

    counters = set()
    states = []
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(harvest_configuration_type._UseForTag(pyxb.namespace.ExpandedName(None, 'registry')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 195, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=st_0)

def _BuildAutomaton_13 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_13
    del _BuildAutomaton_13
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 196, 6))
    counters.add(cc_0)
    states = []
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_0, False))
    symbol = pyxb.binding.content.ElementUse(harvest_configuration_type._UseForTag(pyxb.namespace.ExpandedName(None, 'xpathMaps')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 196, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
        fac.UpdateInstruction(cc_0, True) ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, True, containing_state=st_0)

def _BuildAutomaton_7 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_7
    del _BuildAutomaton_7
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 190, 6))
    counters.add(cc_0)
    cc_1 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 193, 6))
    counters.add(cc_1)
    cc_2 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 194, 6))
    counters.add(cc_2)
    cc_3 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 196, 6))
    counters.add(cc_3)
    states = []
    sub_automata = []
    sub_automata.append(_BuildAutomaton_8())
    sub_automata.append(_BuildAutomaton_9())
    sub_automata.append(_BuildAutomaton_10())
    sub_automata.append(_BuildAutomaton_11())
    sub_automata.append(_BuildAutomaton_12())
    sub_automata.append(_BuildAutomaton_13())
    final_update = set()
    symbol = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 189, 4)
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=True)
    st_0._set_subAutomata(*sub_automata)
    states.append(st_0)
    transitions = []
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=None)
harvest_configuration_type._Automaton = _BuildAutomaton_7()




load_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'bundles'), bundles_type, scope=load_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 209, 6)))

load_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'directories'), dirs_type, scope=load_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 210, 6)))

load_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'files'), files_type, scope=load_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 211, 6)))

def _BuildAutomaton_14 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_14
    del _BuildAutomaton_14
    import pyxb.utils.fac as fac

    counters = set()
    states = []
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(load_type._UseForTag(pyxb.namespace.ExpandedName(None, 'bundles')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 209, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(load_type._UseForTag(pyxb.namespace.ExpandedName(None, 'directories')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 210, 6))
    st_1 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_1)
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(load_type._UseForTag(pyxb.namespace.ExpandedName(None, 'files')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 211, 6))
    st_2 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_2)
    transitions = []
    st_0._set_transitionSet(transitions)
    transitions = []
    st_1._set_transitionSet(transitions)
    transitions = []
    st_2._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=None)
load_type._Automaton = _BuildAutomaton_14()




xpath_maps_type._AddElement(pyxb.binding.basis.element(pyxb.namespace.ExpandedName(None, 'xpathMap'), xpath_map_type, scope=xpath_maps_type, location=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 274, 6)))

def _BuildAutomaton_15 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_15
    del _BuildAutomaton_15
    import pyxb.utils.fac as fac

    counters = set()
    states = []
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(xpath_maps_type._UseForTag(pyxb.namespace.ExpandedName(None, 'xpathMap')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 274, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
         ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=None)
xpath_maps_type._Automaton = _BuildAutomaton_15()




def _BuildAutomaton_17 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_17
    del _BuildAutomaton_17
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 190, 6))
    counters.add(cc_0)
    states = []
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_0, False))
    symbol = pyxb.binding.content.ElementUse(CTD_ANON._UseForTag(pyxb.namespace.ExpandedName(None, 'autogenFields')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 190, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
        fac.UpdateInstruction(cc_0, True) ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, True, containing_state=st_0)

def _BuildAutomaton_18 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_18
    del _BuildAutomaton_18
    import pyxb.utils.fac as fac

    counters = set()
    states = []
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(CTD_ANON._UseForTag(pyxb.namespace.ExpandedName(None, 'load')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 192, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=st_0)

def _BuildAutomaton_19 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_19
    del _BuildAutomaton_19
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 193, 6))
    counters.add(cc_0)
    states = []
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_0, False))
    symbol = pyxb.binding.content.ElementUse(CTD_ANON._UseForTag(pyxb.namespace.ExpandedName(None, 'fileInfo')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 193, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
        fac.UpdateInstruction(cc_0, True) ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, True, containing_state=st_0)

def _BuildAutomaton_20 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_20
    del _BuildAutomaton_20
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 194, 6))
    counters.add(cc_0)
    states = []
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_0, False))
    symbol = pyxb.binding.content.ElementUse(CTD_ANON._UseForTag(pyxb.namespace.ExpandedName(None, 'productFilter')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 194, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
        fac.UpdateInstruction(cc_0, True) ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, True, containing_state=st_0)

def _BuildAutomaton_21 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_21
    del _BuildAutomaton_21
    import pyxb.utils.fac as fac

    counters = set()
    states = []
    final_update = set()
    symbol = pyxb.binding.content.ElementUse(CTD_ANON._UseForTag(pyxb.namespace.ExpandedName(None, 'registry')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 195, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=st_0)

def _BuildAutomaton_22 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_22
    del _BuildAutomaton_22
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 196, 6))
    counters.add(cc_0)
    states = []
    final_update = set()
    final_update.add(fac.UpdateInstruction(cc_0, False))
    symbol = pyxb.binding.content.ElementUse(CTD_ANON._UseForTag(pyxb.namespace.ExpandedName(None, 'xpathMaps')), pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 196, 6))
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=False)
    states.append(st_0)
    transitions = []
    transitions.append(fac.Transition(st_0, [
        fac.UpdateInstruction(cc_0, True) ]))
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, True, containing_state=st_0)

def _BuildAutomaton_16 ():
    # Remove this helper function from the namespace after it is invoked
    global _BuildAutomaton_16
    del _BuildAutomaton_16
    import pyxb.utils.fac as fac

    counters = set()
    cc_0 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 190, 6))
    counters.add(cc_0)
    cc_1 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 193, 6))
    counters.add(cc_1)
    cc_2 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 194, 6))
    counters.add(cc_2)
    cc_3 = fac.CounterCondition(min=0, max=1, metadata=pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 196, 6))
    counters.add(cc_3)
    states = []
    sub_automata = []
    sub_automata.append(_BuildAutomaton_17())
    sub_automata.append(_BuildAutomaton_18())
    sub_automata.append(_BuildAutomaton_19())
    sub_automata.append(_BuildAutomaton_20())
    sub_automata.append(_BuildAutomaton_21())
    sub_automata.append(_BuildAutomaton_22())
    final_update = set()
    symbol = pyxb.utils.utility.Location('/Users/jpadams/proj/pds/pdsen/workspace/registry-client/src/pds/aossrequestsigner/harvestconfig/schemas/harvest-configuration.xsd', 189, 4)
    st_0 = fac.State(symbol, is_initial=True, final_update=final_update, is_unordered_catenation=True)
    st_0._set_subAutomata(*sub_automata)
    states.append(st_0)
    transitions = []
    st_0._set_transitionSet(transitions)
    return fac.Automaton(states, counters, False, containing_state=None)
CTD_ANON._Automaton = _BuildAutomaton_16()
