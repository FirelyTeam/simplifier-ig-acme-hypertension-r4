# CLAUDE.md

ACME Hypertension Remote Patient Monitoring IG: a public example Simplifier project, a FHIR R4 Implementation Guide on top of [`acme.base.r4`](https://github.com/FirelyTeam/simplifier-ig-acme-base-r4) 5.0.0. ACME is fictional. Others copy this repository as a template, so keep it clean and conventional. [README.md](README.md) has the overview and diagrams, [RELEASING.md](RELEASING.md) the release flow, [scripts/ig-tooling.md](scripts/ig-tooling.md) the guide build.

## Build and check

```powershell
./scripts/build.ps1          # SUSHI -> scripts/build_ig.py -> fhir restore -> fhir check custom
./scripts/build.ps1 -Sync    # ... then fhir project sync (only when asked: it updates the live guide)
python scripts/build_ig.py   # regenerate the guide only
python scripts/build_maps.py # compile input/maps/*.map and run them on their samples (Java; before the build)
python scripts/set_version.py --check
```

QC must end with 0 errors. Warnings are reported but don't fail the build. `fhir check` needs a licensed Firely Terminal (4.0.0) that is signed in.

## Where to edit, and what is generated

| Edit | Generated: never edit by hand |
|---|---|
| `input/resources/`: profiles, terminology, CapabilityStatements, Questionnaire (JSON) | `fsh-generated/`: SUSHI output |
| `input/examples/`: example instances | `guides/acme-hypertension-r4/Home/artifacts/`: wiped and rebuilt from `scripts/templates/` |
| `input/fsh/`: logical models, ConceptMaps, ActorDefinitions (FSH) | `guides/acme-hypertension-r4/ImplementationGuide.json` |
| `input/maps/`: StructureMaps in FML (`<id>.map`) and their sample source (`<id>.json`) | `input/resources/StructureMap-*.json` and `input/examples/*-result.json`: `build_maps.py` output |
| `guides/acme-hypertension-r4/Home/**/*.page.md`, `guide.yaml`, `variables.yaml`, `styles/` | The profile diagram, actor requirements and in-page TOCs that `build_ig.py` writes into pages |
| `toc.yaml`: order and names (the build only adds and drops entries) | |
| `scripts/templates/`: the artifact pages | |

Change an artifact page through its template in `scripts/templates/`. Shared FQL snippets live in `Home/_pagetemplates/`.

## Conventions

- Canonical base `https://fake-acme.org/fhir/`. Profile ids start with `ht-`, profile names with `Ht`, and the publisher is `ACME`. `validator/custom.rules.yaml` checks all of this.
- **No `version` in resources**, in JSON or FSH: Simplifier sets it when it creates the package. The only version is in `package.json`, and `set_version.py` copies it to `guide.yaml` and `ImplementationGuide.json`.
- Add every change a user of the IG would notice to `### Unreleased` in [the change log](guides/acme-hypertension-r4/Home/change-log.page.md). It becomes the release notes.
- ActorDefinitions are R5 resources, written as R4 `Basic` through `hl7.fhir.uv.xver-r5.r4`. Obligations go on profiled elements.
- A QC suppression always gets a comment with the reason, what it hides beyond that, and when to remove it.
- Pages follow the ACME house style (`styles/custom/`). Diagrams are Mermaid.

## Branches and releases

- Work on `develop`. `main` only receives `release/x.y.z` branches, merged with a merge commit. Every merge into `main` is a release.
- Follow [RELEASING.md](RELEASING.md) to the letter. The maintainer merges the release pull request and publishes the package and guide version on Simplifier by hand. Don't do either unless asked.
- Commit messages: one plain sentence that says what changed, for example "Show the ConceptMap rendering above the tabs".

## Simplifier and CI

- Simplifier project and guide: `acme-hypertension-r4`, package `acme.hypertension.r4`. The live guide follows `develop`.
- Simplifier QC results: https://simplifier.net/acme-hypertension-r4/~issues?source=QualityControl. They can differ from local QC, because Simplifier can resolve a core CodeSystem to a newer version from a dependency.
- `.github/workflows/` is the real CI. `azure-pipelines/` contains examples for Azure DevOps, for demo purposes only. Nothing runs them.
- `fhirpkg.lock.json`, `project.yaml`, `feed.config.json` and `.simplifier/` are local and gitignored. Firely Terminal versions write different lock file formats: after switching versions, run `fhir restore` with the version you'll use.
