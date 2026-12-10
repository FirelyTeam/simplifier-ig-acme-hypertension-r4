---
topic: structuredefinition-ht-blood-pressure
canonical: https://fake-acme.org/fhir/StructureDefinition/ht-blood-pressure
parent: http://hl7.org/fhir/StructureDefinition/bp
resource-status: draft
computable-name: HtBloodPressure
expand: 2
view-modes: yes
view-filters: yes
---

## {{page-title}}

  {{page:profile-meta-table}}
  
  Blood pressure observation profile for remote patient monitoring of hypertension. This profile constrains the vital signs blood pressure profile to capture systolic and diastolic measurements from patients, including the measurement method (e.g., manual, automatic device, home monitoring device). The profile ensures that blood pressure readings are linked to the monitored patient and tracks who performed the measurement, enabling healthcare providers to monitor trends and adjust treatment plans accordingly.

  {{page:resource-view-tree}}

### Examples

<fql>
	from Observation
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
