// ============================================================================
// Logical Models for the Hypertension Management Domain
// ============================================================================
// These logical models capture the conceptual/information model for managing
// hypertension, independent of FHIR resource structure. Each model includes
// mappings to the corresponding FHIR profile defined in this IG.
// ============================================================================

// ----------------------------------------------------------------------------
// HypertensionPatient – the patient under hypertension management
// ----------------------------------------------------------------------------
Logical:        HypertensionPatient
Id:             ht-lm-patient
Title:          "Hypertension Patient"
Description:    "A person enrolled in and monitored by a hypertension management program."
Characteristics: #can-be-target

* ^publisher = "ACME"
* ^type = "https://fake-acme.org/fhir/StructureDefinition/HypertensionPatient"
* identifier 1..* Identifier "Unique patient identifier(s)" "One or more identifiers such as MRN or national ID."
* name 1..* BackboneElement "Patient name(s)" "The patient's legal or usual name(s)."
  * family 0..1 string "Family name" "The patient's surname / last name."
  * given 0..* string "Given name(s)" "The patient's first and middle name(s)."
* gender 1..1 code "Administrative gender" "male | female | other | unknown"
* birthDate 1..1 date "Date of birth" "The patient's date of birth, used for cardiovascular risk calculations."
* contact 0..* BackboneElement "Contact details" "Phone numbers, email addresses, or other ways to reach the patient."
  * telecom 0..* ContactPoint "Telecom details" "Phone or email."
  * address 0..* Address "Address" "The patient's home or mailing address."

// ----------------------------------------------------------------------------
// HypertensionPractitioner – the treating clinician
// ----------------------------------------------------------------------------
Logical:        HypertensionPractitioner
Id:             ht-lm-practitioner
Title:          "Hypertension Practitioner"
Description:    "A healthcare professional involved in the management of hypertensive patients (e.g., physician, nurse practitioner)."
Characteristics: #can-be-target

* ^publisher = "ACME"
* ^type = "https://fake-acme.org/fhir/StructureDefinition/HypertensionPractitioner"
* identifier 1..* Identifier "Practitioner identifier(s)" "Professional licence number or organisational ID."
* name 1..* HumanName "Practitioner name(s)" "The practitioner's official name."
* specialty 0..* CodeableConcept "Clinical specialty" "The practitioner's specialty (e.g., cardiology, family medicine)."

// ----------------------------------------------------------------------------
// BloodPressureReading – a single blood pressure measurement
// ----------------------------------------------------------------------------
Logical:        BloodPressureReading
Id:             ht-lm-blood-pressure
Title:          "Blood Pressure Reading"
Description:    "A single blood pressure measurement recording systolic and diastolic values, the method used, and contextual information."
Characteristics: #can-be-target

* ^publisher = "ACME"
* ^type = "https://fake-acme.org/fhir/StructureDefinition/BloodPressureReading"
* patient 1..1 Reference(HypertensionPatient) "Patient" "The patient whose blood pressure was measured."
* performer 0..* Reference(HypertensionPractitioner) "Who performed the measurement" "Clinician or device that performed the measurement."
* effectiveDateTime 1..1 dateTime "Measurement date/time" "When the blood pressure was measured."
* method 1..1 CodeableConcept "Measurement method" "How the blood pressure was measured (e.g., non-invasive, cuff method, automatic monitor, invasive)."
* method from https://fake-acme.org/fhir/ValueSet/ht-blood-pressure-method (required)
* systolic 1..1 BackboneElement "Systolic pressure" "The systolic component of the blood pressure."
  * value 1..1 decimal "Systolic value" "Numeric systolic pressure in mmHg."
  * unit 1..1 string "Unit" "Unit of measure – always mmHg."
* diastolic 1..1 BackboneElement "Diastolic pressure" "The diastolic component of the blood pressure."
  * value 1..1 decimal "Diastolic value" "Numeric diastolic pressure in mmHg."
  * unit 1..1 string "Unit" "Unit of measure – always mmHg."
* status 1..1 code "Reading status" "The status of the observation (e.g., final, amended)."

