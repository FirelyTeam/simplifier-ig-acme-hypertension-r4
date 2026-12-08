---
topic: {{ig-var: folder }}-index
---

## {{page-title}}

<fql>
	from 
		{{ig-var: type }}
	select 
		Name: '{{pagelink:{{ig-var: folder }}-' + id + '}}',
		Description: description,
		Canonical: url
	order by 
		Name
</fql>
