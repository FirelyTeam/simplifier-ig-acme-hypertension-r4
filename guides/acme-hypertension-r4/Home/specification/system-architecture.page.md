---
topic: specification-system-architecture
---

# System Architecture

The following diagram illustrates the high-level actors and components in the Remote Patient Monitoring for Hypertension solution:

<plantuml>
@startuml
!theme plain
skinparam backgroundColor transparent

actor "Patient" as patient #LightBlue
component "Home Monitoring\nDevices & Apps" as patientapp #LightGreen {
  component "Smart BP Device" as device
  component "Patient Mobile App" as mobileapp
}

component "FHIR Server" as fhir #Orange {
  database "Patient Data\n(Profiles)" as data
}

component "Clinical Systems" as clinical #LightCoral {
  component "Practitioner Portal" as portal
  component "EHR/EMR" as emr
}
actor "Healthcare\nProvider" as practitioner #LightCoral

patient --> device : Uses
device --> mobileapp : Syncs readings
mobileapp --> fhir : Posts/Gets\nFHIR Resources
fhir --> data : Validates &\nStores

practitioner --> portal : Reviews &\nManages
portal --> fhir : Posts/Gets\nFHIR Resources
portal <--> emr : Integrates

note right of fhir
  Central repository for:
  • Patient profiles
  • Blood pressure observations
  • Conditions & diagnoses
  • Care plans & goals
  • Medication requests
end note

note left of patientapp
  Patient-generated health data:
  • Daily BP measurements
  • Symptoms & notes
  • Medication adherence
end note

note right of clinical
  Clinical decision support:
  • Trend analysis
  • Alert generation
  • Treatment planning
end note

@enduml
</plantuml>