// ----------------------------------------------------------------------------
// HypertensionDiagnosis – the clinical diagnosis of hypertension
// ----------------------------------------------------------------------------
Logical:        HypertensionDiagnosis
Id:             ht-lm-condition
Title:          "Hypertension Diagnosis"
Description:    "A clinical assertion that a patient has a hypertensive disorder, including severity, onset, and supporting evidence."
Characteristics: #can-be-target

* ^publisher = "ACME"
* ^type = "https://fake-acme.org/fhir/StructureDefinition/HypertensionDiagnosis"
* patient 1..1 Reference(HypertensionPatient) "Patient" "The patient diagnosed with hypertension."
* clinicalStatus 1..1 CodeableConcept "Clinical status" "active | recurrence | relapse | inactive | remission | resolved."
* verificationStatus 1..1 CodeableConcept "Verification status" "unconfirmed | provisional | differential | confirmed | refuted | entered-in-error."
* code 1..1 CodeableConcept "Diagnosis code" "The specific hypertensive disorder (from SNOMED CT hierarchy under 38341003)."
* code from https://fake-acme.org/fhir/ValueSet/ht-hypertensive-disorders (required)
* severity 0..1 CodeableConcept "Severity" "The subjective severity of the condition (e.g., mild, moderate, severe)."
* onset 1..1 dateTime "Onset" "When the hypertension was first noted or diagnosed."
* supportingEvidence 0..* Reference(BloodPressureReading) "Supporting blood pressure readings" "Blood pressure observations that support the diagnosis."

// ----------------------------------------------------------------------------
// HypertensionManagementPlan – the overarching care plan including goals
// and medications as first-class parts of the plan
// ----------------------------------------------------------------------------
Logical:        HypertensionManagementPlan
Id:             ht-lm-management-plan
Title:          "Hypertension Management Plan"
Description:    "A comprehensive plan that coordinates the management of a patient's hypertension. Combines the care plan, blood pressure goals, and antihypertensive medication prescriptions into a single domain concept."

* ^publisher = "ACME"
* ^type = "https://fake-acme.org/fhir/StructureDefinition/HypertensionManagementPlan"
* identifier 1..* Identifier "Plan identifier(s)" "Unique business identifier(s) for this management plan."
* patient 1..1 Reference(HypertensionPatient) "Patient" "The patient this plan is for."
* status 1..1 code "Plan status" "draft | active | on-hold | revoked | completed | entered-in-error | unknown."
* category 1..1 CodeableConcept "Plan category" "Always 'Hypertension clinical management plan' (SNOMED 736286003)."
* period 0..1 Period "Coverage period" "The time period this plan covers."
* created 1..1 dateTime "Date created" "When this management plan was first created."
* author 0..1 Reference(HypertensionPractitioner) "Plan author" "The practitioner responsible for authoring the plan."
* condition 0..1 Reference(HypertensionDiagnosis) "Related diagnosis" "The hypertension diagnosis this plan addresses."

// --- Goals (inline) ----------------------------------------------------------
* goal 1..* BackboneElement "Blood pressure goals" "One or more target outcomes for blood pressure management."
  * description 1..1 CodeableConcept "Goal description" "What is being targeted (e.g., blood pressure below 140/90)."
  * description from https://fake-acme.org/fhir/ValueSet/ht-hypertension-management-goals (required)
  * lifecycleStatus 1..1 code "Lifecycle status" "proposed | planned | accepted | active | on-hold | completed | cancelled | entered-in-error | rejected."
  * statusDate 1..1 date "Status date" "When the goal status was last changed."
  * expressedBy 0..1 Reference(HypertensionPractitioner or HypertensionPatient) "Who set the goal" "The practitioner or patient who expressed this goal."
  * target 0..* BackboneElement "Target values" "The specific numeric targets for blood pressure."
    * measure 0..1 CodeableConcept "Measure" "What metric is being targeted (e.g., systolic BP, diastolic BP)."
    * detailQuantity 0..1 Quantity "Target value" "The target numeric value with units."
    * dueDate 0..1 date "Due date" "When the target should be achieved."

