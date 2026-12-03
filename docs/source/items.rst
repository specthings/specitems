.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2019, 2026 embedded brains GmbH & Co. KG

.. This file was automatically generated.  Do not edit it.

.. _SpecificationItems:

Specification items
###################

.. _SpecificationItemHierarchy:

Specification item hierarchy
****************************

The specification item types have the following hierarchy:

- :ref:`SpecTypeRootItemType`

  - :ref:`SpecTypeCitationGroupItemType`

  - :ref:`SpecTypeGlossaryItemType`

    - :ref:`SpecTypeGlossaryGroupItemType`

    - :ref:`SpecTypeGlossaryTermItemType`

  - :ref:`SpecTypeInlineItemType`

  - :ref:`SpecTypeLicenseItemType`

  - :ref:`SpecTypeOrganizationItemType`

  - :ref:`SpecTypePersonItemType`

  - :ref:`SpecTypeProxyItemType`

  - :ref:`SpecTypeReference`

    - :ref:`SpecTypeArticleReference`

    - :ref:`SpecTypeBookReference`

    - :ref:`SpecTypeBookletReference`

    - :ref:`SpecTypeConferenceProceedingsReference`

    - :ref:`SpecTypeInBookReference`

    - :ref:`SpecTypeInCollectionReference`

    - :ref:`SpecTypeInConferenceProceedingsReference`

    - :ref:`SpecTypeManualReference`

    - :ref:`SpecTypeMastersOrPhDThesisReference`

    - :ref:`SpecTypeMiscellaneousReference`

    - :ref:`SpecTypeTechnicalReportReference`

  - :ref:`SpecTypeReferenceLocation`

  - :ref:`SpecTypeSpecificationItemType`

  - :ref:`SpecTypeToolConfigurationItemType`

.. _SpecificationItemTypes:

Specification item types
************************

.. _SpecTypeRootItemType:

Root Item Type
==============

This is the root specification item type.

Specification items consist of a defined set of key-value pairs called
attributes. Each attribute key name shall be a :ref:`SpecTypeName`. Item
attributes may have dictionary, list, integer, floating-point number, and
string values or a combination of them. The format of items is defined by the
type hierarchy rooting in this type.

The ``type`` attribute allows a specialization into domain-specific type
hierarchies. For example, for a software specification possible type
refinements may be created to specify requirements, specializations of
requirements, interfaces, test suites, test cases, and requirement validations.

The specification items may be stored in or loaded from files in JSON or YAML
format. All explicit attributes shall be specified. The explicit attributes for
this type are:

SPDX-License-Identifier
    The attribute value shall be a :ref:`SpecTypeSPDXLicenseExpression`. It
    shall be the license of the item.

copyrights
    The attribute value shall be a list. Each list element shall be a
    :ref:`SpecTypeCopyright`. It shall be the list of copyright statements of
    the item.

enabled-by
    The attribute value shall be an :ref:`SpecTypeEnabledByExpression`. It
    shall define the conditions under which the item is enabled.

links
    The attribute value shall be a list. Each list element shall be a
    :ref:`SpecTypeLink`.

type
    The attribute value shall be a :ref:`SpecTypeName`. It shall be the item
    type. The selection of types and the level of detail depends on a
    particular standard and product model. We need enough flexibility to be in
    line with the European Cooperation for Space Standardization standard
    ECSS-E-ST-10-06 and possible future applications of other standards. This
    attribute is used for type refinements.

This type is refined by the following types:

- :ref:`SpecTypeCitationGroupItemType`

- :ref:`SpecTypeGlossaryItemType`

- :ref:`SpecTypeInlineItemType`

- :ref:`SpecTypeLicenseItemType`

- :ref:`SpecTypeOrganizationItemType`

- :ref:`SpecTypePersonItemType`

- :ref:`SpecTypeProxyItemType`

- :ref:`SpecTypeReference`

- :ref:`SpecTypeReferenceLocation`

- :ref:`SpecTypeSpecificationItemType`

- :ref:`SpecTypeToolConfigurationItemType`

.. _SpecTypeCitationGroupItemType:

Citation Group Item Type
========================

This type refines the :ref:`SpecTypeRootItemType` through the ``type``
attribute if the value is ``citation-group``. This set of attributes specifies
a citation group. Items link to the citation group through links with the
:ref:`SpecTypeCitationGroupMemberLinkRole` to become members of the group.
Items which rely on the cited areas of the members link to the citation group
through links with the :ref:`SpecTypeCitationGroupUserLinkRole`. The following
explicit attributes are mandatory:

- ``name``

- ``text``

The explicit attributes for this type are:

member-kinds
    The attribute value shall be a list of strings. It shall be the ordered
    list of the kinds which the members of the citation group may have. Each
    member shall have a kind of the list. The members of the citation group are
    ordered by their kind in the order of the list. If the attribute is not
    present, then the members may have any kind or no kind at all.

name
    The attribute value shall be a string. It shall be the human readable name
    of the citation group.

text
    The attribute value shall be a :ref:`SpecTypeTextInMySTFormat`. It shall
    describe the purpose of the citation group.

Please have a look at the following example:

.. code-block:: yaml

    SPDX-License-Identifier: CC-BY-SA-4.0 OR BSD-2-Clause
    copyrights:
    - Copyright (C) 2026 embedded brains GmbH & Co. KG
    enabled-by: true
    links: []
    member-kinds:
    - process
    - output
    name: Unit test validation
    text: |
      The validation tests generated from the action requirements test the
      software units.
    type: citation-group

.. _SpecTypeGlossaryItemType:

Glossary Item Type
==================

This type refines the :ref:`SpecTypeRootItemType` through the ``type``
attribute if the value is ``glossary``. This set of attributes specifies a
glossary item. All explicit attributes shall be specified. The explicit
attributes for this type are:

glossary-type
    The attribute value shall be a :ref:`SpecTypeName`. It shall be the
    glossary item type.

This type is refined by the following types:

- :ref:`SpecTypeGlossaryGroupItemType`

- :ref:`SpecTypeGlossaryTermItemType`

.. _SpecTypeGlossaryGroupItemType:

Glossary Group Item Type
========================

This type refines the :ref:`SpecTypeGlossaryItemType` through the
``glossary-type`` attribute if the value is ``group``. This set of attributes
specifies a glossary group. All explicit attributes shall be specified. The
explicit attributes for this type are:

name
    The attribute value shall be a string. It shall be the human readable name
    of the glossary group.

text
    The attribute value shall be a :ref:`SpecTypeTextInMySTFormat`. It shall
    state the requirement for the glossary group.

.. _SpecTypeGlossaryTermItemType:

Glossary Term Item Type
=======================

This type refines the :ref:`SpecTypeGlossaryItemType` through the
``glossary-type`` attribute if the value is ``term``. This set of attributes
specifies a glossary term. All explicit attributes shall be specified. The
explicit attributes for this type are:

term
    The attribute value shall be a string. It shall be the glossary term.

text
    The attribute value shall be a :ref:`SpecTypeTextInMySTFormat`. It shall be
    the definition of the glossary term.

.. _SpecTypeInlineItemType:

Inline Item Type
================

This type refines the :ref:`SpecTypeRootItemType` through the ``type``
attribute if the value is ``inline``. This set of attributes specifies an
inline item of a tool configuration. Generic attributes may be specified. Each
generic attribute key shall be a :ref:`SpecTypeName`. The attribute value may
have any type. The generic attributes are the attributes of the inline item.

.. _SpecTypeLicenseItemType:

License Item Type
=================

This type refines the :ref:`SpecTypeRootItemType` through the ``type``
attribute if the value is ``license``. This set of attributes specifies a
license which a work may take. The tooling uses the item to present the license
of a work. It also uses the item to list the license of a foreign part. The
following explicit attributes are mandatory:

- ``identifier``

- ``name``

- ``reproduce-text``

- ``text``

- ``uri``

The explicit attributes for this type are:

identifier
    The attribute value shall be a :ref:`SpecTypeSPDXLicenseIdentifier`. It
    shall be the SPDX license identifier of the license.

name
    The attribute value shall be a string. It shall be the full name of the
    license.

reproduce-text
    The attribute value shall be a boolean. It shall be true, if a work under
    this license shall reproduce the license text, otherwise it shall be false.
    A work which reproduces no text states the identifier and the optional uri.

text
    The attribute value shall be an optional string. If the value is present,
    then it shall be the license text. The value shall be present, if
    reproduce-text is true.

uri
    The attribute value shall be an optional string. If the value is present,
    then it shall be the uniform resource identifier of the license.

.. _SpecTypeOrganizationItemType:

Organization Item Type
======================

This type refines the :ref:`SpecTypeRootItemType` through the ``type``
attribute if the value is ``organization``. This set of attributes specifies an
organization. Items such as persons and references refer to the organization
item, so that its name is stated at one place. All explicit attributes shall be
specified. The explicit attributes for this type are:

name
    The attribute value shall be a string. It shall be the name of the
    organization.

.. _SpecTypePersonItemType:

Person Item Type
================

This type refines the :ref:`SpecTypeRootItemType` through the ``type``
attribute if the value is ``person``. This set of attributes specifies a
person. Items such as inspections, documents and references refer to the person
item, so that the data of the person is stated at one place. A change of the
item, for example a rectification or a pseudonymisation, reaches each document
which the build produces again. The item contains only the name, since the
documents need nothing more. The UID of the item shall not contain the name, so
that a pseudonymisation reaches each link to the item. Only the ``name``
attribute is mandatory. The explicit attributes for this type are:

first-name
    The attribute value shall be a string. If the attribute is present, then
    its value shall be the first names of the person, otherwise the person has
    only the name.

name
    The attribute value shall be a string. It shall be the last name of the
    person, a role, or a pseudonym. The documents refer to the person by the
    first names and this name.

.. _SpecTypeProxyItemType:

Proxy Item Type
===============

