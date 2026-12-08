---
topic: change-log
---

## Change log

### Unreleased

<!-- Add the changes for the next version here. -->

### 1.0.0 (2026-12-08)

First release of the ACME Hypertension Remote Patient Monitoring IG.

- Hypertension Patient and Hypertension Practitioner derive from ACME Base Patient and ACME Base Practitioner (`acme.base.r4` 5.0.0), so every patient and practitioner carries an ACME identifier.
- Profiles for Condition, CarePlan, Goal, MedicationRequest and the blood pressure Observation, on FHIR R4 core.
- Logical models in FHIR Shorthand with ConceptMaps to the profiles, and mappings in the profiles back to the logical models, terminology, CapabilityStatements for the patient app and the practitioner app, a weekly check-in Questionnaire and two complete example scenarios.
- ActorDefinitions for the patient app and the practitioner app (in FSH, as R4 Basic resources), and obligations for both on every profiled element, with an overview of the requirements per actor under Specification.
- Guide in the ACME house style, with a Mermaid diagram of the profile relationships and Downloads and Change log pages.