// --- Medications (inline) ----------------------------------------------------
* medication 0..* BackboneElement "Antihypertensive medications" "Medications prescribed as part of this management plan."
  * code 1..1 CodeableConcept "Medication" "The prescribed antihypertensive medication."
  * intent 1..1 code "Intent" "proposal | plan | order | original-order | reflex-order | filler-order | instance-order | option."
  * authoredOn 1..1 dateTime "Authored on" "When the prescription was written."
  * requester 0..1 Reference(HypertensionPractitioner) "Prescriber" "The practitioner who prescribed the medication."
  * reason 0..1 Reference(HypertensionDiagnosis or BloodPressureReading) "Reason" "The condition or blood pressure reading that prompted this prescription."
  * dosageInstruction 0..* BackboneElement "Dosage instructions" "How the medication should be taken."
    * text 1..1 string "Dosage text" "Free-text dosage instruction (e.g., 'Take 10mg once daily')."
    * timing 0..1 Timing "Timing" "When the medication should be taken."
    * dose 0..1 Quantity "Dose per administration" "Amount of medication per dose."
    * route 0..1 CodeableConcept "Route" "How the medication enters the body (e.g., oral)."

// --- Activities --------------------------------------------------------------
* activity 0..* BackboneElement "Planned activities" "Non-medication interventions and steps in the management plan."
  * code 1..1 CodeableConcept "Activity code" "What activity is planned (e.g., lifestyle counselling, monitoring)."
  * description 0..1 string "Activity description" "Free-text description of the planned activity."
  * status 0..1 code "Activity status" "not-started | scheduled | in-progress | on-hold | completed | cancelled | stopped | unknown | entered-in-error."

// ============================================================================
// ConceptMaps – Logical Model to FHIR Profile element mappings
// ============================================================================
// Each ConceptMap maps the element paths of a logical model (source) to the
// corresponding FHIR profile element paths (target). Element paths are used
// as "codes" within the StructureDefinition URL as the system.
// ============================================================================

// --- HypertensionPatient → ht-patient ----------------------------------------
Instance: ht-cm-patient
InstanceOf: ConceptMap
Title:  "Logical Model Map: HypertensionPatient → HtPatient"
Description: "Maps elements from the HypertensionPatient logical model to the HtPatient FHIR profile."
Usage:  #definition
* publisher = "ACME"
* name = "HtCmPatient"
* status = #draft
* sourceUri = "https://fake-acme.org/fhir/StructureDefinition/ht-lm-patient"
* targetUri = "https://fake-acme.org/fhir/StructureDefinition/ht-patient"
* group[+]
  * source = "https://fake-acme.org/fhir/StructureDefinition/ht-lm-patient"
  * target = "https://fake-acme.org/fhir/StructureDefinition/ht-patient"
  * element[+]
    * code = #identifier
    * display = "Unique patient identifier(s)"
    * target[+]
      * code = #Patient.identifier
      * display = "Patient.identifier"
      * equivalence = #equivalent
  * element[+]
    * code = #name
    * display = "Patient name(s)"
    * target[+]
      * code = #Patient.name
      * display = "Patient.name"
      * equivalence = #equivalent
  * element[+]
    * code = #name.family
    * display = "Family name"
    * target[+]
      * code = #Patient.name.family
      * display = "Patient.name.family"
      * equivalence = #equivalent
  * element[+]
    * code = #name.given
    * display = "Given name(s)"
    * target[+]
      * code = #Patient.name.given
      * display = "Patient.name.given"
      * equivalence = #equivalent
  * element[+]
    * code = #gender
    * display = "Administrative gender"
    * target[+]
      * code = #Patient.gender
      * display = "Patient.gender"
      * equivalence = #equivalent
  * element[+]
    * code = #birthDate
    * display = "Date of birth"
    * target[+]
      * code = #Patient.birthDate
      * display = "Patient.birthDate"
      * equivalence = #equivalent
  * element[+]
    * code = #contact
    * display = "Contact details"
    * target[+]
      * code = #Patient.contact
      * display = "Patient.contact"
      * equivalence = #equivalent
  * element[+]
    * code = #contact.telecom
    * display = "Telecom details"
    * target[+]
      * code = #Patient.contact.telecom
      * display = "Patient.contact.telecom"
      * equivalence = #equivalent
  * element[+]
    * code = #contact.address
    * display = "Address"
    * target[+]
      * code = #Patient.contact.address
      * display = "Patient.contact.address"
      * equivalence = #equivalent

