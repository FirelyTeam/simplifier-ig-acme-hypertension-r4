---
topic: capabilitystatement-ht-patient-app
canonical: https://fake-acme.org/fhir/CapabilityStatement/ht-patient-app
resource-status: active
computable-name: HtPatientApp
expand: 2
---

## {{page-title}}

  {{page:Resource-Meta-Table}}

  Expected capabilities of the patient-facing mobile application in the hypertension remote monitoring program. The app submits home blood pressure readings and weekly check-in questionnaire responses, and reads the patient's own care plan, goals and medications.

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
