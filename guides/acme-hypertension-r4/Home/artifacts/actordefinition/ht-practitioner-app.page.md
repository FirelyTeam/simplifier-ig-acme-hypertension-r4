---
topic: actordefinition-ht-practitioner-app
subject: Basic/ht-practitioner-app
expand: 2
---

## {{page-title}}

<fql>
	from
		Basic
	where
		id = 'ht-practitioner-app'
	select
		Title: extension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.title').value,
		Canonical: extension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.url').value,
		Type: extension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.type').value,
		Capabilities: extension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.capabilities').value,
		Description: extension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.description').value
</fql>

The obligations of this actor are on the elements of the {{pagelink:structuredefinition-index, text:profiles}}; see {{pagelink:guidance-general-requirements, text:General Requirements}} for an overview.

### Content

{{page:Resource-View-Render}}