// --- HypertensionPractitioner → ht-practitioner ------------------------------
Instance: ht-cm-practitioner
InstanceOf: ConceptMap
Title:  "Logical Model Map: HypertensionPractitioner → HtPractitioner"
Description: "Maps elements from the HypertensionPractitioner logical model to the HtPractitioner FHIR profile."
Usage:  #definition
* publisher = "ACME"
* name = "HtCmPractitioner"
* status = #draft
* sourceUri = "https://fake-acme.org/fhir/StructureDefinition/ht-lm-practitioner"
* targetUri = "https://fake-acme.org/fhir/StructureDefinition/ht-practitioner"
* group[+]
  * source = "https://fake-acme.org/fhir/StructureDefinition/ht-lm-practitioner"
  * target = "https://fake-acme.org/fhir/StructureDefinition/ht-practitioner"
  * element[+]
    * code = #identifier
    * display = "Practitioner identifier(s)"
    * target[+]
      * code = #Practitioner.identifier
      * display = "Practitioner.identifier"
      * equivalence = #equivalent
  * element[+]
    * code = #name
    * display = "Practitioner name(s)"
    * target[+]
      * code = #Practitioner.name
      * display = "Practitioner.name"
      * equivalence = #equivalent
  * element[+]
    * code = #specialty
    * display = "Clinical specialty"
    * target[+]
      * code = #Practitioner.qualification.code
      * display = "Practitioner.qualification.code"
      * equivalence = #relatedto
      * comment = "Specialty is conceptually related to practitioner qualifications but not a direct structural equivalent."

// --- BloodPressureReading → ht-blood-pressure --------------------------------
Instance: ht-cm-blood-pressure
InstanceOf: ConceptMap
Title:  "Logical Model Map: BloodPressureReading → HtBloodPressure"
Description: "Maps elements from the BloodPressureReading logical model to the HtBloodPressure FHIR profile (Observation)."
Usage:  #definition
* publisher = "ACME"
* name = "HtCmBloodPressure"
* status = #draft
* sourceUri = "https://fake-acme.org/fhir/StructureDefinition/ht-lm-blood-pressure"
* targetUri = "https://fake-acme.org/fhir/StructureDefinition/ht-blood-pressure"
* group[+]
  * source = "https://fake-acme.org/fhir/StructureDefinition/ht-lm-blood-pressure"
  * target = "https://fake-acme.org/fhir/StructureDefinition/ht-blood-pressure"
  * element[+]
    * code = #patient
    * display = "Patient"
    * target[+]
      * code = #Observation.subject
      * display = "Observation.subject"
      * equivalence = #equivalent
  * element[+]
    * code = #performer
    * display = "Who performed the measurement"
    * target[+]
      * code = #Observation.performer
      * display = "Observation.performer"
      * equivalence = #equivalent
  * element[+]
    * code = #effectiveDateTime
    * display = "Measurement date/time"
    * target[+]
      * code = #Observation.effective[x]
      * display = "Observation.effective[x]"
      * equivalence = #equivalent
  * element[+]
    * code = #method
    * display = "Measurement method"
    * target[+]
      * code = #Observation.method
      * display = "Observation.method"
      * equivalence = #equivalent
  * element[+]
    * code = #systolic.value
    * display = "Systolic value"
    * target[+]
      * code = #Observation.component.value[x].value
      * display = "Observation.component:SystolicBP.value[x].value"
      * equivalence = #equivalent
      * comment = "Maps to the SystolicBP slice of Observation.component"
  * element[+]
    * code = #systolic.unit
    * display = "Systolic unit"
    * target[+]
      * code = #Observation.component.value[x].unit
      * display = "Observation.component:SystolicBP.value[x].unit"
      * equivalence = #equivalent
      * comment = "Maps to the SystolicBP slice of Observation.component"
  * element[+]
    * code = #diastolic.value
    * display = "Diastolic value"
    * target[+]
      * code = #Observation.component.value[x].value
      * display = "Observation.component:DiastolicBP.value[x].value"
      * equivalence = #equivalent
      * comment = "Maps to the DiastolicBP slice of Observation.component"
  * element[+]
    * code = #diastolic.unit
    * display = "Diastolic unit"
    * target[+]
      * code = #Observation.component.value[x].unit
      * display = "Observation.component:DiastolicBP.value[x].unit"
      * equivalence = #equivalent
      * comment = "Maps to the DiastolicBP slice of Observation.component"
  * element[+]
    * code = #status
    * display = "Reading status"
    * target[+]
      * code = #Observation.status
      * display = "Observation.status"
      * equivalence = #equivalent

