---
topic: structuredefinition-ht-practitioner
canonical: https://fake-acme.org/fhir/StructureDefinition/ht-practitioner
parent: https://fake-acme.org/fhir/StructureDefinition/ACME-base-practitioner
resource-status: draft
computable-name: HtPractitioner
expand: 2
view-modes: yes
view-filters: yes
---

## {{page-title}}

  {{page:profile-meta-table}}
  
  Practitioner profile for healthcare providers involved in remote patient monitoring for hypertension. This profile captures essential identifying information for clinicians who prescribe antihypertensive medications, review blood pressure readings, adjust treatment plans, and provide clinical oversight for monitored patients. It requires practitioner identifiers and names to ensure proper attribution of clinical actions and support care team coordination.

  {{page:resource-view-tree}}

### Examples

<fql>
	from Practitioner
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