This type refines the :ref:`SpecTypeRootItemType` through the ``type``
attribute if the value is ``proxy``. Items of similar characteristics may link
to a proxy item through links with the :ref:`SpecTypeProxyMemberLinkRole`. A
proxy item resolves to the first member item which is enabled. Proxies may be
used to provide an interface with a common name and implementations which
depend on configuration options. For example, in one configuration a constant
could be a compile time constant and in another configuration it could be a
read-only object.

.. _SpecTypeReference:

Reference
=========

This type refines the :ref:`SpecTypeRootItemType` through the ``type``
attribute if the value is ``reference``. This set of attributes specifies a
reference to something with a title. The following explicit attributes are
mandatory:

- ``reference-type``

- ``title``

- ``work-hash``

- ``work-url``

The explicit attributes for this type are:

date
    The attribute value shall be a :ref:`SpecTypeDate`. It shall be the date of
    the referenced work. A work identified by a commit needs a date, since a
    change of the version control system rewrites the commit.

others
    The attribute value shall be a boolean. If the attribute is present and its
    value is true, then the list of authors of the work shall end with "and
    others".

reference-type
    The attribute value shall be a string. It shall be the reference type.

title
    The attribute value shall be a string. It shall be the title of the work.

work-base-url
    The attribute value shall be a string. It shall be the base URL of the
    referenced work. A path of a reference location or of a reference link is
    relative to this URL.

work-hash
    The attribute value shall be an :ref:`SpecTypeOptionalSHA256Digest`. If the
    value is present, then it shall be the SHA256 hash value of the referenced
    work.

work-url
    The attribute value shall be an optional string. If the value is present,
    then it shall be the URL to the referenced work.

This type is refined by the following types:

- :ref:`SpecTypeArticleReference`

- :ref:`SpecTypeBookReference`

- :ref:`SpecTypeBookletReference`

- :ref:`SpecTypeConferenceProceedingsReference`

- :ref:`SpecTypeInBookReference`

- :ref:`SpecTypeInCollectionReference`

- :ref:`SpecTypeInConferenceProceedingsReference`

- :ref:`SpecTypeManualReference`

- :ref:`SpecTypeMastersOrPhDThesisReference`

- :ref:`SpecTypeMiscellaneousReference`

- :ref:`SpecTypeTechnicalReportReference`

.. _SpecTypeArticleReference:

Article Reference
=================

This type refines the :ref:`SpecTypeReference` through the ``reference-type``
attribute if the value is ``article``. This set of attributes specifies a
reference to an article. The following explicit attributes are mandatory:

- ``journal``

- ``year``

The explicit attributes for this type are:

author
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the author or the list of
    authors of the article. The reference contributor links with the field
    ``author`` take precedence over the value.

doi
    The attribute value shall be a string. It shall be the digital object
    identifier (DOI) of the article.

journal
    The attribute value shall be a string. It shall be the name of the journal,
    magazine, report, or newspaper in which the article was published.

month
    The attribute value shall be a :ref:`SpecTypeMonth`. It shall be the month
    of publication.

note
    The attribute value shall be a string. It shall be associated miscellaneous
    information.

number
    The attribute value shall be a string. It shall be the issue number of the
    journal, magazine, or report.

pages
    The attribute value shall be a string. It shall be the page numbers on
    which the article appears.

volume
    The attribute value shall be a string. It shall be the volume number of the
    journal.

year
    The attribute value shall be a string. It shall be the year of publication.

.. _SpecTypeBookReference:

Book Reference
==============

This type refines the :ref:`SpecTypeReference` through the ``reference-type``
attribute if the value is ``book``. This set of attributes specifies a
reference to a book. Only the ``year`` attribute is mandatory. The explicit
attributes for this type are:

author
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the author or the list of
    authors of the book. The reference contributor links with the field
    ``author`` take precedence over the value.

edition
    The attribute value shall be a string. It shall be the edition of the book.

editor
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the editor or the list of
    editors of the book. The reference contributor links with the field
    ``editor`` take precedence over the value.

month
    The attribute value shall be a :ref:`SpecTypeMonth`. It shall be the month
    of publication.

note
    The attribute value shall be a string. It shall be associated miscellaneous
    information.

number
    The attribute value shall be a string. It shall be the issue number of the
    book.

publisher
    The attribute value shall be a string. If the attribute is present, then
    its value shall be the name of the publisher. The reference contributor
    links with the field ``publisher`` take precedence over the value.

series
    The attribute value shall be a string. It shall be the series of books the
    book was published.

volume
    The attribute value shall be a string. It shall be the volume of a
    multi-volume book.

year
    The attribute value shall be a string. It shall be the year of publication.

.. _SpecTypeBookletReference:

Booklet Reference
=================

This type refines the :ref:`SpecTypeReference` through the ``reference-type``
attribute if the value is ``booklet``. This set of attributes specifies a
reference to a booklet. None of the explicit attributes is mandatory, they are
all optional. The explicit attributes for this type are:

author
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the author or the list of
    authors of the booklet. The reference contributor links with the field
    ``author`` take precedence over the value.

howpublished
    The attribute value shall be a string. It shall be the publishing method.

month
    The attribute value shall be a :ref:`SpecTypeMonth`. It shall be the month
    of publication.

note
    The attribute value shall be a string. It shall be associated miscellaneous
    information.

year
    The attribute value shall be a string. It shall be the year of publication.

.. _SpecTypeConferenceProceedingsReference:

Conference Proceedings Reference
================================

This type refines the :ref:`SpecTypeReference` through the ``reference-type``
attribute if the value is ``proceedings``. This set of attributes specifies a
reference to the proceedings of a conference. Only the ``year`` attribute is
mandatory. The explicit attributes for this type are:

editor
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the editor or the list of
    editors of the conference proceedings. The reference contributor links with
    the field ``editor`` take precedence over the value.

month
    The attribute value shall be a :ref:`SpecTypeMonth`. It shall be the month
    of publication.

note
    The attribute value shall be a string. It shall be associated miscellaneous
    information.

number
    The attribute value shall be a string. It shall be the issue number of the
    conference proceedings.

organization
    The attribute value shall be a string. If the attribute is present, then
    its value shall be the associated organization. The reference contributor
    links with the field ``organization`` take precedence over the value.

publisher
    The attribute value shall be a string. If the attribute is present, then
    its value shall be the name of the publisher. The reference contributor
    links with the field ``publisher`` take precedence over the value.

series
    The attribute value shall be a string. It shall be the series of the
    conference proceedings the article was published.

volume
    The attribute value shall be a string. It shall be the volume of the
    conference proceedings.

year
    The attribute value shall be a string. It shall be the year of publication.

.. _SpecTypeInBookReference:

In Book Reference
=================

This type refines the :ref:`SpecTypeReference` through the ``reference-type``
attribute if the value is ``inbook``. This set of attributes specifies a
reference to a work in a book. The following explicit attributes are mandatory:

- ``chapter``

- ``pages``

- ``year``

The explicit attributes for this type are:

author
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the author or the list of
    authors of the book. The reference contributor links with the field
    ``author`` take precedence over the value.

chapter
    The attribute value shall be a string. It shall be the chapter number.

edition
    The attribute value shall be a string. It shall be the edition of the book.

editor
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the editor or the list of
    editors of the book. The reference contributor links with the field
    ``editor`` take precedence over the value.

month
    The attribute value shall be a :ref:`SpecTypeMonth`. It shall be the month
    of publication.

note
    The attribute value shall be a string. It shall be associated miscellaneous
    information.

number
    The attribute value shall be a string. It shall be the issue number of the
    journal, magazine, or tech-report.

pages
    The attribute value shall be a string. It shall be the page numbers,
    separated either by commas or double-hyphens.

publication-type
    The attribute value shall be a string. If the attribute is present, it
    shall be the publication type overriding the default.

publisher
    The attribute value shall be a string. If the attribute is present, then
    its value shall be the name of the publisher. The reference contributor
    links with the field ``publisher`` take precedence over the value.

series
    The attribute value shall be a string. It shall be the series of books the
    book was published.

volume
    The attribute value shall be a string. It shall be the volume of a
    multi-volume book.

year
    The attribute value shall be a string. It shall be the year of publication.

.. _SpecTypeInCollectionReference:

In Collection Reference
=======================

This type refines the :ref:`SpecTypeReference` through the ``reference-type``
attribute if the value is ``incollection``. This set of attributes specifies a
reference to a work in a book. The following explicit attributes are mandatory:

- ``booktitle``

- ``year``

The explicit attributes for this type are:

author
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the author or the list of
    authors of the book. The reference contributor links with the field
    ``author`` take precedence over the value.

booktitle
    The attribute value shall be a string. It shall be the title of the book.

chapter
    The attribute value shall be a string. It shall be the chapter number.

edition
    The attribute value shall be a string. It shall be the edition of the book.

editor
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the editor or the list of
    editors of the book. The reference contributor links with the field
    ``editor`` take precedence over the value.

month
    The attribute value shall be a :ref:`SpecTypeMonth`. It shall be the month
    of publication.

note
    The attribute value shall be a string. It shall be associated miscellaneous
    information.

number
    The attribute value shall be a string. It shall be the issue number of the
    journal, magazine, or tech-report.

pages
    The attribute value shall be a string. It shall be the page numbers,
    separated either by commas or double-hyphens.

publication-type
    The attribute value shall be a string. If the attribute is present, it
    shall be the publication type overriding the default.

publisher
    The attribute value shall be a string. If the attribute is present, then
    its value shall be the name of the publisher. The reference contributor
    links with the field ``publisher`` take precedence over the value.

series
    The attribute value shall be a string. It shall be the series of books the
    book was published.

volume
    The attribute value shall be a string. It shall be the volume of a
    multi-volume book.

year
    The attribute value shall be a string. It shall be the year of publication.

.. _SpecTypeInConferenceProceedingsReference:

In Conference Proceedings Reference
===================================

