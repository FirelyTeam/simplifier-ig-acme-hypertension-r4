---
topic: {{ig-var: folder }}-{{ig-var: id }}
canonical: {{ig-var: url }}
resource-status: {{ig-var: status }}
computable-name: {{ig-var: name }}
expand: 2
---

## {{page-title}}

  {{page:Resource-Meta-Table}}

  {{ig-var: description }}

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
