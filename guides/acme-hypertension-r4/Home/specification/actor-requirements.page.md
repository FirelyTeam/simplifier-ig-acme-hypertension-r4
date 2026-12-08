---
topic: specification-actor-requirements
---

# Actor Requirements

What each actor must do with each data element. Per actor, the table follows the {{pagelink:logical-index, text:logical models}}: every data element the actor has obligations for, indented under its parent, with the FHIR element in the {{pagelink:structuredefinition-index, text:profile}} that carries it and the actor's obligations for that element. Hover over a data element for its description. Profiled elements that are not part of a logical model come last.

The obligations follow from what the actor does with each resource: see {{pagelink:guidance-general-requirements, text:General Requirements}}.

<!-- ACTOR-REQUIREMENTS:START -->
### Patient Application

The patient-facing app that sends home blood pressure readings and shows the patient's care plan, goals and medication. See the {{pagelink:actordefinition-ht-patient-app, text:ActorDefinition}} and the {{pagelink:capabilitystatement-ht-patient-app, text:CapabilityStatement}}.

| Logical model element | FHIR element | Requirements |
|---|---|---|
| **{{pagelink:logical-ht-lm-blood-pressure, text:BloodPressureReading}}** |  |  |
| &emsp;<span title="Patient">patient</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.subject}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Who performed the measurement">performer</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.performer}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Measurement date/time">effectiveDateTime</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.effective[x]}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Measurement method">method</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.method}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Systolic pressure">systolic</span> |  |  |
| &emsp;&emsp;<span title="Systolic value">value</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:SystolicBP.valueQuantity.value}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Unit">unit</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:SystolicBP.valueQuantity.unit}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Diastolic pressure">diastolic</span> |  |  |
| &emsp;&emsp;<span title="Diastolic value">value</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:DiastolicBP.valueQuantity.value}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Unit">unit</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:DiastolicBP.valueQuantity.unit}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Reading status">status</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.status}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **{{pagelink:logical-ht-lm-management-plan, text:HypertensionManagementPlan}}** |  |  |
| &emsp;<span title="Plan identifier(s)">identifier</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.identifier}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Patient">patient</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.subject}} | SHALL correctly handle<br/>SHOULD display |
|  | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.subject}} | SHALL correctly handle<br/>SHOULD display |
|  | {{pagelink:structuredefinition-ht-goal, text:Goal.subject}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Plan status">status</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.status}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Plan category">category</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.category}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Coverage period">period</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.period}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Date created">created</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.created}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Plan author">author</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.author}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Related diagnosis">condition</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.addresses}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Blood pressure goals">goal</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.goal}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Goal description">description</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.description}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Lifecycle status">lifecycleStatus</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.lifecycleStatus}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Status date">statusDate</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.statusDate}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Who set the goal">expressedBy</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.expressedBy}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Target values">target</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.target}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Measure">measure</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.target.measure}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Target value">detailQuantity</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.target.detail[x]}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Due date">dueDate</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.target.due[x]}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Antihypertensive medications">medication</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.reference}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Medication">code</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.medication[x]}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Intent">intent</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.intent}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Authored on">authoredOn</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.authoredOn}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Prescriber">requester</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.requester}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Reason">reason</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.reasonReference}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Dosage instructions">dosageInstruction</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Dosage text">text</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.text}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Timing">timing</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.timing}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Dose per administration">dose</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.doseAndRate.dose[x]}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Route">route</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.route}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Planned activities">activity</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Activity code">code</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail.code}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Activity description">description</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail.description}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Activity status">status</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail.status}} | SHALL correctly handle<br/>SHOULD display |
| **{{pagelink:logical-ht-lm-patient, text:HypertensionPatient}}** |  |  |
| &emsp;<span title="Unique patient identifier(s)">identifier</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.identifier}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Patient name(s)">name</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.name}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Family name">family</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.name.family}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Given name(s)">given</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.name.given}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Administrative gender">gender</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.gender}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Date of birth">birthDate</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.birthDate}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Contact details">contact</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.contact}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Telecom details">telecom</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.contact.telecom}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Address">address</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.contact.address}} | SHALL correctly handle<br/>SHOULD display |
| **{{pagelink:logical-ht-lm-practitioner, text:HypertensionPractitioner}}** |  |  |
| &emsp;<span title="Practitioner identifier(s)">identifier</span> | {{pagelink:structuredefinition-ht-practitioner, text:Practitioner.identifier}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Practitioner name(s)">name</span> | {{pagelink:structuredefinition-ht-practitioner, text:Practitioner.name}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Clinical specialty">specialty</span> | {{pagelink:structuredefinition-ht-practitioner, text:Practitioner.qualification.code}} | SHALL correctly handle<br/>SHOULD display |
| *Not in a logical model* | | |
| | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:SystolicBP}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:DiastolicBP}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| | {{pagelink:structuredefinition-ht-patient, text:Patient.address}} | SHALL correctly handle<br/>SHOULD display |

### Practitioner Application

The clinician's remote patient monitoring app that reviews blood pressure readings and manages the diagnosis, care plan, goals and medication. See the {{pagelink:actordefinition-ht-practitioner-app, text:ActorDefinition}} and the {{pagelink:capabilitystatement-ht-practitioner-app, text:CapabilityStatement}}.

