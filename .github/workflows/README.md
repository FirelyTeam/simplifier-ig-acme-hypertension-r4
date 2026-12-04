# GitHub Actions Workflows

Example workflows for CI/CD with FHIR resources. All workflows are currently set to **manual trigger only** (`workflow_dispatch`).

| Workflow | Description |
|----------|-------------|
| `publish-package.yaml` | Publish the FHIR package |
| `resource-validation-donet.yaml` | Validate resources using the .NET FHIR validator |
| `resource-validation-java.yaml` | Validate resources using the Java FHIR validator |
| `sync-simplifier.yaml` | Sync resources to Simplifier using Firely Terminal |

> **Note:** These workflows may need to be adapted to your project before enabling automated triggers.