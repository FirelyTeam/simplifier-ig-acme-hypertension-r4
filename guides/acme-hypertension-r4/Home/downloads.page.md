---
topic: downloads
---

## Downloads

### Package

The profiles, terminology, CapabilityStatements, Questionnaire and examples are published as the FHIR package [`acme.hypertension.r4`](https://simplifier.net/packages/acme.hypertension.r4) on Simplifier.

> The package is not published yet. The first release will be version 1.0.0.

| Package | Version | FHIR version |
|---|---|---|
| `acme.hypertension.r4` | {{variable:guide-version}} | R4 (4.0.1) |

The package depends on `hl7.fhir.r4.core` 4.0.1, `hl7.fhir.uv.extensions.r4` 5.4.0 and `acme.base.r4` 5.0.0. Firely Terminal and Simplifier install these along with it.

### Using the package

Add the package to the `dependencies` in your project's `package.json`:

```json
"dependencies": {
  "hl7.fhir.r4.core": "4.0.1",
  "acme.hypertension.r4": "1.2.0"
}
```

Or install it with Firely Terminal:

```
fhir install acme.hypertension.r4 1.2.0
```

### Validating

Validate your resources against the profiles with Firely Terminal. A resource is checked against the profiles it claims in `meta.profile`:

```
fhir install acme.hypertension.r4 1.2.0
fhir validate my-blood-pressure.json
```
