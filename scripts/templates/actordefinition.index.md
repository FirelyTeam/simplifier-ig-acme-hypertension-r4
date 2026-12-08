---
topic: {{ig-var: folder }}-index
---

## {{page-title}}

The actors of this guide: the systems the obligations in the profiles apply to. ActorDefinition is an R5 resource; in R4 each actor is a Basic resource that conforms to the [cross-version ActorDefinition profile](https://hl7.org/fhir/uv/xver-r5.r4/0.1.0/StructureDefinition-profile-ActorDefinition.html).

<fql>
	from
		Basic
	where
		code.coding.code = 'ActorDefinition'
	select
		Name: '{{pagelink:{{ig-var: folder }}-' + id + '}}',
		Title: extension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.title').value,
		Canonical: extension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.url').value
	order by
		Name
</fql>