This type refines the :ref:`SpecTypeReference` through the ``reference-type``
attribute if the value is ``inproceedings``. This set of attributes specifies a
reference to an article in a conference proceedings. The following explicit
attributes are mandatory:

- ``booktitle``

- ``year``

The explicit attributes for this type are:

author
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the author or the list of
    authors of the article. The reference contributor links with the field
    ``author`` take precedence over the value.

booktitle
    The attribute value shall be a string. It shall be the title of the
    conference proceedings.

doi
    The attribute value shall be a string. It shall be the digital object
    identifier (DOI) of the article.

editor
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the editor or the list of
    editors of the article. The reference contributor links with the field
    ``editor`` take precedence over the value.

month
    The attribute value shall be a :ref:`SpecTypeMonth`. It shall be the month
    of publication.

note
    The attribute value shall be a string. It shall be associated miscellaneous
    information.

number
    The attribute value shall be a string. It shall be the issue number of the
    conference proceedings.

organization
    The attribute value shall be a string. If the attribute is present, then
    its value shall be the associated organization. The reference contributor
    links with the field ``organization`` take precedence over the value.

pages
    The attribute value shall be a string. It shall be the page numbers,
    separated either by commas or double-hyphens.

publisher
    The attribute value shall be a string. If the attribute is present, then
    its value shall be the name of the publisher. The reference contributor
    links with the field ``publisher`` take precedence over the value.

series
    The attribute value shall be a string. It shall be the series of the
    conference proceedings the article was published.

volume
    The attribute value shall be a string. It shall be the volume of the
    conference proceedings.

year
    The attribute value shall be a string. It shall be the year of publication.

.. _SpecTypeManualReference:

Manual Reference
================

This type refines the :ref:`SpecTypeReference` through the ``reference-type``
attribute if the value is ``manual``. This set of attributes specifies a
reference to a manual. None of the explicit attributes is mandatory, they are
all optional. The explicit attributes for this type are:

author
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the author or the list of
    authors of the manual. The reference contributor links with the field
    ``author`` take precedence over the value.

edition
    The attribute value shall be a string. It shall be the edition of the
    manual.

month
    The attribute value shall be a :ref:`SpecTypeMonth`. It shall be the month
    of publication.

note
    The attribute value shall be a string. It shall be associated miscellaneous
    information.

organization
    The attribute value shall be a string. If the attribute is present, then
    its value shall be the associated organization. The reference contributor
    links with the field ``organization`` take precedence over the value.

year
    The attribute value shall be a string. It shall be the year of publication.

.. _SpecTypeMastersOrPhDThesisReference:

Masters or Ph.D. Thesis Reference
=================================

This type refines the following types:

- :ref:`SpecTypeReference` through the ``reference-type`` attribute if the
  value is ``mastersthesis``

- :ref:`SpecTypeReference` through the ``reference-type`` attribute if the
  value is ``phdthesis``

This set of attributes specifies a reference to a masters or Ph.D. thesis. Only
the ``year`` attribute is mandatory. The explicit attributes for this type are:

author
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the author or the list of
    authors of the thesis. The reference contributor links with the field
    ``author`` take precedence over the value.

month
    The attribute value shall be a :ref:`SpecTypeMonth`. It shall be the month
    of publication.

note
    The attribute value shall be a string. It shall be associated miscellaneous
    information.

publication-type
    The attribute value shall be a string. If the attribute is present, it
    shall be the publication type overriding the default.

school
    The attribute value shall be a string. If the attribute is present, then
    its value shall be the school where the thesis was written. The reference
    contributor links with the field ``school`` take precedence over the value.

year
    The attribute value shall be a string. It shall be the year of publication.

.. _SpecTypeMiscellaneousReference:

Miscellaneous Reference
=======================

This type refines the :ref:`SpecTypeReference` through the ``reference-type``
attribute if the value is ``misc``. This set of attributes specifies a
reference to a work. None of the explicit attributes is mandatory, they are all
optional. The explicit attributes for this type are:

author
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the author or the list of
    authors of the work. The reference contributor links with the field
    ``author`` take precedence over the value.

howpublished
    The attribute value shall be a string. It shall be the publishing method.

month
    The attribute value shall be a :ref:`SpecTypeMonth`. It shall be the month
    of publication.

note
    The attribute value shall be a string. It shall be associated miscellaneous
    information.

year
    The attribute value shall be a string. It shall be the year of publication.

.. _SpecTypeTechnicalReportReference:

Technical Report Reference
==========================

This type refines the :ref:`SpecTypeReference` through the ``reference-type``
attribute if the value is ``techreport``. This set of attributes specifies a
reference to a technical report. Only the ``year`` attribute is mandatory. The
explicit attributes for this type are:

author
    The attribute value shall be a :ref:`SpecTypeStringOrStringList`. If the
    attribute is present, then its value shall be the author or the list of
    authors of the technical report. The reference contributor links with the
    field ``author`` take precedence over the value.

institution
    The attribute value shall be a string. If the attribute is present, then
    its value shall be the institution that was involved in the publishing. The
    reference contributor links with the field ``institution`` take precedence
    over the value.

month
    The attribute value shall be a :ref:`SpecTypeMonth`. It shall be the month
    of publication.

note
    The attribute value shall be a string. It shall be associated miscellaneous
    information.

number
    The attribute value shall be a string. It shall be the issue number of the
    technical report.

publication-type
    The attribute value shall be a string. If the attribute is present, it
    shall be the publication type overriding the default.

year
    The attribute value shall be a string. It shall be the year of publication.

.. _SpecTypeReferenceLocation:

Reference Location
==================

This type refines the :ref:`SpecTypeRootItemType` through the ``type``
attribute if the value is ``reference-location``. This set of attributes
specifies an area within a referenced work. The item shall have exactly one
link with the reference-location role to the referenced work. Items may link to
a reference location with the reference role. None of the explicit attributes
is mandatory, they are all optional. The explicit attributes for this type are:

anchor
    The attribute value shall be a string. It shall be the anchor of the area
    within the page of the referenced work. The anchor is the fragment of the
    URL without the number sign. An example is the identifier of a section
    heading. The anchor replaces the anchor which the label yields.

label
    The attribute value shall be a string. It shall be the label to the area
    within the referenced work. The label format is specific to the referenced
    work. An example is a label to a document location.

location
    The attribute value shall be a string. It shall be the location of the area
    within the referenced work. An example is a section number.

name
    The attribute value shall be a string. It shall be the name of the area
    within the referenced work. An example is the name of a chapter or a
    section.

path
    The attribute value shall be a string. It shall be the path to the
    component of the area within the referenced work. The path format is
    specific to the referenced work. An example is the path to a page or a part
    of resource locator.

.. _SpecTypeSpecificationItemType:

Specification Item Type
=======================

This type refines the :ref:`SpecTypeRootItemType` through the ``type``
attribute if the value is ``spec``. This set of attributes specifies
specification types. All explicit attributes shall be specified. The explicit
attributes for this type are:

spec-description
    The attribute value shall be an :ref:`SpecTypeOptionalTextInMySTFormat`. It
    shall be the description of the specification type.

spec-example
    The attribute value shall be an optional string. If the value is present,
    then it shall be an example of the specification type.

spec-info
    The attribute value shall be a :ref:`SpecTypeSpecificationInformation`.

spec-name
    The attribute value shall be an optional string. It shall be the human
    readable name of the specification type.

spec-type
    The attribute value shall be a :ref:`SpecTypeName`. It shall the
    specification type.

Please have a look at the following example:

.. code-block:: yaml

    SPDX-License-Identifier: CC-BY-SA-4.0 OR BSD-2-Clause
    copyrights:
    - Copyright (C) 2020 embedded brains GmbH & Co. KG
    enabled-by: true
    links:
    - role: spec-member
      uid: root
    - role: spec-refinement
      spec-key: type
      spec-value: example
      uid: root
    spec-description: null
    spec-example: null
    spec-info:
      dict:
        attributes:
          an-example-attribute:
            description: |
              It shall be an example.
            spec-type: optional-str
          example-number:
            description: |
              It shall be the example number.
            spec-type: int
        description: |
          This set of attributes specifies an example.
        mandatory-attributes: all
    spec-name: Example Item Type
    spec-type: spec
    type: spec

.. _SpecTypeToolConfigurationItemType:

Tool Configuration Item Type
============================

This type refines the :ref:`SpecTypeRootItemType` through the ``type``
attribute if the value is ``tool-config``. This set of attributes specifies the
configuration of the tools. The file specitems.yml of a tree holds one such
item. A tool reads the item cache and performs every task of its own type. The
following explicit attributes are mandatory:

- ``item-cache``

- ``tasks``

The explicit attributes for this type are:

inline-items
    The attribute value shall be a list. Each list element shall be a
    :ref:`SpecTypeToolInlineItem`. It shall be the items which the
    configuration adds to the item cache.

item-cache
    The attribute value shall be a :ref:`SpecTypeToolItemCache`. It shall be
    the item cache of the configuration.

reference-directories
    The attribute value shall be a :ref:`SpecTypeStringToStringMapping`. It
    shall map the UID of a reference to the directory which holds the files of
    the referenced work.  A relative directory is relative to the directory of
    the configuration file.

tasks
    The attribute value shall be a list. Each list element shall be a
    :ref:`SpecTypeToolTask`. It shall be the tasks of the configuration.

.. _SpecificationAttributeSetsAndValueTypes:

Specification attribute sets and value types
********************************************

.. _SpecTypeAbsoluteUID:

Absolute UID
============

The value shall be a string. It shall be a valid absolute item UID. The value
shall match with the regular expression "``^/[a-zA-Z0-9._/-]*$``".

This type is used by the following types:

- :ref:`SpecTypeToolInlineItem`

.. _SpecTypeAffiliationLinkRole:

