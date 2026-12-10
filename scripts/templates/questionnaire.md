---
topic: {{ig-var: folder }}-{{ig-var: id }}
canonical: {{ig-var: url }}
resource-status: {{ig-var: status }}
computable-name: {{ig-var: name }}
expand: yes
---

## {{page-title}}

  {{page:Resource-Meta-Table}}

  {{ig-var: description }}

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
