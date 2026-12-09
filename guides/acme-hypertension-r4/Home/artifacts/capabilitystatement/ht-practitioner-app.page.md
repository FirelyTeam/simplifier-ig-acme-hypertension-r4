---
topic: capabilitystatement-ht-practitioner-app
canonical: https://fake-acme.org/fhir/CapabilityStatement/ht-practitioner-app
resource-status: active
computable-name: HtPractitionerApp
expand: 2
---

## {{page-title}}

  {{page:Resource-Meta-Table}}

  Expected capabilities of the practitioner remote patient monitoring application in the hypertension remote monitoring program. The app reviews blood pressure trends and check-in questionnaires, and manages the patient's diagnosis, goals, care plan and antihypertensive medication.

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
