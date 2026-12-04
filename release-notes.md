# Release notes

## 0.1.0

First release of the ACME Hypertension Remote Patient Monitoring IG.

- Hypertension Patient and Hypertension Practitioner derive from ACME Base Patient and ACME Base Practitioner (`acme.base.r4` 5.0.0), so every patient and practitioner carries an ACME identifier.
- Profiles for Condition, CarePlan, Goal, MedicationRequest and the blood pressure Observation, on FHIR R4 core.
- Logical models with ConceptMaps to the profiles, terminology, CapabilityStatements for the patient app and the practitioner app, a weekly check-in Questionnaire and two complete example scenarios.