// --- HypertensionDiagnosis → ht-condition ------------------------------------
Instance: ht-cm-condition
InstanceOf: ConceptMap
Title:  "Logical Model Map: HypertensionDiagnosis → HtCondition"
Description: "Maps elements from the HypertensionDiagnosis logical model to the HtCondition FHIR profile."
Usage:  #definition
* publisher = "ACME"
* name = "HtCmCondition"
* status = #draft
* sourceUri = "https://fake-acme.org/fhir/StructureDefinition/ht-lm-condition"
* targetUri = "https://fake-acme.org/fhir/StructureDefinition/ht-condition"
* group[+]
  * source = "https://fake-acme.org/fhir/StructureDefinition/ht-lm-condition"
  * target = "https://fake-acme.org/fhir/StructureDefinition/ht-condition"
  * element[+]
    * code = #patient
    * display = "Patient"
    * target[+]
      * code = #Condition.subject
      * display = "Condition.subject"
      * equivalence = #equivalent
  * element[+]
    * code = #clinicalStatus
    * display = "Clinical status"
    * target[+]
      * code = #Condition.clinicalStatus
      * display = "Condition.clinicalStatus"
      * equivalence = #equivalent
  * element[+]
    * code = #verificationStatus
    * display = "Verification status"
    * target[+]
      * code = #Condition.verificationStatus
      * display = "Condition.verificationStatus"
      * equivalence = #equivalent
  * element[+]
    * code = #code
    * display = "Diagnosis code"
    * target[+]
      * code = #Condition.code
      * display = "Condition.code"
      * equivalence = #equivalent
  * element[+]
    * code = #severity
    * display = "Severity"
    * target[+]
      * code = #Condition.severity
      * display = "Condition.severity"
      * equivalence = #equivalent
  * element[+]
    * code = #onset
    * display = "Onset"
    * target[+]
      * code = #Condition.onset[x]
      * display = "Condition.onset[x]"
      * equivalence = #equivalent
  * element[+]
    * code = #supportingEvidence
    * display = "Supporting blood pressure readings"
    * target[+]
      * code = #Condition.evidence.detail
      * display = "Condition.evidence.detail"
      * equivalence = #equivalent

// --- HypertensionManagementPlan → CarePlan + Goal + MedicationRequest --------
// This single ConceptMap uses multiple groups to map the combined logical model
// to the three FHIR profiles it spans.
Instance: ht-cm-management-plan
InstanceOf: ConceptMap
Title:  "Logical Model Map: HypertensionManagementPlan → FHIR Profiles"
Description: "Maps elements from the combined HypertensionManagementPlan logical model to the HtCarePlan, HtGoal, and HtMedicationRequest FHIR profiles."
Usage:  #definition
* publisher = "ACME"
* status = #draft
* name = "HtCmManagementPlan"
* sourceUri = "https://fake-acme.org/fhir/StructureDefinition/ht-lm-management-plan"
* targetUri = "https://fake-acme.org/fhir/StructureDefinition/ht-care-plan"

