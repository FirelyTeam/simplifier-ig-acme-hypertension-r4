# GitHub Actions Workflows

Example workflows for CI/CD with FHIR resources. The .NET validation runs on every push to `main`, `develop` and `release/*`, the Java validation on pull requests to them; the release check runs on release branches and pull requests to `main`. The other workflows are manual (`workflow_dispatch`) or disabled.

| Workflow | Description |
|----------|-------------|
| `publish-package.yaml` | Publish the FHIR package when a GitHub release is published (disabled for now, see [RELEASING.md](../../RELEASING.md)) |
| `release-check.yaml` | Check that all version numbers match `package.json` (`scripts/set_version.py --check`) |
| `resource-validation-donet.yaml` | Validate resources using the .NET FHIR validator |
| `resource-validation-java.yaml` | Validate resources using the Java FHIR validator |
| `sync-simplifier.yaml` | Sync resources to Simplifier using Firely Terminal |

> **Note:** These workflows may need to be adapted to your project before enabling automated triggers.