Affiliation Link Role
=====================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``affiliation``. This set of attributes specifies the affiliation role
of links. A person item links to the organization items of which the person is
a member. A work refers to the affiliations which are valid at the date or the
year of the work. A work without a date and a year refers to the affiliations
without an end. None of the explicit attributes is mandatory, they are all
optional. The explicit attributes for this type are:

from
    The attribute value shall be a :ref:`SpecTypeDate`. If the attribute is
    present, then its value shall be the first date of the affiliation,
    otherwise the affiliation has no start.

until
    The attribute value shall be a :ref:`SpecTypeDate`. If the attribute is
    present, then its value shall be the last date of the affiliation,
    otherwise the affiliation lasts.

.. _SpecTypeCitationGroupMemberLinkRole:

Citation Group Member Link Role
===============================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``citation-group-member``. This set of attributes specifies a citation
group membership role of links. The link target is either a
:ref:`SpecTypeCitationGroupItemType` item or an item which hosts several
citation groups distinguished by their key. A group citation lists citations
for all group members. Citation groups may reference a specific area of the
target documents identified by the optional ``label`` and ``path`` attributes.
The area may be named through the optional ``name`` attribute. None of the
explicit attributes is mandatory, they are all optional. The explicit
attributes for this type are:

citation-group-key
    The attribute value shall be a string. It shall be the key of the citation
    group. The key selects a group of an item which hosts several citation
    groups. A link to a :ref:`SpecTypeCitationGroupItemType` item shall not
    have a key.

kind
    The attribute value shall be a string. It shall be the kind of the cited
    area. The kind format is specific to the user of the citation group. An
    example is the role of a document section in a traceability chain. The
    ``member-kinds`` attribute of a :ref:`SpecTypeCitationGroupItemType` item
    restricts the kinds of its members.

label
    The attribute value shall be a string. It shall be the label to the cited
    area. The label format is specific to the cited target. An example is a
    label to a document location.

name
    The attribute value shall be a string. It shall be the name of the cited
    area. The name format is specific to the cited target. An example is the
    name of a chapter or a section.

path
    The attribute value shall be a string. It shall be the path to the
    component of the cited area. The path format is specific to the cited
    target. An example is the path to a page or a part of resource locator.

.. _SpecTypeCitationGroupUserLinkRole:

Citation Group User Link Role
=============================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``citation-group-user``. This set of attributes specifies a citation
group user role of links. The link source relies on the areas cited by the
members of the citation group. The link states the same as a link with the
:ref:`SpecTypeReferenceLinkRole` to each member area. The user of the citation
group defines the meaning of the ``kind`` attribute of the members. None of the
explicit attributes is mandatory, they are all optional. The explicit
attributes for this type are:

citation-group-key
    The attribute value shall be a string. It shall be the key of the citation
    group. The key selects a group of an item which hosts several citation
    groups. A link to a :ref:`SpecTypeCitationGroupItemType` item shall not
    have a key.

.. _SpecTypeCopyright:

Copyright
=========

The value shall be a string. It shall be a copyright statement of a copyright
holder of the specification item. The value

- shall match with the regular expression
  "``^\s*Copyright\s+\(C\)\s+[0-9]+,\s*[0-9]+\s+.+\s*$``",

- or, shall match with the regular expression
  "``^\s*Copyright\s+\(C\)\s+[0-9]+\s*-\s*[0-9]+\s+.+\s*$``",

- or, shall match with the regular expression
  "``^\s*Copyright\s+\(C\)\s+[0-9]+\s+.+\s*$``".

This type is used by the following types:

- :ref:`SpecTypeRootItemType`

.. _SpecTypeDate:

Date
====

The value shall be a string. It shall be a date in the ISO 8601 format. A
capital T separates an optional time from the date. A Z or an offset such as
``+08:00`` gives the time zone of the time. The value shall match with the
regular expression
"``^[0-9]{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])(T([01][0-9]|2[0-3]):([0-5][0-9]):([0-5][0-9])(Z|(\+|-)([01][0-9]|2[0-3]):([0-5][0-9]))?)?\Z``".

This type is used by the following types:

- :ref:`SpecTypeAffiliationLinkRole`

- :ref:`SpecTypeReference`

.. _SpecTypeEnabledByExpression:

Enabled-By Expression
=====================

A value of this type shall be an expression which defines under which
conditions the specification item or parts of it are enabled. The expression is
evaluated with the use of an *enabled set*. This is a set of strings which
indicate enabled features.

A value of this type shall be of one of the following variants:

- The value may be a boolean. This expression evaluates directly to the boolean
  value.

- The value may be a set of attributes. Each attribute defines an operator.
  Exactly one of the explicit attributes shall be specified. The explicit
  attributes for this type are:

  and
      The attribute value shall be a list. Each list element shall be an
      :ref:`SpecTypeEnabledByExpression`. The **and** operator evaluates to the
      **logical and** of the evaluation results of the expressions in the list.

  eq
      The attribute value shall be a list of strings. The **eq** operator
      evaluates a list of strings with at least one element. If all strings are
      equal, then the evaluation result is true, otherwise false.

  not
      The attribute value shall be an :ref:`SpecTypeEnabledByExpression`. The
      **not** operator evaluates to the **logical not** of the evaluation
      results of the expression.

  or
      The attribute value shall be a list. Each list element shall be an
      :ref:`SpecTypeEnabledByExpression`. The **or** operator evaluates to the
      **logical or** of the evaluation results of the expressions in the list.

- The value may be a list. Each list element shall be an
  :ref:`SpecTypeEnabledByExpression`. This list of expressions evaluates to the
  **logical or** of the evaluation results of the expressions in the list.

- The value may be a string. If the value is in the *enabled set*, this
  expression evaluates to true, otherwise to false.

This type is used by the following types:

- :ref:`SpecTypeEnabledByExpression`

- :ref:`SpecTypeRootItemType`

Please have a look at the following example:

.. code-block:: yaml

    enabled-by:
      and:
      - SOME_FEATURE
      - not: ANOTHER_FEATURE

.. _SpecTypeFloatingPointAssert:

Floating-Point Assert
=====================

A value of this type shall be an expression which asserts that the
floating-point value of the specified attribute satisfies the required
constraints.

A value of this type shall be of one of the following variants:

- The value may be a set of attributes. Each attribute defines an operator.
  Exactly one of the explicit attributes shall be specified. The explicit
  attributes for this type are:

  and
      The attribute value shall be a list. Each list element shall be a
      :ref:`SpecTypeFloatingPointAssert`. The **and** operator evaluates to the
      **logical and** of the evaluation results of the expressions in the list.

  eq
      The attribute value shall be a floating-point number. The **eq** operator
      evaluates to true, if the value to check is equal to the value of this
      attribute, otherwise to false.

  ge
      The attribute value shall be a floating-point number. The **ge** operator
      evaluates to true, if the value to check is greater than or equal to the
      value of this attribute, otherwise to false.

  gt
      The attribute value shall be a floating-point number. The **gt** operator
      evaluates to true, if the value to check is greater than the value of
      this attribute, otherwise to false.

  le
      The attribute value shall be a floating-point number. The **le** operator
      evaluates to true, if the value to check is less than or equal to the
      value of this attribute, otherwise to false.

  lt
      The attribute value shall be a floating-point number. The **lt** operator
      evaluates to true, if the value to check is less than the value of this
      attribute, otherwise to false.

  ne
      The attribute value shall be a floating-point number. The **ne** operator
      evaluates to true, if the value to check is not equal to the value of
      this attribute, otherwise to false.

  not
      The attribute value shall be a :ref:`SpecTypeFloatingPointAssert`. The
      **not** operator evaluates to the **logical not** of the evaluation
      results of the expression.

  or
      The attribute value shall be a list. Each list element shall be a
      :ref:`SpecTypeFloatingPointAssert`. The **or** operator evaluates to the
      **logical or** of the evaluation results of the expressions in the list.

- The value may be a list. Each list element shall be a
  :ref:`SpecTypeFloatingPointAssert`. This list of expressions evaluates to the
  **logical or** of the evaluation results of the expressions in the list.

This type is used by the following types:

- :ref:`SpecTypeFloatingPointAssert`

- :ref:`SpecTypeSpecificationFloatingPointValue`

.. _SpecTypeGlossaryLinkRole:

Glossary Link Role
==================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``glossary``. Items may link to a glossary group using this role.

.. _SpecTypeGlossaryMembershipLinkRole:

Glossary Membership Link Role
=============================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``glossary-member``. It defines the glossary membership role of links.

.. _SpecTypeGlossaryRefinementLinkRole:

Glossary Refinement Link Role
=============================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``glossary-refinement``. It defines the glossary refinement role of
links.

.. _SpecTypeInspectionAnchor:

Inspection Anchor
=================

The value shall be a string. It shall state how the line ranges of a file scope
are bound to the file.

line     The ranges cover the lines with their recorded numbers.

content     The ranges cover a block of lines which may move within the file.
If the recorded lines do not match the digest, then the check     searches the
file for the ranges shifted by the same offset.  The     nearest match wins.

The anchor has no effect for a scope without line ranges. The value shall be an
element of

- "``content``", and

- "``line``".

This type is used by the following types:

- :ref:`SpecTypeInspectionFileScope`

.. _SpecTypeInspectionFileScope:

Inspection File Scope
=====================

This type refines the :ref:`SpecTypeInspectionScope` through the ``scope``
attribute if the value is ``file``. This set of attributes specifies an
inspected file. All explicit attributes shall be specified. The explicit
attributes for this type are:

anchor
    The attribute value shall be an :ref:`SpecTypeInspectionAnchor`. It shall
    state how the line ranges are bound to the file.

file
    The attribute value shall be a string. It shall be the path to the
    inspected file relative to the directory of the link target.

ranges
    The attribute value shall be an :ref:`SpecTypeInspectionLineRangeList`. If
    the value is present, then it shall be the list of inspected line ranges,
    otherwise the whole file is inspected.

.. _SpecTypeInspectionItemScope:

