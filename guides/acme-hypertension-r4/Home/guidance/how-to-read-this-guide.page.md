---
topic: guidance-how-to-read-this-guide
---

# {{page-title}}

This page explains how the guide is organised, so you can find what you need, whether you are a developer, business analyst or profile author.

- **Home**: introduces remote patient monitoring for hypertension, the clinical workflow and the actors.
- **Guidance**: the background and conventions you need to understand the design of this guide.
    - {{pagelink:guidance-general-requirements, text:General Requirements}} covers the FHIR requirements, the packages this guide builds on, and what Must Support and missing data mean here.
    - {{pagelink:profile-relationships, text:Profile Relationships}} shows the profiles and how the examples connect them.
    - **How to Read This Guide** is this page.
- **Specification**: the {{pagelink:specification-system-architecture, text:system architecture}}, the {{pagelink:specification-actor-requirements, text:requirements per actor}}, and the FHIR API interactions for each actor, the patient device and the practitioner app.
- **Artifacts**: the technical reference for all FHIR resources in this guide: profiles, logical models, terminology, CapabilityStatements, ConceptMaps and examples. Profiles are shown in several views:
    - _Snapshot_: the complete structure, combining the base resource definition with all constraints from this profile and its parent profiles. Elements that must not be present (0..0) are usually hidden in this view.
    - _Differential_: only the changes this profile makes to its parent. Use it to see quickly what this guide requires.
    - _Hybrid_: the full structure like the snapshot, with the elements this profile does not change greyed out, so its own changes stand out.

    The **filters** button narrows the tree, the detailed descriptions and the table to the elements you are interested in: must support, mandatory, with a binding, and the filters of this guide, such as _required binding_ and _in logical model_. The **obligations** button shows what one {{pagelink:actordefinition-index, text:actor}} has to do with each element. Your choice of view and filters carries over to the next profile.

    The weekly check-in {{pagelink:questionnaire-ht-weekly-check-in, text:Questionnaire}} shows as a form you can try out, and its example response as the filled-in form.
- **{{pagelink:downloads, text:Downloads}}**: the package and how to depend on it.
- **{{pagelink:change-log, text:Change log}}**: what changed in each version.