| Logical model element | FHIR element | Requirements |
|---|---|---|
| **{{pagelink:logical-ht-lm-blood-pressure, text:BloodPressureReading}}** |  |  |
| &emsp;<span title="Patient">patient</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.subject}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Who performed the measurement">performer</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.performer}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Measurement date/time">effectiveDateTime</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.effective[x]}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Measurement method">method</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.method}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Systolic pressure">systolic</span> |  |  |
| &emsp;&emsp;<span title="Systolic value">value</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:SystolicBP.valueQuantity.value}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Unit">unit</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:SystolicBP.valueQuantity.unit}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Diastolic pressure">diastolic</span> |  |  |
| &emsp;&emsp;<span title="Diastolic value">value</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:DiastolicBP.valueQuantity.value}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Unit">unit</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:DiastolicBP.valueQuantity.unit}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Reading status">status</span> | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.status}} | SHALL correctly handle<br/>SHOULD display |
| **{{pagelink:logical-ht-lm-condition, text:HypertensionDiagnosis}}** |  |  |
| &emsp;<span title="Patient">patient</span> | {{pagelink:structuredefinition-ht-condition, text:Condition.subject}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Clinical status">clinicalStatus</span> | {{pagelink:structuredefinition-ht-condition, text:Condition.clinicalStatus}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Verification status">verificationStatus</span> | {{pagelink:structuredefinition-ht-condition, text:Condition.verificationStatus}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Diagnosis code">code</span> | {{pagelink:structuredefinition-ht-condition, text:Condition.code}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Severity">severity</span> | {{pagelink:structuredefinition-ht-condition, text:Condition.severity}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Onset">onset</span> | {{pagelink:structuredefinition-ht-condition, text:Condition.onset[x]}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Supporting blood pressure readings">supportingEvidence</span> | {{pagelink:structuredefinition-ht-condition, text:Condition.evidence.detail}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **{{pagelink:logical-ht-lm-management-plan, text:HypertensionManagementPlan}}** |  |  |
| &emsp;<span title="Plan identifier(s)">identifier</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.identifier}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Patient">patient</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.subject}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
|  | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.subject}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
|  | {{pagelink:structuredefinition-ht-goal, text:Goal.subject}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Plan status">status</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.status}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Plan category">category</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.category}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Coverage period">period</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.period}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Date created">created</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.created}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Plan author">author</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.author}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Related diagnosis">condition</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.addresses}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Blood pressure goals">goal</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.goal}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Goal description">description</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.description}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Lifecycle status">lifecycleStatus</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.lifecycleStatus}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Status date">statusDate</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.statusDate}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Who set the goal">expressedBy</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.expressedBy}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Target values">target</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.target}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Measure">measure</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.target.measure}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Target value">detailQuantity</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.target.detail[x]}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Due date">dueDate</span> | {{pagelink:structuredefinition-ht-goal, text:Goal.target.due[x]}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Antihypertensive medications">medication</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.reference}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Medication">code</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.medication[x]}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Intent">intent</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.intent}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Authored on">authoredOn</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.authoredOn}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Prescriber">requester</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.requester}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Reason">reason</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.reasonReference}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Dosage instructions">dosageInstruction</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Dosage text">text</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.text}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Timing">timing</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.timing}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Dose per administration">dose</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.doseAndRate.dose[x]}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;&emsp;<span title="Route">route</span> | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.route}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Planned activities">activity</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Activity code">code</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail.code}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Activity description">description</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail.description}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Activity status">status</span> | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail.status}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **{{pagelink:logical-ht-lm-patient, text:HypertensionPatient}}** |  |  |
| &emsp;<span title="Unique patient identifier(s)">identifier</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.identifier}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Patient name(s)">name</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.name}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Family name">family</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.name.family}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Given name(s)">given</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.name.given}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Administrative gender">gender</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.gender}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Date of birth">birthDate</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.birthDate}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Contact details">contact</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.contact}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Telecom details">telecom</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.contact.telecom}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;&emsp;<span title="Address">address</span> | {{pagelink:structuredefinition-ht-patient, text:Patient.contact.address}} | SHALL correctly handle<br/>SHOULD display |
| **{{pagelink:logical-ht-lm-practitioner, text:HypertensionPractitioner}}** |  |  |
| &emsp;<span title="Practitioner identifier(s)">identifier</span> | {{pagelink:structuredefinition-ht-practitioner, text:Practitioner.identifier}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Practitioner name(s)">name</span> | {{pagelink:structuredefinition-ht-practitioner, text:Practitioner.name}} | SHALL correctly handle<br/>SHOULD display |
| &emsp;<span title="Clinical specialty">specialty</span> | {{pagelink:structuredefinition-ht-practitioner, text:Practitioner.qualification.code}} | SHALL correctly handle<br/>SHOULD display |
| *Not in a logical model* | | |
| | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:SystolicBP}} | SHALL correctly handle<br/>SHOULD display |
| | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:DiastolicBP}} | SHALL correctly handle<br/>SHOULD display |
| | {{pagelink:structuredefinition-ht-patient, text:Patient.address}} | SHALL correctly handle<br/>SHOULD display |
<!-- ACTOR-REQUIREMENTS:END -->