Inspection Item Scope
=====================

This type refines the :ref:`SpecTypeInspectionScope` through the ``scope``
attribute if the value is ``item``. This set of attributes specifies an
inspected item.  The inspected item is the link target.  The digest covers the
item data without its SPDX-License-Identifier and copyrights attributes.

.. _SpecTypeInspectionLineRangeList:

Inspection Line Range List
==========================

A value of this type shall be of one of the following variants:

- The value may be a list. Each list element shall be a list. Each list element
  shall be an :ref:`SpecTypeInspectionLineNumber`. If the value is present,
  then it shall be the list of inspected line ranges.

- There may be no value (null).

This type is used by the following types:

- :ref:`SpecTypeInspectionFileScope`

.. _SpecTypeInspectionOptionalHash:

Inspection Optional Hash
========================

A value of this type shall be of one of the following variants:

- There may be no value (null).

- The value may be a string. If the value is present, then it shall be the
  digest of the inspected content encoded in base64url, otherwise the scope is
  not baselined.  A file scope uses a SHA512 digest of the inspected bytes.  An
  item scope uses the SHA256 digest of the item data computed by the specitems
  data_digest() function. The value

  - shall match with the regular expression "``^[A-Za-z0-9+_=-]{44}$``",

  - or, shall match with the regular expression "``^[A-Za-z0-9+_=-]{88}$``".

This type is used by the following types:

- :ref:`SpecTypeInspectionScope`

.. _SpecTypeInspectionScope:

Inspection Scope
================

This set of attributes specifies an inspected scope. All explicit attributes
shall be specified. The explicit attributes for this type are:

hash
    The attribute value shall be an :ref:`SpecTypeInspectionOptionalHash`. It
    shall be the digest of the inspected content.

scope
    The attribute value shall be a :ref:`SpecTypeName`. It shall be the kind of
    the scope.

This type is refined by the following types:

- :ref:`SpecTypeInspectionFileScope`

- :ref:`SpecTypeInspectionItemScope`

This type is used by the following types:

- :ref:`SpecTypeInspectionSubjectLinkRole`

.. _SpecTypeInspectionSubjectLinkRole:

Inspection Subject Link Role
============================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``inspection-subject``. It defines the inspection subject role of
links.  The link source shall record an inspection.  The link target shall be
the subject of the inspection.  For file scopes the link target shall have a
directory.  The directory of a reference is given by the reference-directories
attribute of the tool configuration or by the link source of a reference
directory link.  For item scopes the link target shall be the inspected item
itself. All explicit attributes shall be specified. The explicit attributes for
this type are:

scopes
    The attribute value shall be a list. Each list element shall be an
    :ref:`SpecTypeInspectionScope`. It shall be the list of inspected scopes of
    the link target.

.. _SpecTypeIntegerAssert:

Integer Assert
==============

A value of this type shall be an expression which asserts that the integer
value of the specified attribute satisfies the required constraints.

A value of this type shall be of one of the following variants:

- The value may be a set of attributes. Each attribute defines an operator.
  Exactly one of the explicit attributes shall be specified. The explicit
  attributes for this type are:

  and
      The attribute value shall be a list. Each list element shall be an
      :ref:`SpecTypeIntegerAssert`. The **and** operator evaluates to the
      **logical and** of the evaluation results of the expressions in the list.

  eq
      The attribute value shall be an integer number. The **eq** operator
      evaluates to true, if the value to check is equal to the value of this
      attribute, otherwise to false.

  ge
      The attribute value shall be an integer number. The **ge** operator
      evaluates to true, if the value to check is greater than or equal to the
      value of this attribute, otherwise to false.

  gt
      The attribute value shall be an integer number. The **gt** operator
      evaluates to true, if the value to check is greater than the value of
      this attribute, otherwise to false.

  le
      The attribute value shall be an integer number. The **le** operator
      evaluates to true, if the value to check is less than or equal to the
      value of this attribute, otherwise to false.

  lt
      The attribute value shall be an integer number. The **lt** operator
      evaluates to true, if the value to check is less than the value of this
      attribute, otherwise to false.

  ne
      The attribute value shall be an integer number. The **ne** operator
      evaluates to true, if the value to check is not equal to the value of
      this attribute, otherwise to false.

  not
      The attribute value shall be an :ref:`SpecTypeIntegerAssert`. The **not**
      operator evaluates to the **logical not** of the evaluation results of
      the expression.

  or
      The attribute value shall be a list. Each list element shall be an
      :ref:`SpecTypeIntegerAssert`. The **or** operator evaluates to the
      **logical or** of the evaluation results of the expressions in the list.

- The value may be a list. Each list element shall be an
  :ref:`SpecTypeIntegerAssert`. This list of expressions evaluates to the
  **logical or** of the evaluation results of the expressions in the list.

This type is used by the following types:

- :ref:`SpecTypeIntegerAssert`

- :ref:`SpecTypeSpecificationIntegerValue`

.. _SpecTypeLink:

Link
====

This set of attributes specifies a link from one specification item to another
specification item. The links in a list are ordered. The first link in the list
is processed first. All explicit attributes shall be specified. The explicit
attributes for this type are:

role
    The attribute value shall be a :ref:`SpecTypeName`. It shall be the role of
    the link.

uid
    The attribute value shall be an :ref:`SpecTypeUID`. It shall be the
    absolute or relative UID of the link target item.

This type is refined by the following types:

- :ref:`SpecTypeAffiliationLinkRole`

- :ref:`SpecTypeCitationGroupMemberLinkRole`

- :ref:`SpecTypeCitationGroupUserLinkRole`

- :ref:`SpecTypeGlossaryLinkRole`

- :ref:`SpecTypeGlossaryMembershipLinkRole`

- :ref:`SpecTypeGlossaryRefinementLinkRole`

- :ref:`SpecTypeInspectionSubjectLinkRole`

- :ref:`SpecTypeProxyMemberLinkRole`

- :ref:`SpecTypeReferenceContributorLinkRole`

- :ref:`SpecTypeReferenceDirectoryLinkRole`

- :ref:`SpecTypeReferenceLinkRole`

- :ref:`SpecTypeReferenceLocationLinkRole`

- :ref:`SpecTypeSpecificationMemberLinkRole`

- :ref:`SpecTypeSpecificationRefinementLinkRole`

This type is used by the following types:

- :ref:`SpecTypeRootItemType`

.. _SpecTypeMonth:

Month
=====

The value shall be a string. It specifies a month. The value shall be an
element of

- "``January``",

- "``February``",

- "``March``",

- "``April``",

- "``May``",

- "``June``",

- "``July``",

- "``August``",

- "``September``",

- "``October``",

- "``November``", and

- "``December``".

This type is used by the following types:

- :ref:`SpecTypeArticleReference`

- :ref:`SpecTypeBookReference`

- :ref:`SpecTypeBookletReference`

- :ref:`SpecTypeConferenceProceedingsReference`

- :ref:`SpecTypeInBookReference`

- :ref:`SpecTypeInCollectionReference`

- :ref:`SpecTypeInConferenceProceedingsReference`

- :ref:`SpecTypeManualReference`

- :ref:`SpecTypeMastersOrPhDThesisReference`

- :ref:`SpecTypeMiscellaneousReference`

- :ref:`SpecTypeTechnicalReportReference`

.. _SpecTypeName:

Name
====

The value shall be a string. It shall be an attribute name. The value shall
match with the regular expression
"``^([a-z][a-z0-9-]*|SPDX-License-Identifier)$``".

This type is used by the following types:

- :ref:`SpecTypeGlossaryItemType`

- :ref:`SpecTypeInlineItemType`

- :ref:`SpecTypeInspectionScope`

- :ref:`SpecTypeLink`

- :ref:`SpecTypeRootItemType`

- :ref:`SpecTypeSpecificationAttributeValue`

- :ref:`SpecTypeSpecificationExplicitAttributes`

- :ref:`SpecTypeSpecificationGenericAttributes`

- :ref:`SpecTypeSpecificationItemType`

- :ref:`SpecTypeSpecificationList`

- :ref:`SpecTypeSpecificationRefinementLinkRole`

- :ref:`SpecTypeToolInlineItemData`

- :ref:`SpecTypeToolTask`

.. _SpecTypeOptionalSHA256Digest:

Optional SHA256 Digest
======================

A value of this type shall be of one of the following variants:

- There may be no value (null).

- The value may be a string. It shall be a SHA256 digest encoded in base64url.
  The value shall match with the regular expression "``^[A-Za-z0-9+_=-]{44}$``".

This type is used by the following types:

- :ref:`SpecTypeReference`

.. _SpecTypeOptionalTextInMySTFormat:

Optional Text in MyST Format
============================

A value of this type shall be of one of the following variants:

- There may be no value (null).

- The value may be a string. It shall be a text in MyST format.

This type is used by the following types:

- :ref:`SpecTypeSpecificationAttributeSet`

- :ref:`SpecTypeSpecificationAttributeValue`

- :ref:`SpecTypeSpecificationBooleanValue`

- :ref:`SpecTypeSpecificationFloatingPointValue`

- :ref:`SpecTypeSpecificationGenericAttributes`

- :ref:`SpecTypeSpecificationIntegerValue`

- :ref:`SpecTypeSpecificationItemType`

- :ref:`SpecTypeSpecificationList`

- :ref:`SpecTypeSpecificationStringValue`

.. _SpecTypeProxyMemberLinkRole:

Proxy Member Link Role
======================

This type refines the following types:

- :ref:`SpecTypeLink` through the ``role`` attribute if the value is
  ``proxy-member``

- :ref:`SpecTypeLink` through the ``role`` attribute if the value is
  ``proxy-member-default``

It defines the proxy member role of links. Items may use this role to link to
:ref:`SpecTypeProxyItemType` items.

.. _SpecTypeReferenceContributorField:

Reference Contributor Field
===========================

The value shall be a string. It shall be the field of a reference to which a
contributor contributes. The value shall be an element of

