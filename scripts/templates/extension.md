---
topic: extension-{{ig-var: id }}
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

### Used by

<fql>
	from StructureDefinition
	where exists(differential.element.type.profile)
		and differential.element.type.profile contains %canonical
	select
		Profile: '{{pagelink:structuredefinition-' + id + '}}',
		Description: description
	order by Profile
</fql>
