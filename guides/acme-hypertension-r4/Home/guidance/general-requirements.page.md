---
topic: guidance-general-requirements
---

# {{page-title}}

## Conforming to this guide

The requirements of the FHIR standard and [FHIR Conformance Rules](http://hl7.org/fhir/R4/conformance-rules.html) apply. They also define the conformance verbs used in this guide: **SHALL**, **SHALL NOT**, **SHOULD**, **SHOULD NOT** and **MAY**.

Implementers should be familiar with the FHIR R4 standard, in particular:

* [FHIR Terminology requirements](http://hl7.org/fhir/R4/terminologies.html)
* [FHIR RESTful API](http://hl7.org/fhir/R4/http.html)
* [FHIR Search](http://hl7.org/fhir/R4/search.html)
* [FHIR Resource formats](http://hl7.org/fhir/R4/resource.html)
* [FHIR Data Types](http://hl7.org/fhir/R4/datatypes.html)

## Dependencies

This guide builds on these packages:

| Package | Version | Used for |
|---|---|---|
| `hl7.fhir.r4.core` | 4.0.1 | FHIR R4, including the vital signs blood pressure profile |
| `hl7.fhir.uv.extensions.r4` | 5.4.0 | Extensions from the FHIR extensions pack |
| `acme.base.r4` | 5.0.0 | ACME Base Profiles: the Hypertension Patient and Hypertension Practitioner profiles derive from ACME Base Patient and ACME Base Practitioner |

Every patient and practitioner therefore carries an ACME identifier (`https://fake-acme.org/fhir/NamingSystem/Patient-Identifier` and `https://fake-acme.org/fhir/NamingSystem/Practitioner-Identifier`).

## Must Support

Labelling an element Must Support means that systems that produce or consume resources SHALL provide support for the element in some meaningful way. In this guide that means:

* A **sending** system (the patient app or the practitioner app) SHALL populate a Must Support element when it has the data.
* A **receiving** system (the FHIR server or the practitioner app) SHALL store the element, and SHALL show it to the user where the element is clinically relevant. It SHALL NOT reject a resource because a Must Support element is missing, unless the element is also mandatory (minimum cardinality 1).

## Missing data

When a sending system has no value for a Must Support element, it leaves the element out.

When an element is mandatory but the value is unknown, the system SHALL send the [data-absent-reason](http://hl7.org/fhir/R4/extension-data-absent-reason.html) extension instead of a value, for example with code `unknown` or `asked-unknown`. For a coded element, the system MAY send a CodeableConcept with only a `text` that explains why the value is missing.

## Suppressed data

A system can withhold data for privacy or security reasons. It SHALL NOT tell the receiving system why data was withheld when doing so would reveal the data itself. A server SHALL leave such resources out of search results instead of returning them with the data removed.