- "``author``",

- "``editor``",

- "``institution``",

- "``organization``",

- "``publisher``", and

- "``school``".

This type is used by the following types:

- :ref:`SpecTypeReferenceContributorLinkRole`

.. _SpecTypeReferenceContributorLinkRole:

Reference Contributor Link Role
===============================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``reference-contributor``. This set of attributes specifies the
reference contributor role of links. A reference item links to the
:ref:`SpecTypePersonItemType` and :ref:`SpecTypeOrganizationItemType` items
which contribute to the work. The order of the links with the same field is the
order of the contributors in the field. The links of a field take precedence
over the attribute of the field. A manual without links for the organization
field refers to the affiliations of its authors, if there are any. These take
precedence over the attribute. A technical report does the same for the
institution field. The author field of a manual leaves out the organizations of
its organization field. The author field of a technical report leaves out the
organizations of its institution field. All explicit attributes shall be
specified. The explicit attributes for this type are:

field
    The attribute value shall be a :ref:`SpecTypeReferenceContributorField`. It
    shall be the field of the reference to which the contributor contributes.

.. _SpecTypeReferenceDirectoryLinkRole:

Reference Directory Link Role
=============================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``reference-directory``. It defines the reference directory role of
links.  The link source shall hold the files of the referenced work in its
directory.  The link target shall be a reference.  In one context, at most one
link source shall provide the directory of a reference.

.. _SpecTypeReferenceLinkRole:

Reference Link Role
===================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``reference``. Items may link to a reference or to a reference
location using this role. The link states that the referenced work is the
authority for the content of the item. The optional location attribute locates
the parts of the work the item uses. The optional label, path, and anchor
attributes identify the used parts within the work. None of the explicit
attributes is mandatory, they are all optional. The explicit attributes for
this type are:

anchor
    The attribute value shall be a string. It shall be the anchor of the used
    parts within the page of the referenced work. The anchor is the fragment of
    the URL without the number sign. An example is the identifier of a section
    heading. The anchor replaces the anchor which the label yields.

label
    The attribute value shall be a string. It shall be the label to the used
    parts within the referenced work. The label format is specific to the
    referenced work. An example is a label to a document location.

location
    The attribute value shall be a string. It shall be the location of the used
    parts within the referenced work. An example is a section number.

path
    The attribute value shall be a string. It shall be the path to the
    component of the used parts within the referenced work. The path format is
    specific to the referenced work. An example is the path to a page or a part
    of resource locator.

.. _SpecTypeReferenceLocationLinkRole:

Reference Location Link Role
============================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``reference-location``. A reference location links to the referenced
work using this role.

.. _SpecTypeSPDXLicenseExpression:

SPDX License Expression
=======================

The value shall be a string. It shall be an SPDX license expression as defined
by SPDX 2.3, section "SPDX license expressions". Every identifier shall be on
the SPDX License List or it shall be a license reference such as
``LicenseRef-ECSS``. Every identifier shall be in its canonical form, so a
deprecated form such as ``GPL-2.0+`` is invalid. A work takes one license, so
an expression of ``A AND B`` permits no work.

This type is used by the following types:

- :ref:`SpecTypeRootItemType`

.. _SpecTypeSPDXLicenseIdentifier:

SPDX License Identifier
=======================

The value shall be a string. It shall be a single SPDX license identifier. The
identifier shall be on the SPDX License List or it shall be a license reference
such as ``LicenseRef-ECSS``.

This type is used by the following types:

- :ref:`SpecTypeLicenseItemType`

- :ref:`SpecTypeToolGlossaryTask`

- :ref:`SpecTypeToolSpecificationDocumentationTask`

.. _SpecTypeSpecificationAttributeSet:

Specification Attribute Set
===========================

This set of attributes specifies a set of attributes. The following explicit
attributes are mandatory:

- ``attributes``

- ``description``

- ``mandatory-attributes``

The explicit attributes for this type are:

attributes
    The attribute value shall be a
    :ref:`SpecTypeSpecificationExplicitAttributes`. It shall specify the
    explicit attributes of the attribute set.

description
    The attribute value shall be an :ref:`SpecTypeOptionalTextInMySTFormat`. It
    shall be the description of the attribute set.

format
    The attribute value shall be a :ref:`SpecTypeSpecificationValueFormat`.
    This optional attribute defines the format of the attribute set.

generic-attributes
    The attribute value shall be a
    :ref:`SpecTypeSpecificationGenericAttributes`. It shall specify the generic
    attributes of the attribute set.

mandatory-attributes
    The attribute value shall be a
    :ref:`SpecTypeSpecificationMandatoryAttributes`. It shall specify the
    mandatory attributes of the attribute set.

This type is used by the following types:

- :ref:`SpecTypeSpecificationInformation`

.. _SpecTypeSpecificationAttributeValue:

Specification Attribute Value
=============================

This set of attributes specifies an attribute value. All explicit attributes
shall be specified. The explicit attributes for this type are:

description
    The attribute value shall be an :ref:`SpecTypeOptionalTextInMySTFormat`. It
    shall be the description of the attribute value.

spec-type
    The attribute value shall be a :ref:`SpecTypeName`. It shall be the
    specification type of the attribute value.

This type is used by the following types:

- :ref:`SpecTypeSpecificationExplicitAttributes`

.. _SpecTypeSpecificationBooleanValue:

Specification Boolean Value
===========================

This attribute set specifies a boolean value. Only the ``description``
attribute is mandatory. The explicit attributes for this type are:

assert
    The attribute value shall be a boolean. This optional attribute defines the
    value constraint of the specified boolean value. If the value of the assert
    attribute is true, then the value of the specified boolean value shall be
    true. If the value of the assert attribute is false, then the value of the
    specified boolean value shall be false. In case the assert attribute is not
    present, then the value of the specified boolean value may be true or
    false.

description
    The attribute value shall be an :ref:`SpecTypeOptionalTextInMySTFormat`. It
    shall be the description of the specified boolean value.

This type is used by the following types:

- :ref:`SpecTypeSpecificationInformation`

.. _SpecTypeSpecificationCLanguageFormat:

Specification C Language Format
===============================

This type refines the :ref:`SpecTypeSpecificationValueFormat` through the
``type`` attribute if the value is ``clang``. This set of attributes specifies
a C language source code formatting. The following explicit attributes are
mandatory:

- ``scope``

- ``style``

The explicit attributes for this type are:

scope
    The attribute value shall be a string. It shall be the formatting scope.
    The scope ``file`` formats the value as it is. The scope ``function``
    formats the value in a function definition and returns the text of the
    function body. The scope ``declaration`` formats the value as it is and
    returns it as a single line without a trailing newline. The value stays
    unchanged where the result of the tool has more than one line.

skip
    The attribute value shall be a
    :ref:`SpecTypeSpecificationCLanguageFormatSkip`.

style
    The attribute value shall be a string. It shall be the formatting style.
    The formatting style is used to lookup the value for the
    ``--style=<value>`` option for the ``clang-format`` tool invocation.

.. _SpecTypeSpecificationCLanguageFormatSkip:

Specification C Language Format Skip
====================================

This set of attributes specifies the condition under which a C language source
code formatting is skipped. A value of a language for which the clang-format
tool has no valid interpretation needs such a condition. All explicit
attributes shall be specified. The explicit attributes for this type are:

path
    The attribute value shall be a string. It shall be the path to the item
    attribute which decides the skip.

values
    The attribute value shall be a list of strings. It shall be the list of
    values of the item attribute for which the formatter returns the value
    unchanged.

This type is used by the following types:

- :ref:`SpecTypeSpecificationCLanguageFormat`

.. _SpecTypeSpecificationExplicitAttributes:

Specification Explicit Attributes
=================================

Generic attributes may be specified. Each generic attribute key shall be a
:ref:`SpecTypeName`. Each generic attribute value shall be a
:ref:`SpecTypeSpecificationAttributeValue`. Each generic attribute specifies an
explicit attribute of the attribute set. The key of the each generic attribute
defines the attribute key of the explicit attribute.

This type is used by the following types:

- :ref:`SpecTypeSpecificationAttributeSet`

.. _SpecTypeSpecificationFloatingPointValue:

Specification Floating-Point Value
==================================

This set of attributes specifies a floating-point value. Only the
``description`` attribute is mandatory. The explicit attributes for this type
are:

assert
    The attribute value shall be a :ref:`SpecTypeFloatingPointAssert`. This
    optional attribute defines the value constraints of the specified
    floating-point value. In case the assert attribute is not present, then the
    value of the specified floating-point value may be every valid
    floating-point number.

description
    The attribute value shall be an :ref:`SpecTypeOptionalTextInMySTFormat`. It
    shall be the description of the specified floating-point value.

This type is used by the following types:

- :ref:`SpecTypeSpecificationInformation`

.. _SpecTypeSpecificationGenericAttributes:

Specification Generic Attributes
================================

This set of attributes specifies generic attributes. Generic attributes are
attributes which are not explicitly specified by
:ref:`SpecTypeSpecificationExplicitAttributes`. They are restricted to uniform
attribute key and value types. All explicit attributes shall be specified. The
explicit attributes for this type are:

description
    The attribute value shall be an :ref:`SpecTypeOptionalTextInMySTFormat`. It
    shall be the description of the generic attributes.

key-spec-type
    The attribute value shall be a :ref:`SpecTypeName`. It shall be the
    specification type of the generic attribute keys.

value-spec-type
    The attribute value shall be a :ref:`SpecTypeName`. It shall be the
    specification type of the generic attribute values.

This type is used by the following types:

- :ref:`SpecTypeSpecificationAttributeSet`

.. _SpecTypeSpecificationInformation:

Specification Information
=========================

This set of attributes specifies attribute values. At least one of the explicit
attributes shall be specified. The explicit attributes for this type are:

