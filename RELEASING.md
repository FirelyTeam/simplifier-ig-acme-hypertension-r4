# Releasing

How a version of the ACME Hypertension Remote Patient Monitoring IG goes from `develop` to a published package and guide on Simplifier. Copy this flow for your own Simplifier project: it needs only Git, the GitHub CLI (`gh`), Python, SUSHI and Firely Terminal.

```mermaid
flowchart LR
    subgraph gh["GitHub"]
        dev["develop"] -->|"1 · cut"| rel["release/x.y.z"]
        rel -->|"2 · set_version.py x.y.z<br/>build.ps1"| rel
        rel -->|"3 · pull request<br/>merge commit"| main["main"]
        main -->|"4 · gh release create"| tag["tag vx.y.z<br/>GitHub release"]
        main -->|"5 · merge back<br/>new ### Unreleased"| dev2["develop"]
    end
    subgraph local["Local machine · Firely Terminal"]
        sync["fhir project sync"]
    end
    subgraph sp["Simplifier"]
        proj["project acme-hypertension-r4<br/>QC and live guide"]
        proj -->|"6 · publish by hand"| pkg["package<br/>acme.hypertension.r4 x.y.z"]
        proj -->|"6 · publish by hand"| guide["guide version x.y.z"]
    end
    dev -.->|"any time, to check"| sync
    rel -.->|"any time, to check"| sync
    dev2 -->|"6 · sync the release"| sync
    sync --> proj
```

## Ground rules

- **One version number, in `package.json`.** `scripts/set_version.py` copies it everywhere else: `guide.yaml`, `ImplementationGuide.json` and the install snippets on the pages. The profiles and other resources carry no version of their own, in JSON or FSH: Simplifier sets it when it creates the package. `--check` fails when anything is out of step; the [release check](.github/workflows/release-check.yaml) runs it on release branches and pull requests to `main`.
- **One change log**, the [Change log page](guides/acme-hypertension-r4/Home/change-log.page.md). While you work, add every change under `### Unreleased`. The release turns that heading into the version and date, and the GitHub release notes are taken from it.
- **`main` only receives release branches.** Every merge into `main` is a release.
- **The Simplifier project follows `develop`.** The live guide is the current build. Packages and published guide versions are frozen snapshots of a release.

Pick the version with [semantic versioning](https://semver.org): a breaking change to a profile is a major version, new content is a minor version, fixes are a patch.

## Steps

### 1. Cut the release branch

```powershell
git switch develop
git pull
git switch -c release/1.0.0
```

### 2. Set the version

```powershell
python scripts/set_version.py 1.0.0
python scripts/set_version.py --check
./scripts/build.ps1
```

`set_version.py` sets the version and today's date, turns `### Unreleased` into `### 1.0.0 (date)` and rebuilds the guide. `build.ps1` runs the quality control; fix every error before you go on. Read the change log section once more: it becomes the release notes.

```powershell
git commit -am "Set version 1.0.0"
git push -u origin release/1.0.0
```

### 3. Open a pull request to `main`

```powershell
gh pr create --base main --title "Release 1.0.0" --body "Release 1.0.0. See the change log."
```

The validation and the release check run on it. Last fixes go on the release branch, not on `develop`. Merge with a **merge commit** (not squash), so that `main` and `develop` share their history.

### 4. Create the GitHub release

On the merged `main`:

```powershell
git switch main
git pull
python scripts/set_version.py --notes > release-notes.tmp.md
gh release create v1.0.0 --target main --title "1.0.0" --notes-file release-notes.tmp.md
Remove-Item release-notes.tmp.md
```

This creates the tag `v1.0.0` on `main`. Later, [`publish-package.yaml`](.github/workflows/publish-package.yaml) will publish the package on this event; it is disabled for now, so step 6 is done by hand.

### 5. Merge `main` back into `develop`

```powershell
git switch develop
git merge main
```

Then add an empty `### Unreleased` section at the top of the change log for the next version, and push:

```powershell
git commit -am "Start the change log for the next version"
git push
```

### 6. Publish on Simplifier

`develop` now has the same content as the release, so sync it to the Simplifier project first:

```powershell
fhir project sync
```

Then, on [simplifier.net](https://simplifier.net/acme-hypertension-r4):

1. **Package.** Create a new package version of the project. Simplifier builds it with [`package.bake.yaml`](package.bake.yaml): conformance resources (including the FSH logical models and ConceptMaps in `fsh-generated/`), examples and snapshots, without the guide. Check that the name is `acme.hypertension.r4` and the version is `1.0.0`, also on the resources in it, then publish it. A published package version cannot be changed or removed.
2. **Guide.** Publish the guide `acme-hypertension-r4` as version `1.0.0`. This freezes the guide as it is now; the live guide keeps following `develop`.

Check the result:

```powershell
fhir versions acme.hypertension.r4      # 1.0.0 is listed
fhir install acme.hypertension.r4 1.0.0 # and installs
```

## Something went wrong

- **The check fails on the release branch.** Run `python scripts/set_version.py <version>` again, or fix what it reports.
- **A problem after the GitHub release, before Simplifier.** Fix it on a new release branch with the next patch version. Don't move a tag that others may have fetched.
- **A problem in a published package.** Packages cannot be changed. Release a patch version.
