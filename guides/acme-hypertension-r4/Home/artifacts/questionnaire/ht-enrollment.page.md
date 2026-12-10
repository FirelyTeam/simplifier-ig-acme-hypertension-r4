---
topic: questionnaire-ht-enrollment
canonical: https://fake-acme.org/fhir/Questionnaire/ht-enrollment
resource-status: active
computable-name: HtEnrollment
expand: yes
---

## {{page-title}}

  {{page:Resource-Meta-Table}}

  One-time intake for patients who join the hypertension remote monitoring program, covering the home blood pressure monitor, health history and reminder preferences. Patients complete it in the patient app when they enroll; the care team uses it to set up monitoring and the care plan.

### Questionnaire

<tabs>
	<tab title="Form">
		{{form, buttons}}
	</tab>
	<tab title="Items">
		{{render}}
	</tab>
</tabs>

### Responses

<fql>
	from QuestionnaireResponse
	where questionnaire.startsWith(%canonical)
	select
		Response: '{{pagelink:example-' + id + '}}',
		Status: status,
		Authored: authored
	order by Response
</fql>

### Formal views

{{page:Resource-View-Example}}