// ── Group 1: Plan-level elements → CarePlan ──────────────────────────────────
* group[+]
  * source = "https://fake-acme.org/fhir/StructureDefinition/ht-lm-management-plan"
  * target = "https://fake-acme.org/fhir/StructureDefinition/ht-care-plan"
  * element[+]
    * code = #identifier
    * display = "Plan identifier(s)"
    * target[+]
      * code = #CarePlan.identifier
      * display = "CarePlan.identifier"
      * equivalence = #equivalent
  * element[+]
    * code = #patient
    * display = "Patient"
    * target[+]
      * code = #CarePlan.subject
      * display = "CarePlan.subject"
      * equivalence = #equivalent
  * element[+]
    * code = #status
    * display = "Plan status"
    * target[+]
      * code = #CarePlan.status
      * display = "CarePlan.status"
      * equivalence = #equivalent
  * element[+]
    * code = #category
    * display = "Plan category"
    * target[+]
      * code = #CarePlan.category
      * display = "CarePlan.category"
      * equivalence = #equivalent
  * element[+]
    * code = #period
    * display = "Coverage period"
    * target[+]
      * code = #CarePlan.period
      * display = "CarePlan.period"
      * equivalence = #equivalent
  * element[+]
    * code = #created
    * display = "Date created"
    * target[+]
      * code = #CarePlan.created
      * display = "CarePlan.created"
      * equivalence = #equivalent
  * element[+]
    * code = #author
    * display = "Plan author"
    * target[+]
      * code = #CarePlan.author
      * display = "CarePlan.author"
      * equivalence = #equivalent
  * element[+]
    * code = #condition
    * display = "Related diagnosis"
    * target[+]
      * code = #CarePlan.addresses
      * display = "CarePlan.addresses"
      * equivalence = #relatedto
      * comment = "The hypertension diagnosis this plan addresses."
  * element[+]
    * code = #goal
    * display = "Blood pressure goals (backbone)"
    * target[+]
      * code = #CarePlan.goal
      * display = "CarePlan.goal"
      * equivalence = #relatedto
      * comment = "Each inline goal backbone becomes a separate Goal resource referenced by CarePlan.goal."
  * element[+]
    * code = #medication
    * display = "Antihypertensive medications (backbone)"
    * target[+]
      * code = #CarePlan.activity.reference
      * display = "CarePlan.activity.reference"
      * equivalence = #relatedto
      * comment = "Each inline medication backbone becomes a separate MedicationRequest referenced by a CarePlan activity."
  * element[+]
    * code = #activity
    * display = "Planned activities"
    * target[+]
      * code = #CarePlan.activity.detail
      * display = "CarePlan.activity.detail"
      * equivalence = #equivalent
  * element[+]
    * code = #activity.code
    * display = "Activity code"
    * target[+]
      * code = #CarePlan.activity.detail.code
      * display = "CarePlan.activity.detail.code"
      * equivalence = #equivalent
  * element[+]
    * code = #activity.description
    * display = "Activity description"
    * target[+]
      * code = #CarePlan.activity.detail.description
      * display = "CarePlan.activity.detail.description"
      * equivalence = #equivalent
  * element[+]
    * code = #activity.status
    * display = "Activity status"
    * target[+]
      * code = #CarePlan.activity.detail.status
      * display = "CarePlan.activity.detail.status"
      * equivalence = #equivalent

