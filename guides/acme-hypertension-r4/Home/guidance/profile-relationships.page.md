---
topic: profile-relationships
---

## {{page-title}}

This diagram shows the hypertension profiles and how the examples in this guide connect them.

- Each box is a profile. It lists the elements in the profile's differential, with the cardinality that results.
- Each arrow is a reference made in an example, labelled with the element and its cardinality.
- A grey box is a base FHIR R4 resource, for a reference to something that is not an example of this guide.

See {{pagelink:structuredefinition-index, text:Profiles}} for the full definitions. The clinical data model behind the profiles is in the {{pagelink:logical-index, text:logical models}}, and the {{pagelink:conceptmap-index, text:ConceptMaps}} map them to the profiles.

<!-- PROFILE-DIAGRAM:START -->
<mermaid>
%%{init: { "theme": "base", "themeVariables": { "fontFamily": "Roboto, Arial, sans-serif", "fontSize": "14px", "primaryColor": "#EAF5FA", "primaryBorderColor": "#205069", "primaryTextColor": "#205069", "lineColor": "#205069", "edgeLabelBackground": "#FFFFFF" } } }%%
classDiagram
direction LR
class ht_blood_pressure["Hypertension Monitoring Blood Pressure"] {
  subject 0..1 Reference
  performer 0..#42;
  method 1..1
}
class ht_care_plan["Hypertension Management Plan"] {
  identifier 1..#42;
  category 1..1
  subject 1..1 Reference
  period 0..1
  created 1..1
  author 0..1 Reference
  goal 1..#42; Reference
  activity.detail 0..1
  activity.detail.code 1..1
}
class ht_condition["Hypertension Diagnosis"] {
  clinicalStatus 1..1
  verificationStatus 1..1
  severity 0..1
  code 1..1
  subject 1..1 Reference
  onset[x] 1..1
  evidence.detail 0..#42; Reference
}
class ht_goal["Hypertension Treatment Goal"] {
  lifecycleStatus 1..1
  description 1..1
  subject 1..1 Reference
  statusDate 1..1
  expressedBy 0..1 Reference
}
class ht_medication_request["Antihypertensive Medication Request"] {
  intent 1..1
  medication[x] 1..1 CodeableConcept
  subject 1..1 Reference
  authoredOn 1..1
  requester 0..1 Reference
  reasonReference 1..1 Reference
  dosageInstruction.text 1..1
}
class ht_patient["Hypertension Patient"] {
  identifier 1..#42;
  name 1..#42;
  name.family 0..1
  name.given 0..#42;
  gender 1..1
  birthDate 1..1
  address 1..#42;
  contact 0..#42;
}
class ht_practitioner["Hypertension Practitioner"] {
  identifier 1..#42;
  name 1..#42;
}
ht_care_plan --> "1..1" ht_patient : subject
ht_care_plan --> "0..1" ht_practitioner : author
ht_care_plan --> "0..*" ht_condition : addresses
ht_care_plan --> "1..*" ht_goal : goal
ht_care_plan --> "0..1" ht_medication_request : activity.reference
ht_condition --> "1..1" ht_patient : subject
ht_condition --> "0..1" ht_practitioner : recorder
ht_condition --> "0..*" ht_blood_pressure : evidence.detail
ht_goal --> "1..1" ht_patient : subject
ht_goal --> "0..1" ht_practitioner : expressedBy
ht_goal --> "0..*" ht_condition : addresses
ht_medication_request --> "1..1" ht_patient : subject
ht_medication_request --> "0..1" ht_practitioner : requester
ht_medication_request --> "1..1" ht_condition : reasonReference
ht_blood_pressure --> "0..1" ht_patient : subject
ht_blood_pressure --> "0..*" ht_patient : performer
ht_blood_pressure --> "0..*" ht_practitioner : performer
ht_patient --> "0..*" ht_practitioner : generalPractitioner
</mermaid>
<!-- PROFILE-DIAGRAM:END -->
