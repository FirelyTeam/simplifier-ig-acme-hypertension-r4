---
topic: extension-{{ig-var: id }}
canonical: {{ig-var: url }}
expand: 2
buttons: yes
---

## {{page-title}}

  {{page:profile-meta-table}}
  
  {{page:FQL-get-resource-description}}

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
