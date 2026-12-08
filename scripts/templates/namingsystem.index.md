---
topic: namingsystem-index
---

## {{page-title}}

<fql>
	from
		NamingSystem
	select
		Name: '{{pagelink:namingsystem-' + id + '}}',
		Description: description,
		System: uniqueId.where(type = 'uri').value
	order by
		Name
</fql>