bool
    The attribute value shall be a :ref:`SpecTypeSpecificationBooleanValue`. It
    shall specify a boolean value.

dict
    The attribute value shall be a :ref:`SpecTypeSpecificationAttributeSet`. It
    shall specify a set of attributes.

float
    The attribute value shall be a
    :ref:`SpecTypeSpecificationFloatingPointValue`. It shall specify a
    floating-point value.

int
    The attribute value shall be a :ref:`SpecTypeSpecificationIntegerValue`. It
    shall specify an integer value.

list
    The attribute value shall be a :ref:`SpecTypeSpecificationList`. It shall
    specify a list of attributes or values.

none
    The attribute shall have no value. It specifies that no value is required.

str
    The attribute value shall be a :ref:`SpecTypeSpecificationStringValue`. It
    shall specify a string.

This type is used by the following types:

- :ref:`SpecTypeSpecificationItemType`

.. _SpecTypeSpecificationIntegerFormatAttribute:

Specification Integer Format Attribute
======================================

This type refines the :ref:`SpecTypeSpecificationValueFormat` through the
``type`` attribute if the value is ``int-format-attribute``. This set of
attributes specifies a Python format string for integer values through an
attribute path and an optional default Python format string. Only the ``path``
attribute is mandatory. The explicit attributes for this type are:

default
    The attribute value shall be a string. It shall be the optional default
    Python format string used to format an integer value.

path
    The attribute value shall be a string. It shall be the path to the item
    attribute providing the Python format string used to format an integer
    value.

.. _SpecTypeSpecificationIntegerFormatString:

Specification Integer Format String
===================================

This type refines the :ref:`SpecTypeSpecificationValueFormat` through the
``type`` attribute if the value is ``int-format-string``. This set of
attributes specifies a format string for integer values. All explicit
attributes shall be specified. The explicit attributes for this type are:

format
    The attribute value shall be a string. It shall be the Python format string
    used to format the integer value.

.. _SpecTypeSpecificationIntegerValue:

Specification Integer Value
===========================

This set of attributes specifies an integer value. Only the ``description``
attribute is mandatory. The explicit attributes for this type are:

assert
    The attribute value shall be an :ref:`SpecTypeIntegerAssert`. This optional
    attribute defines the value constraints of the specified integer value. In
    case the assert attribute is not present, then the value of the specified
    integer value may be every valid integer number.

description
    The attribute value shall be an :ref:`SpecTypeOptionalTextInMySTFormat`. It
    shall be the description of the specified integer value.

format
    The attribute value shall be a :ref:`SpecTypeSpecificationValueFormat`.
    This optional attribute defines the format of the integer.

This type is used by the following types:

- :ref:`SpecTypeSpecificationInformation`

.. _SpecTypeSpecificationList:

Specification List
==================

This set of attributes specifies a list of attributes or values. The following
explicit attributes are mandatory:

- ``description``

- ``spec-type``

The explicit attributes for this type are:

description
    The attribute value shall be an :ref:`SpecTypeOptionalTextInMySTFormat`. It
    shall be the description of the list.

format
    The attribute value shall be a :ref:`SpecTypeSpecificationValueFormat`.
    This optional attribute defines the format of the string.

spec-type
    The attribute value shall be a :ref:`SpecTypeName`. It shall be the
    specification type of elements of the list.

This type is used by the following types:

- :ref:`SpecTypeSpecificationInformation`

.. _SpecTypeSpecificationListOrderFormat:

Specification List Order Format
===============================

This type refines the :ref:`SpecTypeSpecificationValueFormat` through the
``type`` attribute if the value is ``list-order``. This set of attributes
specifies an ordering of dictionary keys according to a list with one attribute
having values matching with the dictionary keys. All explicit attributes shall
be specified. The explicit attributes for this type are:

key
    The attribute value shall be a string. It shall be the key to the value of
    a list element which matches with a dictionary key.

path
    The attribute value shall be a string. It shall be the path to the list
    defining the dictionary key order.

.. _SpecTypeSpecificationMandatoryAttributes:

Specification Mandatory Attributes
==================================

It defines which explicit attributes are mandatory.

A value of this type shall be of one of the following variants:

- The value may be a list. Each list element shall be a :ref:`SpecTypeName`.
  The list defines the mandatory attributes through their key names.

- The value may be a string. It defines how many explicit attributes are
  mandatory. If ``none`` is used, then none of the explicit attributes is
  mandatory, they are all optional. The value shall be an element of

  - "``all``",

  - "``at-least-one``",

  - "``at-most-one``",

  - "``exactly-one``", and

  - "``none``".

This type is used by the following types:

- :ref:`SpecTypeSpecificationAttributeSet`

.. _SpecTypeSpecificationMemberLinkRole:

Specification Member Link Role
==============================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``spec-member``. It defines the specification membership role of
links.

.. _SpecTypeSpecificationMySTFormat:

Specification MyST Format
=========================

This type refines the :ref:`SpecTypeSpecificationValueFormat` through the
``type`` attribute if the value is ``myst``. This set of attributes specifies a
MyST formatting.

.. _SpecTypeSpecificationRefinementLinkRole:

Specification Refinement Link Role
==================================

This type refines the :ref:`SpecTypeLink` through the ``role`` attribute if the
value is ``spec-refinement``. It defines the specification refinement role of
links. All explicit attributes shall be specified. The explicit attributes for
this type are:

spec-key
    The attribute value shall be a :ref:`SpecTypeName`. It shall be the
    specification type refinement attribute key of the specification
    refinement.

spec-value
    The attribute value shall be a :ref:`SpecTypeName`. It shall be the
    specification type refinement attribute value of the specification
    refinement.

.. _SpecTypeSpecificationSortedOrUniqueListFormat:

Specification Sorted or Unique List Format
==========================================

This type refines the following types:

- :ref:`SpecTypeSpecificationValueFormat` through the ``type`` attribute if the
  value is ``sorted``

- :ref:`SpecTypeSpecificationValueFormat` through the ``type`` attribute if the
  value is ``unique``

This set of attributes specifies the sorted and unique formatting for lists.

.. _SpecTypeSpecificationStringValue:

Specification String Value
==========================

This set of attributes specifies a string. Only the ``description`` attribute
is mandatory. The explicit attributes for this type are:

assert
    The attribute value shall be a :ref:`SpecTypeStringAssert`. This optional
    attribute defines the constraints of the specified string. In case the
    assert attribute is not present, then the specified string may be every
    valid string.

description
    The attribute value shall be an :ref:`SpecTypeOptionalTextInMySTFormat`. It
    shall be the description of the specified string attribute.

format
    The attribute value shall be a :ref:`SpecTypeSpecificationValueFormat`.
    This optional attribute defines the format of the string.

This type is used by the following types:

- :ref:`SpecTypeSpecificationInformation`

.. _SpecTypeSpecificationValueFormat:

Specification Value Format
==========================

This set of attributes specifies a specification item value format. All
explicit attributes shall be specified. The explicit attributes for this type
are:

type
    The attribute value shall be a string. It shall be the format type.

This type is refined by the following types:

- :ref:`SpecTypeSpecificationCLanguageFormat`

- :ref:`SpecTypeSpecificationIntegerFormatAttribute`

- :ref:`SpecTypeSpecificationIntegerFormatString`

- :ref:`SpecTypeSpecificationListOrderFormat`

- :ref:`SpecTypeSpecificationMySTFormat`

- :ref:`SpecTypeSpecificationSortedOrUniqueListFormat`

This type is used by the following types:

- :ref:`SpecTypeSpecificationAttributeSet`

- :ref:`SpecTypeSpecificationIntegerValue`

- :ref:`SpecTypeSpecificationList`

- :ref:`SpecTypeSpecificationStringValue`

.. _SpecTypeStringAssert:

String Assert
=============

A value of this type shall be an expression which asserts that the string of
the specified attribute satisfies the required constraints.

A value of this type shall be of one of the following variants:

- The value may be a set of attributes. Each attribute defines an operator.
  Exactly one of the explicit attributes shall be specified. The explicit
  attributes for this type are:

  and
      The attribute value shall be a list. Each list element shall be a
      :ref:`SpecTypeStringAssert`. The **and** operator evaluates to the
      **logical and** of the evaluation results of the expressions in the list.

  contains
      The attribute value shall be a list of strings. The **contains** operator
      evaluates to true, if the string to check converted to lower case with
      all white space characters converted to a single space character contains
      a string of the list of strings of this attribute, otherwise to false.

  eq
      The attribute value shall be a string. The **eq** operator evaluates to
      true, if the string to check is equal to the value of this attribute,
      otherwise to false.

  ge
      The attribute value shall be a string. The **ge** operator evaluates to
      true, if the string to check is greater than or equal to the value of
      this attribute, otherwise to false.

  gt
      The attribute value shall be a string. The **gt** operator evaluates to
      true, if the string to check is greater than the value of this attribute,
      otherwise to false.

  in
      The attribute value shall be a list of strings. The **in** operator
      evaluates to true, if the string to check is contained in the list of
      strings of this attribute, otherwise to false.

  le
      The attribute value shall be a string. The **le** operator evaluates to
      true, if the string to check is less than or equal to the value of this
      attribute, otherwise to false.

  lt
      The attribute value shall be a string. The **lt** operator evaluates to
      true, if the string to check is less than the value of this attribute,
      otherwise to false.

  ne
      The attribute value shall be a string. The **ne** operator evaluates to
      true, if the string to check is not equal to the value of this attribute,
      otherwise to false.

  not
      The attribute value shall be a :ref:`SpecTypeStringAssert`. The **not**
      operator evaluates to the **logical not** of the evaluation results of
      the expression.

  or
      The attribute value shall be a list. Each list element shall be a
      :ref:`SpecTypeStringAssert`. The **or** operator evaluates to the
      **logical or** of the evaluation results of the expressions in the list.

  re
      The attribute value shall be a string. The **re** operator evaluates to
      true, if the string to check matches with the regular expression of this
      attribute, otherwise to false.

  uid
      The attribute shall have no value. The **uid** operator evaluates to
      true, if the string is a valid UID, otherwise to false.

