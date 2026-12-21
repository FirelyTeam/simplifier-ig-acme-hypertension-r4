# Implementation Guide Tooling

This Implementation Guide can be maintained in two ways. Use whichever fits your workflow best — both are fully supported.

---

## Option A: Edit directly in Simplifier (no tooling required)

You can manage this IG entirely through the [Simplifier.net](https://simplifier.net) web interface or by editing inside the `guides/` folder

---

## Option B: Use `scripts/build_ig.py` (local workflow)

The guide lives in `guides/<url-key>/`, in the folder layout Simplifier reads, and you edit its pages there directly. `scripts/build_ig.py` generates the parts that follow from the FHIR content in `input/`:

- **`Home/artifacts/`**: a page per resource in `input/resources/` and `fsh-generated/resources/`, and per example in `input/examples/`, made from the templates in `scripts/templates/`. The folder is wiped and rebuilt on every run, so don't edit it by hand: change the template instead.
- **`toc.yaml`** in every folder: entries for removed pages are dropped and new pages and folders are added at the end. Reorder or rename entries by hand and the next build keeps your changes.
- **`ImplementationGuide.json`**, the Mermaid profile diagram from the profiles and the references in the examples (`profile_diagram.py`), the requirements per actor from the obligations and mappings in the profiles (`actor_requirements.py`) and the in-page TOCs (`add_page_toc.py`).

### Prerequisites

- Python >= 3.9 with PyYAML (`pip install pyyaml`)
- *(Optional)* [SUSHI](https://fshschool.org/docs/sushi/) if you use FHIR Shorthand (`.fsh` files)

### Usage

Run from anywhere:

```bash
python scripts/build_ig.py
```

> If you use FSH, run SUSHI first so `fsh-generated/resources/` is populated before generating:
> ```bash
> sushi .
> python scripts/build_ig.py
> ```

### StructureMaps

`input/maps/<id>.map` is a map in the FHIR Mapping Language, and `input/maps/<id>.json` a sample source for it: JSON in the shape of a logical model, with the logical model's canonical URL as `resourceType`. `python scripts/build_maps.py` uses the HL7 Java validator (it needs Java and downloads the validator the first time) to

- compile each map to `input/resources/StructureMap-<id>.json`. R4 FML has no syntax for metadata, so the script takes it from the map's `/// key = "value"` lines,
- transform the sample into `input/examples/<ResourceType>-<id>-result.json`, which the QC validates like any other example.

Run it after changing a map or a sample, and before the build. It takes a few minutes. The validator keeps its own FHIR package cache in the system temp folder, because it would empty `~/.fhir/packages` that Firely Terminal uses. `input/maps/` is not uploaded to Simplifier (`.simplifierupload`).

### Adding a page

Create `guides/<url-key>/Home/<section>/<name>.page.md` and run the build. The page is added to the end of that folder's `toc.yaml` under a name made from the file name; move or rename the entry there if you like. A new folder with pages becomes a new menu item.

### Artifact page templates

`scripts/templates/<folder>.md` is the page for one resource and `<folder>.index.md` is the overview of its folder. Resource types without their own template use `default.md` and `default.index.md`. `<folder>.<resourcetype>.md` is the page for one resource type in a folder, such as `examples.questionnaireresponse.md`. Placeholders filled by the build: `{{ig-var: id}}`, `{{ig-var: url}}`, `{{ig-var: folder}}`, `{{ig-var: reference}}` (`ResourceType/id`) and, in index templates, `{{ig-var: type}}`. Reusable FQL snippets that the templates include with `{{page:...}}` live in `guides/<url-key>/Home/_pagetemplates/`. Folders that start with `_` hold such fragments: the build keeps them out of the TOC.

### Folder structure

```
project-root/
├── .simplifierupload           # Simplifier upload config
├── input/                      # FHIR content
│   ├── resources/              # Conformance resources (.json)
│   ├── examples/               # Example resources (.json)
│   └── fsh/                    # FSH source (SUSHI writes fsh-generated/)
├── scripts/
│   ├── build_ig.py
│   └── templates/              # Artifact page templates
└── guides/
    └── <url-key>/              # The IG: edit here, upload this to Simplifier
        ├── guide.yaml
        ├── variables.yaml
        ├── styles/custom/      # master.html, settings.style, style.css
        ├── ImplementationGuide.json   # generated
        └── Home/
            ├── index.page.md
            ├── <section>/      # your pages + toc.yaml
            ├── images/
            ├── _pagetemplates/ # FQL snippets (not in the TOC)
            └── artifacts/      # generated
```

### Uploading to Simplifier

After generating, upload the `guides/` folder to your Simplifier project. The `.simplifierupload` file in the project root controls what gets uploaded.

---
