---
topic: specification-actor-requirements
---

# Actor Requirements

What each actor must do with each data element. A row is an element that a profile of this guide constrains and that has an obligation for the actor: the element of the {{pagelink:logical-index, text:logical model}} it comes from, the FHIR element in the {{pagelink:structuredefinition-index, text:profile}} that carries it, and the actor's obligations for that element. Elements that are not part of a logical model come last, with a dash.

The obligations follow from what the actor does with each resource: see {{pagelink:guidance-general-requirements, text:General Requirements}}.

<!-- ACTOR-REQUIREMENTS:START -->
### Patient Application

The patient-facing app that sends home blood pressure readings and shows the patient's care plan, goals and medication. See the {{pagelink:actordefinition-ht-patient-app, text:ActorDefinition}} and the {{pagelink:capabilitystatement-ht-patient-app, text:CapabilityStatement}}.

| Logical model element | FHIR element | Requirements |
|---|---|---|
| **BloodPressureReading.patient**<br/>Patient | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.subject}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.performer**<br/>Who performed the measurement | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.performer}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.effectiveDateTime**<br/>Measurement date/time | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.effective[x]}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.method**<br/>Measurement method | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.method}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.systolic.value**<br/>Systolic value | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:SystolicBP.valueQuantity.value}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.systolic.unit**<br/>Unit | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:SystolicBP.valueQuantity.unit}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.diastolic.value**<br/>Diastolic value | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:DiastolicBP.valueQuantity.value}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.diastolic.unit**<br/>Unit | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:DiastolicBP.valueQuantity.unit}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.status**<br/>Reading status | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.status}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.identifier**<br/>Plan identifier(s) | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.identifier}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.patient**<br/>Patient | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.subject}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.patient**<br/>Patient | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.subject}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.patient**<br/>Patient | {{pagelink:structuredefinition-ht-goal, text:Goal.subject}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.status**<br/>Plan status | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.status}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.category**<br/>Plan category | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.category}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.period**<br/>Coverage period | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.period}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.created**<br/>Date created | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.created}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.author**<br/>Plan author | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.author}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.condition**<br/>Related diagnosis | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.addresses}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal**<br/>Blood pressure goals | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.goal}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.description**<br/>Goal description | {{pagelink:structuredefinition-ht-goal, text:Goal.description}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.lifecycleStatus**<br/>Lifecycle status | {{pagelink:structuredefinition-ht-goal, text:Goal.lifecycleStatus}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.statusDate**<br/>Status date | {{pagelink:structuredefinition-ht-goal, text:Goal.statusDate}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.expressedBy**<br/>Who set the goal | {{pagelink:structuredefinition-ht-goal, text:Goal.expressedBy}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.target**<br/>Target values | {{pagelink:structuredefinition-ht-goal, text:Goal.target}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.target.measure**<br/>Measure | {{pagelink:structuredefinition-ht-goal, text:Goal.target.measure}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.target.detailQuantity**<br/>Target value | {{pagelink:structuredefinition-ht-goal, text:Goal.target.detail[x]}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.target.dueDate**<br/>Due date | {{pagelink:structuredefinition-ht-goal, text:Goal.target.due[x]}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication**<br/>Antihypertensive medications | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.reference}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.code**<br/>Medication | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.medication[x]}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.intent**<br/>Intent | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.intent}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.authoredOn**<br/>Authored on | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.authoredOn}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.requester**<br/>Prescriber | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.requester}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.reason**<br/>Reason | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.reasonReference}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.dosageInstruction**<br/>Dosage instructions | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.dosageInstruction.text**<br/>Dosage text | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.text}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.dosageInstruction.timing**<br/>Timing | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.timing}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.dosageInstruction.dose**<br/>Dose per administration | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.doseAndRate.dose[x]}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.dosageInstruction.route**<br/>Route | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.route}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.activity**<br/>Planned activities | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.activity.code**<br/>Activity code | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail.code}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.activity.description**<br/>Activity description | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail.description}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.activity.status**<br/>Activity status | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail.status}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.identifier**<br/>Unique patient identifier(s) | {{pagelink:structuredefinition-ht-patient, text:Patient.identifier}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.name**<br/>Patient name(s) | {{pagelink:structuredefinition-ht-patient, text:Patient.name}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.name.family**<br/>Family name | {{pagelink:structuredefinition-ht-patient, text:Patient.name.family}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.name.given**<br/>Given name(s) | {{pagelink:structuredefinition-ht-patient, text:Patient.name.given}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.gender**<br/>Administrative gender | {{pagelink:structuredefinition-ht-patient, text:Patient.gender}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.birthDate**<br/>Date of birth | {{pagelink:structuredefinition-ht-patient, text:Patient.birthDate}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.contact**<br/>Contact details | {{pagelink:structuredefinition-ht-patient, text:Patient.contact}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.contact.telecom**<br/>Telecom details | {{pagelink:structuredefinition-ht-patient, text:Patient.contact.telecom}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.contact.address**<br/>Address | {{pagelink:structuredefinition-ht-patient, text:Patient.contact.address}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPractitioner.identifier**<br/>Practitioner identifier(s) | {{pagelink:structuredefinition-ht-practitioner, text:Practitioner.identifier}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPractitioner.name**<br/>Practitioner name(s) | {{pagelink:structuredefinition-ht-practitioner, text:Practitioner.name}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPractitioner.specialty**<br/>Clinical specialty | {{pagelink:structuredefinition-ht-practitioner, text:Practitioner.qualification.code}} | SHALL correctly handle<br/>SHOULD display |
| - | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:SystolicBP}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| - | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:DiastolicBP}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| - | {{pagelink:structuredefinition-ht-patient, text:Patient.address}} | SHALL correctly handle<br/>SHOULD display |

### Practitioner Application

The clinician's remote patient monitoring app that reviews blood pressure readings and manages the diagnosis, care plan, goals and medication. See the {{pagelink:actordefinition-ht-practitioner-app, text:ActorDefinition}} and the {{pagelink:capabilitystatement-ht-practitioner-app, text:CapabilityStatement}}.

| Logical model element | FHIR element | Requirements |
|---|---|---|
| **BloodPressureReading.patient**<br/>Patient | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.subject}} | SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.performer**<br/>Who performed the measurement | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.performer}} | SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.effectiveDateTime**<br/>Measurement date/time | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.effective[x]}} | SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.method**<br/>Measurement method | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.method}} | SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.systolic.value**<br/>Systolic value | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:SystolicBP.valueQuantity.value}} | SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.systolic.unit**<br/>Unit | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:SystolicBP.valueQuantity.unit}} | SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.diastolic.value**<br/>Diastolic value | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:DiastolicBP.valueQuantity.value}} | SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.diastolic.unit**<br/>Unit | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:DiastolicBP.valueQuantity.unit}} | SHALL correctly handle<br/>SHOULD display |
| **BloodPressureReading.status**<br/>Reading status | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.status}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionDiagnosis.patient**<br/>Patient | {{pagelink:structuredefinition-ht-condition, text:Condition.subject}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionDiagnosis.clinicalStatus**<br/>Clinical status | {{pagelink:structuredefinition-ht-condition, text:Condition.clinicalStatus}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionDiagnosis.verificationStatus**<br/>Verification status | {{pagelink:structuredefinition-ht-condition, text:Condition.verificationStatus}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionDiagnosis.code**<br/>Diagnosis code | {{pagelink:structuredefinition-ht-condition, text:Condition.code}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionDiagnosis.severity**<br/>Severity | {{pagelink:structuredefinition-ht-condition, text:Condition.severity}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionDiagnosis.onset**<br/>Onset | {{pagelink:structuredefinition-ht-condition, text:Condition.onset[x]}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionDiagnosis.supportingEvidence**<br/>Supporting blood pressure readings | {{pagelink:structuredefinition-ht-condition, text:Condition.evidence.detail}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.identifier**<br/>Plan identifier(s) | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.identifier}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.patient**<br/>Patient | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.subject}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.patient**<br/>Patient | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.subject}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.patient**<br/>Patient | {{pagelink:structuredefinition-ht-goal, text:Goal.subject}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.status**<br/>Plan status | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.status}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.category**<br/>Plan category | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.category}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.period**<br/>Coverage period | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.period}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.created**<br/>Date created | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.created}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.author**<br/>Plan author | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.author}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.condition**<br/>Related diagnosis | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.addresses}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal**<br/>Blood pressure goals | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.goal}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.description**<br/>Goal description | {{pagelink:structuredefinition-ht-goal, text:Goal.description}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.lifecycleStatus**<br/>Lifecycle status | {{pagelink:structuredefinition-ht-goal, text:Goal.lifecycleStatus}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.statusDate**<br/>Status date | {{pagelink:structuredefinition-ht-goal, text:Goal.statusDate}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.expressedBy**<br/>Who set the goal | {{pagelink:structuredefinition-ht-goal, text:Goal.expressedBy}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.target**<br/>Target values | {{pagelink:structuredefinition-ht-goal, text:Goal.target}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.target.measure**<br/>Measure | {{pagelink:structuredefinition-ht-goal, text:Goal.target.measure}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.target.detailQuantity**<br/>Target value | {{pagelink:structuredefinition-ht-goal, text:Goal.target.detail[x]}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.goal.target.dueDate**<br/>Due date | {{pagelink:structuredefinition-ht-goal, text:Goal.target.due[x]}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication**<br/>Antihypertensive medications | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.reference}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.code**<br/>Medication | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.medication[x]}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.intent**<br/>Intent | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.intent}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.authoredOn**<br/>Authored on | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.authoredOn}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.requester**<br/>Prescriber | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.requester}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.reason**<br/>Reason | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.reasonReference}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.dosageInstruction**<br/>Dosage instructions | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.dosageInstruction.text**<br/>Dosage text | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.text}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.dosageInstruction.timing**<br/>Timing | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.timing}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.dosageInstruction.dose**<br/>Dose per administration | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.doseAndRate.dose[x]}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.medication.dosageInstruction.route**<br/>Route | {{pagelink:structuredefinition-ht-medication-request, text:MedicationRequest.dosageInstruction.route}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.activity**<br/>Planned activities | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.activity.code**<br/>Activity code | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail.code}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.activity.description**<br/>Activity description | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail.description}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionManagementPlan.activity.status**<br/>Activity status | {{pagelink:structuredefinition-ht-care-plan, text:CarePlan.activity.detail.status}} | SHALL populate if known<br/>SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.identifier**<br/>Unique patient identifier(s) | {{pagelink:structuredefinition-ht-patient, text:Patient.identifier}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.name**<br/>Patient name(s) | {{pagelink:structuredefinition-ht-patient, text:Patient.name}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.name.family**<br/>Family name | {{pagelink:structuredefinition-ht-patient, text:Patient.name.family}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.name.given**<br/>Given name(s) | {{pagelink:structuredefinition-ht-patient, text:Patient.name.given}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.gender**<br/>Administrative gender | {{pagelink:structuredefinition-ht-patient, text:Patient.gender}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.birthDate**<br/>Date of birth | {{pagelink:structuredefinition-ht-patient, text:Patient.birthDate}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.contact**<br/>Contact details | {{pagelink:structuredefinition-ht-patient, text:Patient.contact}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.contact.telecom**<br/>Telecom details | {{pagelink:structuredefinition-ht-patient, text:Patient.contact.telecom}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPatient.contact.address**<br/>Address | {{pagelink:structuredefinition-ht-patient, text:Patient.contact.address}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPractitioner.identifier**<br/>Practitioner identifier(s) | {{pagelink:structuredefinition-ht-practitioner, text:Practitioner.identifier}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPractitioner.name**<br/>Practitioner name(s) | {{pagelink:structuredefinition-ht-practitioner, text:Practitioner.name}} | SHALL correctly handle<br/>SHOULD display |
| **HypertensionPractitioner.specialty**<br/>Clinical specialty | {{pagelink:structuredefinition-ht-practitioner, text:Practitioner.qualification.code}} | SHALL correctly handle<br/>SHOULD display |
| - | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:SystolicBP}} | SHALL correctly handle<br/>SHOULD display |
| - | {{pagelink:structuredefinition-ht-blood-pressure, text:Observation.component:DiastolicBP}} | SHALL correctly handle<br/>SHOULD display |
| - | {{pagelink:structuredefinition-ht-patient, text:Patient.address}} | SHALL correctly handle<br/>SHOULD display |
<!-- ACTOR-REQUIREMENTS:END -->
