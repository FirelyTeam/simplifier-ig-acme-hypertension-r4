---
topic: structuredefinition-ht-care-plan
canonical: https://fake-acme.org/fhir/StructureDefinition/ht-care-plan
parent: http://hl7.org/fhir/StructureDefinition/CarePlan
resource-status: draft
computable-name: HtCarePlan
expand: 2
view-modes: yes
view-filters: yes
---

## {{page-title}}

  {{page:profile-meta-table}}
  
  Care plan profile for structured hypertension clinical management in a remote patient monitoring context. This profile defines a comprehensive care plan that coordinates all aspects of hypertension management, including monitoring schedules, treatment goals, medication regimens, and lifestyle modifications. It references blood pressure goals, medication requests, and activity definitions, providing a cohesive framework for managing the patient's condition. The plan tracks the care team involved and ensures proper categorization as a hypertension clinical management plan.

  {{page:resource-view-tree}}

### Examples

<fql>
	from CarePlan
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
