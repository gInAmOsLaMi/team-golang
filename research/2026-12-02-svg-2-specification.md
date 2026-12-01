# SVG 2 Specification

- Query: (direct URL)
- Source: <https://www.w3.org/TR/SVG2/>
- Retrieved: 2026-12-01T19:31:45.568039+00:00

Scalable Vector Graphics (SVG) 2
Scalable Vector Graphics (SVG) 2
W3C Candidate Recommendation Snapshot
06 October 2026
More details about this document
This version:
https://www.w3.org/TR/2026/CR-SVG2-20261006/
Latest version:
https://www.w3.org/TR/SVG2/
Latest editor's draft:
https://w3c.github.io/svgwg/svg2-draft/
History:
https://www.w3.org/standards/history/SVG2/
Implementation report:
https://wpt.fyi/results/svg
Test suite:
https://github.com/web-platform-tests/wpt/tree/master/svg
Single page version:
https://www.w3.org/TR/2026/CR-SVG2-20261006/single-page.html
Feedback:
https://github.com/w3c/svgwg/issues/
Public comments:
www-svg@w3.org
(
archive
)
Editors:
Karl Dubost, Apple, Inc. <
karlcow@apple.com
>
Divyansh Mangal, Microsoft Co. <
dmangal@microsoft.com
>
Dirk Schulze, Adobe Systems <
dschulze@adobe.com
>
Virali Purbey, Microsoft Co. <
viralipurbey@microsoft.com
>
Former Editors:
Nikos Andronikos, Canon, Inc. <
nikos.andronikos@cisra.canon.com.au
>
Rossen Atanassov, Microsoft Co. <
ratan@microsoft.com
>
Tavmjong Bah, Invited Expert <
tavmjong@free.fr
>
Amelia Bellamy-Royds, Invited Expert <
amelia.bellamy.royds@gmail.com
>
Brian Birtles, Mozilla Japan <
bbirtles@mozilla.com
>
Bogdan Brinza, Microsoft Co. <
bbrinza@microsoft.com
>
Cyril Concolato, Telecom ParisTech <
cyril.concolato@telecom-paristech.fr
>
Erik Dahlström, Invited Expert <
erik@dahlström.net
>
Chris Lilley, W3C <
chris@w3.org
>
Cameron McCormack, Mozilla Corporation <
cam@mcc.id.au
>
David Storey,  Microsoft Co. <
dstorey@microsoft.com
>
Doug Schepers, W3C <
schepers@w3.org
>
Richard Schwerdtfeger, IBM <
schwer@us.ibm.com
>
Satoru Takagi, KDDI Corporation <
sa-takagi@kddi.com
>
Jonathan Watt, Mozilla Corporation <
jwatt@jwatt.org
>
Eric Willigers, Google
Copyright
© 2026
World Wide Web Consortium
.
W3C
®
liability
,
trademark
and
permissive document license
rules apply.
Abstract
This specification defines the features and syntax for Scalable
Vector Graphics (SVG) Version 2. SVG is a language based on XML for describing
two-dimensional vector and mixed vector/raster graphics. SVG content is stylable,
scalable to different display resolutions, and can be viewed stand-alone,
mixed with HTML content, or embedded using XML namespaces within other XML languages.
SVG also supports dynamic changes; script can be used to create interactive documents,
and animations can be performed using declarative animation features or by using script.
Status of This Document
This section describes the status of this document at the time of its
publication. A list of current W3C
publications and the latest revision of this technical report can be found in
the
W3C standards and drafts index
.
This document is the 06 October 2026
Candidate Recommendation Snapshot
of SVG 2.  This version of SVG
builds upon
SVG 1.1 Second Edition
by improving the usability of the language and by adding new features commonly
requested by authors.  The
Changes
appendix lists all
of the changes that have been made since SVG 1.1 Second Edition.
Comments on this Candidate Recommendation Snapshot are welcome.
Feedback and error reports can be filed using
Github issues
. Comments can otherwise be sent to
www-svg@w3.org
,
the public email list for issues related to vector graphics on the Web. This list is
archived
and
senders must agree to have their message publicly archived from their
first posting. To subscribe send an email to
www-svg-request@w3.org
with
the word
subscribe
in the subject line.
An
implementation report
will be produced using the
test suite
.
The specification includes a number of annotations that the Working Group is
  using to record links to meeting minutes and resolutions where specific decisions
  about SVG features have been made. Different coloring is also used to mark the
  maturity of different sections of the specification:
