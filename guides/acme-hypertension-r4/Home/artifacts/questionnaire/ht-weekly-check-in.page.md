---
topic: questionnaire-ht-weekly-check-in
canonical: https://fake-acme.org/fhir/Questionnaire/ht-weekly-check-in
resource-status: active
computable-name: HtWeeklyCheckIn
expand: yes
---

## {{page-title}}

  {{page:Resource-Meta-Table}}

  Weekly self-reported check-in for patients enrolled in the hypertension remote monitoring program, covering medication adherence, symptoms and lifestyle. Patients complete it in the patient app; the care team reviews the responses alongside the home blood pressure readings.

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
