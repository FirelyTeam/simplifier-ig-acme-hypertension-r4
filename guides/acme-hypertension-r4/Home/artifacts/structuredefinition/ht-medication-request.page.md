---
topic: structuredefinition-ht-medication-request
canonical: https://fake-acme.org/fhir/StructureDefinition/ht-medication-request
parent: http://hl7.org/fhir/StructureDefinition/MedicationRequest
resource-status: draft
computable-name: HtMedicationRequest
expand: 2
view-modes: yes
view-filters: yes
---

## {{page-title}}

  {{page:profile-meta-table}}
  
  Medication request profile for antihypertensive medications prescribed as part of remote patient monitoring for hypertension. This profile captures prescription orders for blood pressure-lowering medications, including the medication details, dosage instructions, and prescribing information. It ensures that medication requests are properly linked to the monitored patient and the prescribing practitioner, with clear documentation of the authoring date and dosing regimen. The profile supports medication adherence tracking and enables healthcare providers to adjust treatment based on remote blood pressure monitoring results.

  {{page:resource-view-tree}}

### Examples

<fql>
	from MedicationRequest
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
