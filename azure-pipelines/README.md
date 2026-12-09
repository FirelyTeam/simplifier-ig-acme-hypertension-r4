# Azure Pipelines

Example Azure DevOps pipelines for validating and syncing the FHIR resources in this repo.

| File | Trigger | What it does |
|------|---------|--------------|
| `azure-pipeline-resource-validation-dotnet.yml` | push to `main` / `develop` / `release/*` | Runs Quality Control rules (`validator/custom`) with **Firely Terminal** (`fhir check`). Fails the build on errors. |
| `azure-pipeline-resource-validation-java.yml` | pull request to `main` / `develop` / `release/*` | Validates resources with the **HL7 Java validator**. Doesn't fail the build: the report is the signal. |
| `azure-pipeline-simplifier-sync.yml` | push to `main` | Syncs the repo to your Simplifier project with Firely Terminal. |

## Setup

1. In Azure DevOps: **Pipelines** → **New pipeline** → pick the repository → **Existing Azure Pipelines YAML file** → choose one of the files above. Repeat for each pipeline you want.
2. Under **Edit** → **Variables** (or a linked variable group), add:

| Variable | Needed by | Secret? |
|----------|-----------|---------|
| `SIMPLIFIER_USERNAME` | .NET, sync | Yes (Simplifier account email) |
| `SIMPLIFIER_PASSWORD` | .NET, sync | Yes |
| `SIMPLIFIER_PROJECTURLKEY` | sync | No (the URL key from your Simplifier project URL) |

The Java pipeline needs no credentials: the HL7 validator resolves all (public) dependencies from `packages.fhir.org`. Add a `fhir login` + `fhir restore` step only if you introduce a private Simplifier dependency.

## Reports

Both validation pipelines attach a markdown report to the build summary and publish the raw validator output as the `fhir-validation-results` pipeline artifact. Both render their report from the Bundle of OperationOutcomes with `scripts/generate_validation_report.py`.
