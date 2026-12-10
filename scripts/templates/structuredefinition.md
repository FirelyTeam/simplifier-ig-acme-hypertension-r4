---
topic: structuredefinition-{{ig-var: id }}
canonical: {{ig-var: url }}
parent: {{ig-var: parent }}
resource-status: {{ig-var: status }}
computable-name: {{ig-var: name }}
expand: 2
view-modes: yes
view-filters: yes
---

## {{page-title}}

  {{page:profile-meta-table}}
  
  {{ig-var: description }}

  {{page:resource-view-tree}}

### Examples

<fql>
	from {{ig-var: base-type }}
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
