---
topic: structuremap-ht-sm-blood-pressure
canonical: https://fake-acme.org/fhir/StructureMap/ht-sm-blood-pressure
resource-status: draft
computable-name: HtSmBloodPressure
expand: 2
---

## {{page-title}}

  {{page:Resource-Meta-Table}}

  Transforms a blood pressure reading in the shape of the BloodPressureReading logical model, as a home monitor or device platform sends it, into an Observation that conforms to HtBloodPressure.

### Map

The map in the FHIR Mapping Language (FML). The source is JSON in the shape of a logical model; `resourceType` holds the logical model's canonical URL, which is how the HL7 Java validator recognises it.

{{render}}

### Sample source

```json
{
  "resourceType": "https://fake-acme.org/fhir/StructureDefinition/ht-lm-blood-pressure",
  "patient": {
    "reference": "Patient/ht-patient-williams",
    "display": "Robert James Williams"
  },
  "effectiveDateTime": "2025-05-12T07:40:00-05:00",
  "method": {
    "coding": [
      {
        "system": "http://snomed.info/sct",
        "code": "95691000146106",
        "display": "Measurement of blood pressure using automatic blood pressure monitor"
      }
    ]
  },
  "systolic": {
    "value": 128,
    "unit": "mmHg"
  },
  "diastolic": {
    "value": 80,
    "unit": "mmHg"
  },
  "status": "final"
}
```

### Result

The sample transformed by this map: {{pagelink:example-ht-sm-blood-pressure-result}}. It is validated against the profiles it claims, like every other example.

### Formal views

{{page:Resource-View-Example}}
