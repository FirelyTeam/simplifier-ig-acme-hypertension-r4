---
topic: structuredefinition-ht-patient
canonical: https://fake-acme.org/fhir/StructureDefinition/ht-patient
parent: https://fake-acme.org/fhir/StructureDefinition/ACME-base-patient
resource-status: draft
computable-name: HtPatient
expand: 2
view-modes: yes
view-filters: yes
---

## {{page-title}}

  {{page:profile-meta-table}}
  
  Patient profile for individuals enrolled in a remote hypertension monitoring program. This profile ensures that essential demographic and contact information is captured for patients undergoing hypertension management. It mandates key identifying information including name (family and given names), gender (required for clinical risk assessment), date of birth, and contact details. These data elements are critical for patient identification, risk stratification, communication, and coordination of care in a remote monitoring context.

  {{page:resource-view-tree}}

### Examples

<fql>
	from Patient
	where meta.profile contains %canonical
	select
		Example: '{{pagelink:example-' + id + '}}'
	order by Example
</fql>

### Referenced by

<fql>
	from StructureDefinition
	where exists(differential.element.type.targetProfile)
		and differential.element.type.targetProfile contains %canonical
	select
		Profile: '{{pagelink:structuredefinition-' + id + '}}',
		Description: description
	order by Profile
</fql>

### Terminology Bindings

  {{page:fql-profile-bindings}}

### Constraints

  {{page:fql-profile-constraints}}
