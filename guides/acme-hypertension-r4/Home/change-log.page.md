---
topic: change-log
---

## Change log

### Unreleased

<!-- Add the changes for the next version here. -->

### 1.2.0 (2026-12-10)

Four profiles have new invariants. They are warnings, so every instance that was valid stays valid.

- Hypertension Monitoring Blood Pressure: the systolic value should be higher than the diastolic value (`ht-bp-1`).
- Antihypertensive Medication Request: an active request should have a dosage instruction (`ht-medreq-1`).
- Hypertension Treatment Goal: an active goal should have a target with a due date or duration (`ht-goal-1`).
- Hypertension Management Plan: an active plan should have a start date (`ht-cp-1`).

### 1.1.0 (2026-12-10)

Changes to the guide; the profiles and terminology are unchanged.

- New enrollment Questionnaire, which patients complete in the patient app when they join the program: their home blood pressure monitor, health history and reminder preferences. Sarah Johnson's enrollment is the new example response.
- Profile pages have a filter menu on the tree, the detailed descriptions and a new Table tab: show only the must support, mandatory or bound elements, or use this guide's own filters for required bindings, fixed values and elements in a logical model.
- The obligations filter shows what each actor has to do with each element. General Requirements has an example for the Patient Application.
- Logical models have the view buttons and the filter menu as well.
- The weekly check-in Questionnaire has its own page under Artifacts, where you can try it out as a form and see the tree of its items. Its example response shows as the filled-in form.
- Published versions of the guide show a banner: an older version links to the latest one, and the live guide says it is a preview.

### 1.0.1 (2026-12-09)

Fixes to the guide; the profiles, terminology and examples are unchanged.

- Artifact pages now show the parent, status, computable name and description. They were empty in 1.0.0.
- Profile pages now list their examples, in an Examples section below the formal views.
- The tabs are underlined in ACME navy without a box around their content, and the tree view buttons match the ACME house style.

### 1.0.0 (2026-12-08)

First release of the ACME Hypertension Remote Patient Monitoring IG.

- Hypertension Patient and Hypertension Practitioner derive from ACME Base Patient and ACME Base Practitioner (`acme.base.r4` 5.0.0), so every patient and practitioner carries an ACME identifier.
- Profiles for Condition, CarePlan, Goal, MedicationRequest and the blood pressure Observation, on FHIR R4 core.
- Logical models in FHIR Shorthand with ConceptMaps to the profiles, and mappings in the profiles back to the logical models, terminology, CapabilityStatements for the patient app and the practitioner app, a weekly check-in Questionnaire and two complete example scenarios.
- ActorDefinitions for the patient app and the practitioner app (in FSH, as R4 Basic resources), and obligations for both on every profiled element, with an overview of the requirements per actor under Specification.
- Guide in the ACME house style, with a Mermaid diagram of the profile relationships and Downloads and Change log pages.
