---
topic: specification-system-architecture
---

# System Architecture

The following diagram illustrates the high-level actors and components in the Remote Patient Monitoring for Hypertension solution:

<mermaid>
%%{init: { "theme": "base", "themeVariables": { "fontFamily": "Roboto, Arial, sans-serif", "fontSize": "14px", "primaryColor": "#EAF5FA", "primaryBorderColor": "#205069", "primaryTextColor": "#205069", "lineColor": "#205069", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F9FAFA", "clusterBorder": "#98B4C0" }, "flowchart": { "curve": "basis", "nodeSpacing": 40, "rankSpacing": 55 } } }%%
flowchart TB
    patient(["Patient"])
    provider(["Healthcare provider"])

    subgraph home["Home monitoring"]
        device["Smart blood pressure cuff"]
        app["<b>Patient app</b><br/>Patient Application"]
    end

    subgraph clinic["Clinical systems"]
        ehr["EHR / EMR"]
        portal["<b>Practitioner RPM app</b><br/>Practitioner Application"]
    end

    subgraph server["FHIR server"]
        api["<b>FHIR API</b><br/>validates against the profiles"]
        store[("Patient, Practitioner, Observation,<br/>Condition, CarePlan, Goal,<br/>MedicationRequest, QuestionnaireResponse")]
    end

    patient -->|measures| device
    device -->|syncs readings| app
    provider --->|reviews and manages| portal
    ehr <-->|integrates| portal
    app <-->|"<b>create</b> Observation, QuestionnaireResponse<br/><b>read</b> CarePlan, Goal, MedicationRequest"| api
    portal <-->|"<b>read</b> Observation, Condition<br/><b>create, update</b> CarePlan, Goal, MedicationRequest"| api
    api --- store

    classDef person fill:#FBDB2A,stroke:#205069,color:#205069
    classDef actor fill:#205069,stroke:#154257,color:#FFFFFF
    classDef fhir fill:#2CB2D9,stroke:#205069,color:#FFFFFF
    class patient,provider person
    class app,portal actor
    class api fhir
</mermaid>

| Component | Role | Data |
|---|---|---|
| **Home monitoring** | The patient measures their blood pressure with a smart cuff; the patient app sends the readings and shows the care plan. | Daily blood pressure readings, weekly check-ins, medication adherence |
| **FHIR server** | The central repository: it validates every resource against the profiles of this guide and stores it. | Patients, observations, conditions, care plans, goals and medication requests |
| **Clinical systems** | The practitioner app shows trends and supports treatment decisions, and is integrated with the EHR. | Trend analysis, alerts, treatment planning |

The patient app and the practitioner app are the actors of this guide: see {{pagelink:actordefinition-ht-patient-app, text:Patient Application}} and {{pagelink:actordefinition-ht-practitioner-app, text:Practitioner Application}}, and the obligations on the {{pagelink:guidance-general-requirements, text:General Requirements}} page.
