---
topic: examples-index
---

## {{page-title}}

<fql>
	from
		Resource
	where 
		meta.profile.empty().not() and meta.profile[0] != 'http://hl7.org/fhir/5.0/StructureDefinition/profile-ActorDefinition'
	select
		Example: '{{pagelink:example-'+ id + '}}',
		ResourceType: typename(),
		ConformsToProfile: '{{pagelink:StructureDefinition-'+ meta.profile[0].split('/').last() + '}}'
	order by Example
</fql>