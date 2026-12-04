---
topic: extension-index
---

## {{page-title}}

<fql>
	from 
		StructureDefinition
	where 
		type = 'Extension' and derivation = 'constraint'
	select 
		Extension: '{{pagelink:extension-'+id+'}}', 
		Description: description,
		Canonical: url
	order by Extension
</fql>
