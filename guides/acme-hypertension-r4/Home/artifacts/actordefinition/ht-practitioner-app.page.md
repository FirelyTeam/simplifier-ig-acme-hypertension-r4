---
topic: actordefinition-ht-practitioner-app
subject: Basic/ht-practitioner-app
expand: 2
---

## {{page-title}}

<table class="table meta-table">
  <tr>
    <td colspan="3">
      <i>Official URL:</i> <code><fql output="inline">for Basic where id = 'ht-practitioner-app' select extension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.url').value</fql></code>
    </td>
  </tr>
  <tr>
    <td>
      <i>Type:</i> <fql output="inline">for Basic where id = 'ht-practitioner-app' select extension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.type').value</fql>
    </td>
    <td>
      <i>Status:</i> <fql output="inline">for Basic where id = 'ht-practitioner-app' select modifierExtension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.status').value</fql>
    </td>
    <td>
      <i>Computable name:</i> <fql output="inline">for Basic where id = 'ht-practitioner-app' select extension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.name').value</fql>
    </td>
  </tr>
  <tr>
    <td colspan="3">
      <i>Capabilities:</i> <fql output="inline">for Basic where id = 'ht-practitioner-app' select '{{pagelink:capabilitystatement-' + extension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.capabilities').value.toString().split('/').last() + '}}'</fql>
    </td>
  </tr>
</table>

<fql output="inline">for Basic where id = 'ht-practitioner-app' select extension.where(url = 'http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition.description').value</fql>

The obligations of this actor are on the elements of the {{pagelink:structuredefinition-index, text:profiles}}; see {{pagelink:guidance-general-requirements, text:General Requirements}} for an overview.

{{page:Resource-View-Example}}
