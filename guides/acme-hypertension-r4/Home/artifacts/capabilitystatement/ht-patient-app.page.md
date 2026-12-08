---
topic: capabilitystatement-ht-patient-app
canonical: https://fake-acme.org/fhir/CapabilityStatement/ht-patient-app
expand: 2
---

## {{page-title}}

  {{page:Resource-Meta-Table}}

  {{page:FQL-get-resource-description}}

### Supported profiles

<fql>
	from CapabilityStatement
	where url = %canonical
	select join rest.resource { Resource: type, Profile: supportedProfile }
</fql>

### Capabilities

{{render}}

### Formal views

{{page:Resource-View-Example}}