// ── Group 2: Goal elements → Goal ────────────────────────────────────────────
* group[+]
  * source = "https://fake-acme.org/fhir/StructureDefinition/ht-lm-management-plan"
  * target = "https://fake-acme.org/fhir/StructureDefinition/ht-goal"
  * element[+]
    * code = #patient
    * display = "Patient (plan-level)"
    * target[+]
      * code = #Goal.subject
      * display = "Goal.subject"
      * equivalence = #equivalent
      * comment = "The plan-level patient is propagated to each Goal resource."
  * element[+]
    * code = #goal.description
    * display = "Goal description"
    * target[+]
      * code = #Goal.description
      * display = "Goal.description"
      * equivalence = #equivalent
  * element[+]
    * code = #goal.lifecycleStatus
    * display = "Lifecycle status"
    * target[+]
      * code = #Goal.lifecycleStatus
      * display = "Goal.lifecycleStatus"
      * equivalence = #equivalent
  * element[+]
    * code = #goal.statusDate
    * display = "Status date"
    * target[+]
      * code = #Goal.statusDate
      * display = "Goal.statusDate"
      * equivalence = #equivalent
  * element[+]
    * code = #goal.expressedBy
    * display = "Who set the goal"
    * target[+]
      * code = #Goal.expressedBy
      * display = "Goal.expressedBy"
      * equivalence = #equivalent
  * element[+]
    * code = #goal.target
    * display = "Target values"
    * target[+]
      * code = #Goal.target
      * display = "Goal.target"
      * equivalence = #equivalent
  * element[+]
    * code = #goal.target.measure
    * display = "Measure"
    * target[+]
      * code = #Goal.target.measure
      * display = "Goal.target.measure"
      * equivalence = #equivalent
  * element[+]
    * code = #goal.target.detailQuantity
    * display = "Target value"
    * target[+]
      * code = #Goal.target.detail[x]
      * display = "Goal.target.detail[x]"
      * equivalence = #equivalent
  * element[+]
    * code = #goal.target.dueDate
    * display = "Due date"
    * target[+]
      * code = #Goal.target.due[x]
      * display = "Goal.target.due[x]"
      * equivalence = #equivalent

// ── Group 3: Medication elements → MedicationRequest ─────────────────────────
* group[+]
  * source = "https://fake-acme.org/fhir/StructureDefinition/ht-lm-management-plan"
  * target = "https://fake-acme.org/fhir/StructureDefinition/ht-medication-request"
  * element[+]
    * code = #patient
    * display = "Patient (plan-level)"
    * target[+]
      * code = #MedicationRequest.subject
      * display = "MedicationRequest.subject"
      * equivalence = #equivalent
      * comment = "The plan-level patient is propagated to each MedicationRequest resource."
  * element[+]
    * code = #medication.code
    * display = "Medication"
    * target[+]
      * code = #MedicationRequest.medication[x]
      * display = "MedicationRequest.medication[x]"
      * equivalence = #equivalent
  * element[+]
    * code = #medication.intent
    * display = "Intent"
    * target[+]
      * code = #MedicationRequest.intent
      * display = "MedicationRequest.intent"
      * equivalence = #equivalent
  * element[+]
    * code = #medication.authoredOn
    * display = "Authored on"
    * target[+]
      * code = #MedicationRequest.authoredOn
      * display = "MedicationRequest.authoredOn"
      * equivalence = #equivalent
  * element[+]
    * code = #medication.requester
    * display = "Prescriber"
    * target[+]
      * code = #MedicationRequest.requester
      * display = "MedicationRequest.requester"
      * equivalence = #equivalent
  * element[+]
    * code = #medication.reason
    * display = "Reason for prescription"
    * target[+]
      * code = #MedicationRequest.reasonReference
      * display = "MedicationRequest.reasonReference"
      * equivalence = #equivalent
  * element[+]
    * code = #medication.dosageInstruction
    * display = "Dosage instructions"
    * target[+]
      * code = #MedicationRequest.dosageInstruction
      * display = "MedicationRequest.dosageInstruction"
      * equivalence = #equivalent
  * element[+]
    * code = #medication.dosageInstruction.text
    * display = "Dosage text"
    * target[+]
      * code = #MedicationRequest.dosageInstruction.text
      * display = "MedicationRequest.dosageInstruction.text"
      * equivalence = #equivalent
  * element[+]
    * code = #medication.dosageInstruction.timing
    * display = "Timing"
    * target[+]
      * code = #MedicationRequest.dosageInstruction.timing
      * display = "MedicationRequest.dosageInstruction.timing"
      * equivalence = #equivalent
  * element[+]
    * code = #medication.dosageInstruction.dose
    * display = "Dose per administration"
    * target[+]
      * code = #MedicationRequest.dosageInstruction.doseAndRate.dose[x]
      * display = "MedicationRequest.dosageInstruction.doseAndRate.dose[x]"
      * equivalence = #equivalent
  * element[+]
    * code = #medication.dosageInstruction.route
    * display = "Route"
    * target[+]
      * code = #MedicationRequest.dosageInstruction.route
      * display = "MedicationRequest.dosageInstruction.route"
      * equivalence = #equivalent
