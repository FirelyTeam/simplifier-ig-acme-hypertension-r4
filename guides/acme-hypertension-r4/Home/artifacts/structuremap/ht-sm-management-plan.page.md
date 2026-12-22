---
topic: structuremap-ht-sm-management-plan
canonical: https://fake-acme.org/fhir/StructureMap/ht-sm-management-plan
resource-status: draft
computable-name: HtSmManagementPlan
expand: 2
---

## {{page-title}}

  {{page:Resource-Meta-Table}}

  Transforms a management plan in the shape of the HypertensionManagementPlan logical model, as an EHR exports it, into a transaction Bundle: an HtCarePlan, an HtGoal per goal and an HtMedicationRequest per medication. The care plan refers to the goals and medication requests by their entries' urn:uuid, which the server replaces with the ids it assigns.

### Map

The map in the FHIR Mapping Language (FML). The source is JSON in the shape of a logical model; `resourceType` holds the logical model's canonical URL, which is how the HL7 Java validator recognises it.

{{render}}

### Sample source

```json
{
  "resourceType": "https://fake-acme.org/fhir/StructureDefinition/ht-lm-management-plan",
  "identifier": [
    {
      "system": "https://fake-acme.org/fhir/careplans",
      "value": "CP-2025-HT-002"
    }
  ],
  "patient": {
    "reference": "Patient/ht-patient-williams",
    "display": "Robert James Williams"
  },
  "status": "active",
  "category": {
    "coding": [
      {
        "system": "http://snomed.info/sct",
        "code": "736286003",
        "display": "Hypertension clinical management plan"
      }
    ]
  },
  "period": {
    "start": "2025-01-05",
    "end": "2025-07-05"
  },
  "created": "2025-01-05T09:45:00-06:00",
  "author": {
    "reference": "Practitioner/ht-practitioner-chen",
    "display": "Dr. Emily Lin Chen"
  },
  "condition": {
    "reference": "Condition/ht-condition-williams-hypertension",
    "display": "Hypertensive disorder"
  },
  "goal": [
    {
      "description": {
        "coding": [
          {
            "system": "http://snomed.info/sct",
            "code": "315612005",
            "display": "Target systolic blood pressure"
          }
        ],
        "text": "Achieve and maintain blood pressure below 135/85 mmHg"
      },
      "lifecycleStatus": "active",
      "statusDate": "2025-01-05",
      "expressedBy": {
        "reference": "Practitioner/ht-practitioner-chen",
        "display": "Dr. Emily Lin Chen"
      },
      "target": [
        {
          "measure": {
            "coding": [
              {
                "system": "http://loinc.org",
                "code": "8480-6",
                "display": "Systolic blood pressure"
              }
            ]
          },
          "detailQuantity": {
            "value": 135,
            "comparator": "<",
            "unit": "mmHg",
            "system": "http://unitsofmeasure.org",
            "code": "mm[Hg]"
          },
          "dueDate": "2025-07-05"
        },
        {
          "measure": {
            "coding": [
              {
                "system": "http://loinc.org",
                "code": "8462-4",
                "display": "Diastolic blood pressure"
              }
            ]
          },
          "detailQuantity": {
            "value": 85,
            "comparator": "<",
            "unit": "mmHg",
            "system": "http://unitsofmeasure.org",
            "code": "mm[Hg]"
          },
          "dueDate": "2025-07-05"
        }
      ]
    }
  ],
  "medication": [
    {
      "code": {
        "coding": [
          {
            "system": "https://fake-acme.org/fhir/CodeSystem/ht-antihypertensive-medications",
            "code": "ACME-MED-002",
            "display": "Amlodipine"
          }
        ],
        "text": "Amlodipine 5mg tablet"
      },
      "intent": "order",
      "authoredOn": "2025-01-05T09:45:00-06:00",
      "requester": {
        "reference": "Practitioner/ht-practitioner-chen",
        "display": "Dr. Emily Lin Chen"
      },
      "reason": {
        "reference": "Condition/ht-condition-williams-hypertension",
        "display": "Hypertensive disorder"
      },
      "dosageInstruction": [
        {
          "text": "Take 5mg by mouth once daily",
          "timing": {
            "repeat": {
              "frequency": 1,
              "period": 1,
              "periodUnit": "d"
            }
          },
          "dose": {
            "value": 5,
            "unit": "mg",
            "system": "http://unitsofmeasure.org",
            "code": "mg"
          },
          "route": {
            "coding": [
              {
                "system": "http://snomed.info/sct",
                "code": "26643006",
                "display": "Oral route"
              }
            ]
          }
        }
      ]
    },
    {
      "code": {
        "coding": [
          {
            "system": "https://fake-acme.org/fhir/CodeSystem/ht-antihypertensive-medications",
            "code": "ACME-MED-005",
            "display": "Hydrochlorothiazide"
          }
        ],
        "text": "Hydrochlorothiazide 12.5mg tablet"
      },
      "intent": "order",
      "authoredOn": "2025-02-25T10:30:00-06:00",
      "requester": {
        "reference": "Practitioner/ht-practitioner-chen",
        "display": "Dr. Emily Lin Chen"
      },
      "reason": {
        "reference": "Condition/ht-condition-williams-hypertension",
        "display": "Hypertensive disorder"
      },
      "dosageInstruction": [
        {
          "text": "Take 12.5mg by mouth once daily in the morning",
          "timing": {
            "repeat": {
              "frequency": 1,
              "period": 1,
              "periodUnit": "d",
              "when": [
                "MORN"
              ]
            }
          },
          "dose": {
            "value": 12.5,
            "unit": "mg",
            "system": "http://unitsofmeasure.org",
            "code": "mg"
          },
          "route": {
            "coding": [
              {
                "system": "http://snomed.info/sct",
                "code": "26643006",
                "display": "Oral route"
              }
            ]
          }
        }
      ]
    }
  ],
  "activity": [
    {
      "code": {
        "coding": [
          {
            "system": "http://snomed.info/sct",
            "code": "135840009",
            "display": "Blood pressure monitoring"
          }
        ],
        "text": "Home blood pressure monitoring"
      },
      "description": "Measure and record blood pressure daily in the morning using home monitor, log results in patient portal",
      "status": "in-progress"
    },
    {
      "code": {
        "coding": [
          {
            "system": "http://snomed.info/sct",
            "code": "183063000",
            "display": "Low salt diet education"
          }
        ],
        "text": "DASH diet and sodium reduction"
      },
      "description": "Follow DASH eating plan, limit sodium to less than 2000mg daily, increase fruits and vegetables",
      "status": "in-progress"
    }
  ]
}
```

### Result

The sample transformed by this map: {{pagelink:example-ht-sm-management-plan-result}}. It is validated against the profiles it claims, like every other example.

### Formal views

{{page:Resource-View-Example}}
