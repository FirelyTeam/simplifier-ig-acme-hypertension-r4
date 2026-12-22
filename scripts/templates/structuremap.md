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

### Map

The map in the FHIR Mapping Language (FML). The source is JSON in the shape of a logical model; `resourceType` holds the logical model's canonical URL, which is how the HL7 Java validator recognises it.

{{render}}

### Sample source

```json
{{ig-var: map-source }}
```

### Result

The sample transformed by this map: {{pagelink:example-{{ig-var: id }}-result}}. It is validated against the profiles it claims, like every other example.

### Formal views

{{page:Resource-View-Example}}
