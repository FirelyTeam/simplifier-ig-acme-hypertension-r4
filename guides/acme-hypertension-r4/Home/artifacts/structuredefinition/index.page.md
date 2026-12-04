---
topic: structuredefinition-index
---

## {{page-title}}

<fql>
	from 
		StructureDefinition
	where 
		type != 'Extension' and kind != 'logical' and kind !='complex-type'
	select 
		Profile: '{{pagelink:StructureDefinition-'+id+'}}', 
		Resource: type.toString(),
		Description: description
	order by Profile
</fql>

### Profile relationships

<!-- PROFILE-DIAGRAM:START -->
<plantuml>
@startuml
!theme plain
skinparam backgroundColor transparent
skinparam classAttributeIconSize 0
hide empty members
hide circle

class "Hypertension Monitoring Blood Pressure" as ht_blood_pressure <<Observation>>
class "Hypertension Management Plan" as ht_care_plan <<CarePlan>>
class "Hypertension Diagnosis" as ht_condition <<Condition>>
class "Hypertension Treatment Goal" as ht_goal <<Goal>>
class "Antihypertensive Medication Request" as ht_medication_request <<MedicationRequest>>
class "Hypertension Patient" as ht_patient <<Patient>>
class "Hypertension Practitioner" as ht_practitioner <<Practitioner>>

ht_blood_pressure --> ht_patient : subject
ht_care_plan --> ht_patient : subject
ht_care_plan --> ht_practitioner : author
ht_care_plan --> ht_goal : goal
ht_condition --> ht_patient : subject
ht_condition --> ht_blood_pressure : evidence.detail
ht_goal --> ht_patient : subject\nexpressedBy
ht_goal --> ht_practitioner : expressedBy
ht_medication_request --> ht_patient : subject
ht_medication_request --> ht_practitioner : requester
ht_medication_request --> ht_blood_pressure : reasonReference
ht_medication_request --> ht_condition : reasonReference
@enduml
</plantuml>
<!-- PROFILE-DIAGRAM:END -->
