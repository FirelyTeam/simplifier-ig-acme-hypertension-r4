// ============================================================================
// Actors of this guide, the systems the obligations in the profiles apply to.
// ActorDefinition is an R5 resource: in R4 it is a Basic that conforms to the
// cross-version ActorDefinition profile (package hl7.fhir.uv.xver-r5.r4).
// The obligation extensions in the profiles point to the ActorDefinition urls.
// ============================================================================

Alias: $ActorDefinition = http://hl7.org/fhir/5.0/StructureDefinition/profile-ActorDefinition
Alias: $FhirTypes = http://hl7.org/fhir/fhir-types

RuleSet: Actor(id, name, title, description)
* code = $FhirTypes#ActorDefinition "ActorDefinition"
* extension[url].valueUri = "https://fake-acme.org/fhir/ActorDefinition/{id}"
* extension[name].valueString = "{name}"
* extension[title].valueString = "{title}"
* extension[publisher].valueString = "ACME"
* extension[description].valueMarkdown = "{description}"
* extension[type].valueCode = #entity
* extension[capabilities].valueCanonical = "https://fake-acme.org/fhir/CapabilityStatement/{id}"
* modifierExtension[status].valueCode = #active
* text.status = #generated
* text.div = "<div xmlns=\"http://www.w3.org/1999/xhtml\"><p><b>{title}</b> (system)</p><p>{description}</p><p>Capabilities: CapabilityStatement {id}</p></div>"

Instance: ht-patient-app
InstanceOf: $ActorDefinition
Usage: #definition
Title: "Patient Application"
Description: "The patient-facing app that sends home blood pressure readings and shows the patient's care plan, goals and medication."
* insert Actor(ht-patient-app, HtPatientApp, Patient Application, The patient-facing app that sends home blood pressure readings and shows the patient's care plan\, goals and medication.)

Instance: ht-practitioner-app
InstanceOf: $ActorDefinition
Usage: #definition
Title: "Practitioner Application"
Description: "The clinician's remote patient monitoring app that reviews blood pressure readings and manages the diagnosis, care plan, goals and medication."
* insert Actor(ht-practitioner-app, HtPractitionerApp, Practitioner Application, The clinician's remote patient monitoring app that reviews blood pressure readings and manages the diagnosis\, care plan\, goals and medication.)
