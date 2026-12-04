---
topic: structuredefinition-ht-condition
canonical: https://fake-acme.org/fhir/StructureDefinition/ht-condition
expand: 2
buttons: yes
---

## {{page-title}}

  {{page:profile-meta-table}}
  
  {{page:FQL-get-resource-description}}

  {{page:resource-view-tree}}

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