a red background indicates a section that is either unchanged since SVG
    1.1 (and which therefore still requires review and possible rewriting for
    SVG 2), or a section that is new but still requires substantial work
a yellow background indicates a section from SVG 1.1 that has been reviewed
    and rewritten if necessary, or a new section that is complete and ready
    for the rest of the Working Group to review
a white background indicates a section, either from SVG 1.1 or new for
    SVG 2, that has been reviewed by the Working Group and which is ready
    for wider review
In this Candidate Recommendation Snapshot, by default, the background colors indicating
  section maturity are hidden and only annotations that record specific
  requirements for SVG 2 as part of our requirements gathering exercise are
  visible.  To view the section maturity background colors and any additional
  annotations, the "All annotations" alternate style sheet can be used.
This document was published by the
SVG Working Group
as a Candidate Recommendation Snapshot using the
Recommendation track
.
Publication as a Candidate Recommendation does not imply endorsement by W3C and its Members.
A Candidate Recommendation Snapshot has received
wide review
, is intended to gather implementation experience, and has commitments from Working Group members to
royalty-free licensing
for implementations.
This Candidate Recommendation is expected to advance to Recommendation no earlier than 01 December 2026.
This document was produced by a group operating under the
W3C Patent Policy
.
W3C maintains a
public list of any patent disclosures
made in connection with the deliverables of the group; that page also includes
instructions for disclosing a patent. An individual who has actual knowledge of
a patent that the individual believes contains
Essential Claim(s)
must disclose the information in accordance with
section 6 of the W3C Patent Policy
.
This document is governed by the
18 August 2025 W3C Process Document
.
All features in this specification depend upon implementation in browsers
or authoring tools. If a feature is not certain to be implemented, we define
that feature as "at risk". At-risk features will be removed from the current
specification, and may be included in future versions of the specification. If
an at-risk feature is particularly important to authors of SVG, those authors
are encouraged to give feedback to implementers regarding its priority. The
following features are at risk, and may be dropped during the CR period:
More than one
‘
title
’
or
‘
desc
’
to provide localisation
Nested links
vector-effect
options other than
non-scaling-stroke
Table of Contents
1.
Introduction
1.1.
About SVG
1.2.
Compatibility with other standards efforts
1.3.
Relationship to previous versions of this standard
1.4.
Normative Terminology
2.
Conformance Criteria
2.1.
Overview
2.2.
Processing modes
2.2.1.
Features
2.2.2.
Dynamic interactive mode
2.2.3.
Animated mode
2.2.4.
Secure animated mode
2.2.5.
Static mode
2.2.6.
Secure static mode
2.3.
Processing modes for SVG sub-resource documents
2.3.1.
Examples
2.4.
Document Conformance Classes
2.4.1.
Conforming SVG DOM Subtrees
2.4.2.
Conforming SVG Markup Fragments
2.4.3.
Conforming XML-Compatible SVG Markup Fragments
2.4.4.
Conforming XML-Compatible SVG DOM Subtrees
2.4.5.
Conforming SVG Stand-Alone Files
2.4.6.
Error processing
2.5.
Software Conformance Classes
2.5.1.
Conforming SVG Generators
2.5.2.
Conforming SVG Authoring Tools
2.5.3.
Conforming SVG Servers
2.5.4.
Conforming SVG Interpreters
2.5.5.
Conforming SVG Viewers
2.5.5.1.
Printing implementation notes
2.5.6.
Conforming High-Quality SVG Viewer
3.
Rendering Model
3.1.
Introduction
3.2.
The rendering tree
3.2.1.
Definitions
3.2.2.
Rendered versus non-rendered elements
3.2.3.
Controlling visibility: the effect of the ‘
display
’ and ‘
visibility
’
properties
3.2.4.
Re-used graphics
3.3.
The painters model
3.4.
Rendering order
3.4.1.
Establishing a stacking context in SVG
3.5.
How elements are rendered
3.6.
How groups are rendered
3.6.1.
Object and group opacity: the
effect of the ‘
opacity
’ property
3.7.
Types of graphics elements
3.7.1.
Painting shapes and text
3.7.2.
Painting raster images
3.8.
Filtering painted regions
3.9.
Clipping and masking
3.10.
Parent compositing
3.11.
The effect of the ‘
overflow
’
property
4.
Basic Data Types and Interfaces
4.1.
Definitions
4.2.
Attribute syntax
4.2.1.
Real number precision
4.2.2.
Clamping values which are restricted to a particular range
4.3.
SVG DOM overview
4.3.1.
Dependencies for SVG DOM support
4.3.2.
Naming conventions
4.3.3.
Elements in the SVG DOM
4.3.4.
Reflecting content attributes in the DOM
4.3.5.
Synchronizing reflected values
4.3.6.
Reflecting an empty initial value
4.3.7.
Invalid values
4.4.
DOM interfaces for SVG elements
4.4.1.
Interface SVGElement
4.4.2.
Interface SVGGraphicsElement
4.4.3.
Interface SVGGeometryElement
4.5.
DOM interfaces for basic data types
4.5.1.
Interface SVGNumber
4.5.2.
Interface SVGLength
4.5.3.
Interface SVGAngle
4.5.4.
List interfaces
4.5.5.
Interface SVGNumberList
4.5.6.
Interface SVGLengthList
4.5.7.
Interface SVGStringList
4.6.
DOM interfaces for reflecting animatable SVG attributes
4.6.1.
Interface SVGAnimatedBoolean
4.6.2.
Interface SVGAnimatedEnumeration
4.6.3.
Interface SVGAnimatedInteger
4.6.4.
Interface SVGAnimatedNumber
4.6.5.
Interface SVGAnimatedLength
4.6.6.
Interface SVGAnimatedAngle
4.6.7.
Interface SVGAnimatedString
4.6.8.
Interface SVGAnimatedRect
4.6.9.
Interface SVGAnimatedNumberList
4.6.10.
Interface SVGAnimatedLengthList
4.7.
Other DOM interfaces
4.7.1.
Interface SVGUnitTypes
4.7.2.
Mixin SVGTests
4.7.3.
Mixin SVGFitToViewBox
4.7.4.
Mixin SVGURIReference
5.
Document Structure
5.1.
Defining an SVG document fragment: the
‘svg’
element
5.1.1.
Overview
5.1.2.
Namespace
5.1.3.
Definitions
5.1.4.
The
‘svg’
element
5.2.
Grouping: the
‘g’
element
5.2.1.
Overview
5.2.2.
The
‘g’
element
5.3.
Defining content for reuse, and the
‘defs’
element
5.3.1.
Overview
5.3.2.
The
‘defs’
element
5.4.
The
‘symbol’
element
5.4.1.
Attributes
5.4.2.
Notes on symbols
5.5.
The
‘use’
element
5.5.1.
The use-element shadow tree
5.5.2.
Layout of re-used graphics
5.5.3.
Style Scoping and Inheritance
5.5.4.
Animations in use-element shadow trees
5.5.5.
Event handling in use-element shadow trees
5.6.
Conditional processing
5.6.1.
Conditional processing overview
5.6.2.
Definitions
5.6.3.
The
‘switch’
element
5.6.4.
The
‘requiredExtensions’
attribute
5.6.5.
The
‘systemLanguage’
attribute
5.7.
The
‘desc’
and
‘title’
elements
5.7.1.
Definition
5.8.
The
‘metadata’
element
5.9.
HTML metadata elements
5.10.
Foreign namespaces and private data
5.11.
Common attributes
5.11.1.
Definitions
5.11.2.
Attributes common to all elements:
‘id’
5.11.3.
The
‘lang’
and
‘xml:lang’
attributes
5.11.4.
The
‘xml:space’
attribute
5.11.5.
The
‘tabindex’
attribute
5.11.6.
The
‘autofocus’
attribute
5.11.7.
The
‘data-*’
attributes
5.12.
WAI-ARIA attributes
5.12.1.
Definitions
5.12.2.
Role attribute
5.12.3.
State and property attributes (all aria- attributes)
5.12.4.
Implicit and Allowed ARIA Semantics
5.13.
DOM interfaces
5.13.1.
Extensions to the Document interface
5.13.2.
Interface SVGSVGElement
5.13.3.
Interface SVGGElement
5.13.4.
Interface SVGDefsElement
5.13.5.
Interface SVGDescElement
5.13.6.
Interface SVGMetadataElement
5.13.7.
Interface SVGTitleElement
5.13.8.
Interface SVGSymbolElement
5.13.9.
Interface SVGUseElement
5.13.10.
Interface SVGUseElementShadowRoot
5.13.11.
Interface ShadowAnimation
5.13.12.
Interface SVGSwitchElement
5.13.13.
Mixin GetSVGDocument
6.
Styling
6.1.
Styling SVG content using CSS
6.2.
Inline style sheets: the
‘style’
element
6.3.
External style sheets: the effect of the HTML
‘link’
element
6.4.
Style sheets in HTML documents
6.5.
Element-specific styling: the
‘class’
and
‘style’
attributes
6.6.
Presentation attributes
6.7.
Required properties
6.8.
User agent style sheet
6.9.
Required CSS features
6.10.
DOM interfaces
6.10.1.
Interface SVGStyleElement
7.
Geometry Properties
7.1.
Horizontal center coordinate: The
‘
cx
’ property
7.2.
Vertical center coordinate: The ‘
cy
’
property
7.3.
Radius: The ‘
r
’ property
7.4.
Horizontal radius: The ‘
rx
’
property
7.5.
Vertical radius: The ‘
ry
’
property
7.6.
Horizontal coordinate: The ‘
x
’ property
7.7.
Vertical coordinate: The ‘
y
’
property
7.8.
Sizing properties: the effect of the
‘
width
’ and ‘
height
’
properties
8.
Coordinate Systems, Transformations and Units
8.1.
Introduction
8.2.
Computing the equivalent transform of an SVG viewport
8.3.
The initial viewport
8.4.
The initial coordinate system
8.5.
The ‘
transform
’ property
8.6.
The
‘viewBox’
attribute
8.7.
The
‘preserveAspectRatio’
attribute
8.8.
Establishing a new SVG viewport
8.9.
Units
8.10.
Bounding boxes
8.11.
Object bounding box units
8.12.
Intrinsic sizing properties of SVG content
8.13.
Vector effects
8.13.1.
Computing the vector effects
8.13.2.
Computing the vector effects for nested viewport coordinate systems
8.13.3.
Examples of vector effects
8.14.
DOM interfaces
8.14.1.
Interface SVGTransform
8.14.2.
Interface SVGTransformList
8.14.3.
Interface SVGAnimatedTransformList
8.14.4.
Interface SVGPreserveAspectRatio
8.14.5.
Interface SVGAnimatedPreserveAspectRatio
9.
Paths
9.1.
Introduction
9.2.
The
‘path’
element
9.3.
Path data
9.3.1.
General information about path data
9.3.2.
Specifying path data: the ‘
d
’ property
9.3.3.
The
"moveto"
commands
9.3.4.
The
"closepath"
command
9.3.5.
The
"lineto"
commands
9.3.6.
The cubic Bézier curve commands
9.3.7.
The quadratic Bézier curve commands
9.3.8.
The elliptical arc curve commands
9.3.9.
The grammar for path data
9.4.
Path directionality
9.5.
Implementation notes
9.5.1.
Out-of-range elliptical arc parameters
9.5.2.
Reflected control points
9.5.3.
Zero-length path segments
9.5.4.
Error handling in path data
9.6.
Distance along a path
9.6.1.
The
‘pathLength’
attribute
