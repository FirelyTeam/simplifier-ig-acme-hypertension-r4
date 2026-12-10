---
topic: structuredefinition-ht-condition
canonical: https://fake-acme.org/fhir/StructureDefinition/ht-condition
parent: http://hl7.org/fhir/StructureDefinition/Condition
resource-status: draft
computable-name: HtCondition
expand: 2
view-modes: yes
view-filters: yes
---

## {{page-title}}

  {{page:profile-meta-table}}
  
  Condition profile representing a hypertension diagnosis for patients enrolled in remote monitoring programs. This profile captures the clinical status, verification status, and severity of hypertensive disorders. It requires coded hypertension diagnoses (hypertensive disorder, systemic arterial, or more specific subtypes) and tracks the onset date and clinical course. The profile ensures that the diagnosis is properly verified and linked to the patient being monitored, supporting accurate clinical decision-making and treatment planning.

  {{page:resource-view-tree}}

### Examples

<fql>
	from Condition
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
