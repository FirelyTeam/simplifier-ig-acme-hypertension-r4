---
topic: capabilitystatement-index
---

## {{page-title}}

<fql>
	from 
		CapabilityStatement
	select 
		Name: '{{pagelink:capabilitystatement-' + id + '}}',
		Description: description,
		Canonical: url
	order by 
		Name
</fql>