- The value may be a list. Each list element shall be a
  :ref:`SpecTypeStringAssert`. This list of expressions evaluates to the
  **logical or** of the evaluation results of the expressions in the list.

This type is used by the following types:

- :ref:`SpecTypeSpecificationStringValue`

- :ref:`SpecTypeStringAssert`

.. _SpecTypeStringOrStringList:

String or String List
=====================

A value of this type shall be of one of the following variants:

- The value may be a list. Each list element shall be a string.

- The value may be a string.

This type is used by the following types:

- :ref:`SpecTypeArticleReference`

- :ref:`SpecTypeBookReference`

- :ref:`SpecTypeBookletReference`

- :ref:`SpecTypeConferenceProceedingsReference`

- :ref:`SpecTypeInBookReference`

- :ref:`SpecTypeInCollectionReference`

- :ref:`SpecTypeInConferenceProceedingsReference`

- :ref:`SpecTypeManualReference`

- :ref:`SpecTypeMastersOrPhDThesisReference`

- :ref:`SpecTypeMiscellaneousReference`

- :ref:`SpecTypeTechnicalReportReference`

.. _SpecTypeStringToStringMapping:

String to String Mapping
========================

This set of attributes specifies a mapping from one string to another string.
Generic attributes may be specified. Each generic attribute key shall be a
string. Each generic attribute value shall be a string.

This type is used by the following types:

- :ref:`SpecTypeToolConfigurationItemType`

.. _SpecTypeTextInMySTFormat:

Text in MyST Format
===================

The value shall be a string. It shall be a text in MyST format.

This type is used by the following types:

- :ref:`SpecTypeCitationGroupItemType`

- :ref:`SpecTypeGlossaryGroupItemType`

- :ref:`SpecTypeGlossaryTermItemType`

.. _SpecTypeToolGlossaryDocument:

Tool Glossary Document
======================

This set of attributes specifies the glossary of one document. Only the
``target`` attribute is mandatory. The explicit attributes for this type are:

header
    The attribute value shall be a string. It shall be the header of the
    document glossary.

md-source-paths
    The attribute value shall be a list of strings. It shall be the paths of
    the Markdown sources which the glossary covers.

rest-source-paths
    The attribute value shall be a list of strings. It shall be the paths of
    the reST sources which the glossary covers.

target
    The attribute value shall be a string. It shall be the target file of the
    document glossary.

This type is used by the following types:

- :ref:`SpecTypeToolGlossaryTask`

.. _SpecTypeToolGlossaryTask:

Tool Glossary Task
==================

This type refines the :ref:`SpecTypeToolTask` through the ``task-type``
attribute if the value is ``glossary``. This set of attributes specifies a
glossary task. The following explicit attributes are mandatory:

- ``license``

- ``project-groups``

The explicit attributes for this type are:

accepted-licenses
    The attribute value shall be a list of strings. It shall be the licenses
    which the produced files accept for a part whose license expression permits
    not the license.

automatically-generated-warning
    The attribute value shall be a string. It shall be the warning which every
    produced file carries. An empty warning adds no comment block to a file.

documents
    The attribute value shall be a list. Each list element shall be a
    :ref:`SpecTypeToolGlossaryDocument`. It shall be the document glossaries.

license
    The attribute value shall be a :ref:`SpecTypeSPDXLicenseIdentifier`. It
    shall be the license of the produced files.

project-groups
    The attribute value shall be a list. Each list element shall be an
    :ref:`SpecTypeUID`. It shall be the UIDs of the glossary group items of the
    project.

project-header
    The attribute value shall be a string. It shall be the header of the
    project glossary.

project-target
    The attribute value shall be an optional string. If the value is present,
    then it shall be the target file of the project glossary.

.. _SpecTypeToolInlineItem:

Tool Inline Item
================

This set of attributes specifies an item which the configuration adds to the
item cache. An example is a package item which a tree refers to and which only
a package build provides. All explicit attributes shall be specified. The
explicit attributes for this type are:

data
    The attribute value shall be a :ref:`SpecTypeToolInlineItemData`. It shall
    be the attributes of the item.

uid
    The attribute value shall be an :ref:`SpecTypeAbsoluteUID`. It shall be the
    UID of the item.

This type is used by the following types:

- :ref:`SpecTypeToolConfigurationItemType`

.. _SpecTypeToolInlineItemData:

Tool Inline Item Data
=====================

This set of attributes specifies the attributes of an inline item. Generic
attributes may be specified. Each generic attribute key shall be a
:ref:`SpecTypeName`. The attribute value may have any type. The generic
attributes are the attributes of the inline item.

This type is used by the following types:

- :ref:`SpecTypeToolInlineItem`

.. _SpecTypeToolItemCache:

Tool Item Cache
===============

This set of attributes specifies the item cache of a configuration. A
configuration which states no path states an empty item cache. None of the
explicit attributes is mandatory, they are all optional. The explicit
attributes for this type are:

cache-directory
    The attribute value shall be a string. It shall be the directory of the
    item cache.

enabled-set
    The attribute value shall be a list of strings. It shall be the enabled set
    of the item cache.

initialize-links
    The attribute value shall be a boolean. It shall be true, if the item cache
    initializes the links of the items, otherwise it shall be false.

paths
    The attribute value shall be a :ref:`SpecTypeToolItemCachePaths`. It shall
    be the specification item directories. A dictionary maps a directory to the
    UID prefix of the items which it holds.

permissive-type-errors
    The attribute value shall be a boolean. It shall be true, if a type error
    is a warning, otherwise it shall be false.

resolve-proxies
    The attribute value shall be a boolean. It shall be true, if the item cache
    resolves the proxy items, otherwise it shall be false.

spec-type-root-uid
    The attribute value shall be an optional string. If the value is present,
    then it shall be the UID of the root specification type item.

This type is used by the following types:

- :ref:`SpecTypeToolConfigurationItemType`

.. _SpecTypeToolItemCachePaths:

Tool Item Cache Paths
=====================

A value of this type shall be of one of the following variants:

- The value may be a set of attributes. A dictionary maps a specification item
  directory to the UID prefix of the items which it holds. Generic attributes
  may be specified. Each generic attribute key shall be a string. Each generic
  attribute value shall be a string.

- The value may be a list. Each list element shall be a string. A list gives
  the specification item directories. The items of a directory take the UID
  prefix which their path gives.

This type is used by the following types:

- :ref:`SpecTypeToolItemCache`

.. _SpecTypeToolSpecificationDocumentationTask:

Tool Specification Documentation Task
=====================================

This type refines the :ref:`SpecTypeToolTask` through the ``task-type``
attribute if the value is ``spec-documentation``. This set of attributes
specifies a specification documentation task. The following explicit attributes
are mandatory:

- ``license``

- ``target``

The explicit attributes for this type are:

accepted-licenses
    The attribute value shall be a list of strings. It shall be the licenses
    which the produced file accepts for a part whose license expression permits
    not the license.

automatically-generated-warning
    The attribute value shall be a string. It shall be the warning which the
    produced file carries. An empty warning adds no comment block to a file.

hierarchy-subsection-name
    The attribute value shall be a string. It shall be the name of the
    hierarchy subsection.

hierarchy-text
    The attribute value shall be a string. It shall be the text which
    introduces the hierarchy.

ignore
    The attribute value shall be a string. It shall be a regular expression.
    The documentation leaves out a type whose name it matches.

item-types-subsection-name
    The attribute value shall be a string. It shall be the name of the item
    types subsection.

label-prefix
    The attribute value shall be a string. It shall be the prefix of the labels
    of the documented types.

license
    The attribute value shall be a :ref:`SpecTypeSPDXLicenseIdentifier`. It
    shall be the license of the produced file.

root-type-uid
    The attribute value shall be a string. It shall be the UID of the root
    specification type item.

section-label-prefix
    The attribute value shall be a string. It shall be the prefix of the labels
    of the sections.

section-name
    The attribute value shall be a string. It shall be the name of the section.

target
    The attribute value shall be a string. It shall be the target file of the
    documentation.

value-types-subsection-name
    The attribute value shall be a string. It shall be the name of the value
    types subsection.

.. _SpecTypeToolSpecificationVerificationTask:

Tool Specification Verification Task
====================================

This type refines the :ref:`SpecTypeToolTask` through the ``task-type``
attribute if the value is ``spec-verification``. This set of attributes
specifies a specification verification task. All explicit attributes shall be
specified. The explicit attributes for this type are:

root-type
    The attribute value shall be a string. It shall be the UID of the root
    specification type item.

.. _SpecTypeToolTask:

Tool Task
=========

This set of attributes specifies a task of a tool. The configuration carries a
list of tasks. A tool performs every task of its type. The following explicit
attributes are mandatory:

- ``task-name``

- ``task-type``

The explicit attributes for this type are:

params
    The attribute value may have any type. If the value is present, then it
    shall be the parameters of the task. A task uses them as substitution
    variables.

task-name
    The attribute value shall be a :ref:`SpecTypeName`. It shall be the name of
    the task. The name shall be unique within the configuration. The messages
    of a tool use it to name the task.

task-type
    The attribute value shall be a :ref:`SpecTypeName`. It shall be the type of
    the task. This attribute is used for type refinements.

This type is refined by the following types:

- :ref:`SpecTypeToolGlossaryTask`

- :ref:`SpecTypeToolSpecificationDocumentationTask`

- :ref:`SpecTypeToolSpecificationVerificationTask`

This type is used by the following types:

- :ref:`SpecTypeToolConfigurationItemType`

.. _SpecTypeUID:

UID
===

The value shall be a string. It shall be a valid absolute or relative item UID.

This type is used by the following types:

- :ref:`SpecTypeLink`

- :ref:`SpecTypeToolGlossaryTask`
