---
topic: structuredefinition-ht-goal
canonical: https://fake-acme.org/fhir/StructureDefinition/ht-goal
parent: http://hl7.org/fhir/StructureDefinition/Goal
resource-status: draft
computable-name: HtGoal
expand: 2
view-modes: yes
view-filters: yes
---

## {{page-title}}

  {{page:profile-meta-table}}
  
  Goal profile for defining blood pressure targets and treatment objectives in remote patient monitoring for hypertension. This profile captures specific, measurable goals such as target systolic and diastolic blood pressure ranges, lifestyle modification objectives, and medication adherence targets. It tracks the lifecycle status of goals, who expressed or set the goal, and when the goal status was last updated. The profile ensures goals are properly linked to the patient and, when applicable, to the practitioner who established them.

  {{page:resource-view-tree}}

### Examples

<fql>
	from Goal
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
