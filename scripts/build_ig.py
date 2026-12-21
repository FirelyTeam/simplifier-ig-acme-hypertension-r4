#!/usr/bin/env python3
"""Generate the derived parts of the Simplifier IG in guides/<url-key>/.

The guide itself (guide.yaml, variables.yaml, styles/ and the pages, images and
_pagetemplates under Home/) is edited in place. Folders whose name starts
with _ hold fragments that pages include, not pages, so they stay out of the TOC. This script adds what can be derived:
  - Home/<artifacts-path>/: a page per resource in input/resources/ and
    fsh-generated/resources/ and per example in input/examples/, from
    scripts/templates/<folder>.md (default.md when there is no specific one), plus
    the profile diagram on the Profiles overview (profile_diagram.py). This folder
    is wiped and rebuilt on every run, so don't edit it by hand.
  - toc.yaml in every other folder: entries for removed pages are dropped and new
    pages and folders are appended, so order and names you set by hand are kept.
  - ImplementationGuide.json: id, canonical, version, publisher, description,
    jurisdiction, license and FHIR version from package.json, title from
    guide.yaml and status from guide-status in variables.yaml. guide.yaml holds
    only the fields Simplifier knows,
  - the requirements per actor on pages with ACTOR-REQUIREMENTS markers
    (actor_requirements.py),
  - the in-page TOCs (add_page_toc.py).

Requires PyYAML (pip install pyyaml). Run SUSHI first if you changed FSH.

Usage: python scripts/build_ig.py
"""
import json
import re
import shutil
from pathlib import Path

import yaml

import actor_requirements
import add_page_toc
import profile_diagram

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / "input"
FSH_RESOURCES = ROOT / "fsh-generated" / "resources"
TEMPLATES = Path(__file__).resolve().parent / "templates"
GUIDE = next((ROOT / "guides").glob("*/guide.yaml")).parent  # ponytail: one guide per repo

# resource types that get their own artifacts folder; any other resource is shown as an example
ARTIFACT_TYPES = {"CapabilityStatement", "CodeSystem", "ConceptMap", "MessageDefinition",
                  "NamingSystem", "Questionnaire", "SearchParameter", "StructureDefinition", "StructureMap",
                  "ValueSet"}


def read_toc(folder):
    path = folder / "toc.yaml"
    return (yaml.safe_load(path.read_text(encoding="utf-8")) if path.is_file() else None) or []


def write_toc(folder, entries):
    with open(folder / "toc.yaml", "w", encoding="utf-8") as f:
        yaml.dump(entries, f, default_flow_style=False, allow_unicode=True, sort_keys=False)


def title(name):
    return "Index" if name.lower() == "index" else name.replace("-", " ").replace("_", " ").title()


def load_resources(*folders):
    """Parsed JSON resources with resourceType and id, first occurrence wins."""
    seen = {}
    for folder in folders:
        for path in sorted(folder.glob("*.json")) if folder.is_dir() else []:
            try:
                res = json.loads(path.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, UnicodeDecodeError) as e:
                print(f"Skipping {path.name}: {e}")
                continue
            if res.get("resourceType") and res.get("id"):
                seen.setdefault((res["resourceType"], res["id"]), res)
    return list(seen.values())


def read_text(path):
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def fill(template, variables):
    """Resolve {{ig-var: name}} placeholders; unknown names are left untouched."""
    return re.sub(r"\{\{ig-var:\s*([^}]+?)\s*\}\}", lambda m: variables.get(m.group(1), m.group(0)), template)


def template(folder, suffix=""):
    path = TEMPLATES / f"{folder}{suffix}.md"
    return (path if path.is_file() else TEMPLATES / f"default{suffix}.md").read_text(encoding="utf-8")


def artifact_group(res):
    """Artifacts folder title for a conformance resource, None for anything shown as an example."""
    if res["resourceType"] == "StructureDefinition":
        if res.get("kind") == "logical":
            return "Logical"
        if res.get("type") == "Extension":
            return "Extension"
    if res["resourceType"] == "Basic" and any(c.get("code") == "ActorDefinition"
                                              for c in res.get("code", {}).get("coding", [])):
        return "ActorDefinition"  # an R5 ActorDefinition in R4, see input/fsh/actors.fsh
    return res["resourceType"] if res["resourceType"] in ARTIFACT_TYPES else None


def extension_vars(res):
    """ig-vars ext-<name> for the cross-version extensions of a Basic, e.g. ActorDefinition.title -> ext-title.

    Written into the page at build time: Simplifier's inline FQL cannot select these extension values.
    """
    if res["resourceType"] != "Basic":
        return {}
    out = {}
    for ext in res.get("extension", []) + res.get("modifierExtension", []):
        value = next((v for k, v in ext.items() if k.startswith("value")), None)
        if isinstance(value, str):
            out[f"ext-{ext['url'].rsplit('.', 1)[-1]}"] = value
    if "ext-capabilities" in out:  # the CapabilityStatement's page is capabilitystatement-<its id>
        out["ext-capabilities-id"] = out["ext-capabilities"].rstrip("/").rsplit("/", 1)[-1]
    return out


def build_artifacts(artifacts):
    if artifacts.exists():
        shutil.rmtree(artifacts)
    artifacts.mkdir()
    (artifacts / "index.page.md").write_text(
        "## {{page-title}}\n\n"
        "This section contains all the FHIR artifacts defined in this Implementation Guide.\n\n"
        "{{index:children}}\n", encoding="utf-8")

    groups = {}
    for res in load_resources(INPUT / "resources", FSH_RESOURCES):
        groups.setdefault(artifact_group(res) or "Examples", []).append(res)
    if examples := load_resources(INPUT / "examples"):
        groups.setdefault("Examples", []).extend(examples)

    toc = [{"name": "Index", "filename": "index.page.md"}]
    for name in sorted(groups, key=lambda n: (n == "Examples", n)):
        folder = artifacts / name.lower()
        folder.mkdir()
        toc.append({"name": name, "filename": folder.name})
        (folder / "index.page.md").write_text(
            fill(template(folder.name, ".index"), {"folder": folder.name, "type": name}), encoding="utf-8")
        entries = [{"name": "Index", "filename": "index.page.md"}]
        page = template(folder.name)
        for res in sorted(groups[name], key=lambda r: r["id"]):
            # a page for one resource type in the folder, e.g. examples.questionnaireresponse.md
            own = TEMPLATES / f"{folder.name}.{res['resourceType'].lower()}.md"
            (folder / f"{res['id']}.page.md").write_text(fill(own.read_text(encoding="utf-8") if own.is_file() else page, {
                "id": res["id"],
                "url": res.get("url", ""),
                "folder": folder.name,
                "reference": f"{res['resourceType']}/{res['id']}",
                # Written in at build time: Simplifier's guide FQL returns nothing for `for Resource`
                # and `from Resource` queries, only for typed ones such as `from StructureDefinition`.
                "parent": res.get("baseDefinition", ""),
                "status": res.get("status", ""),
                "name": res.get("name", ""),
                "description": text_of(res.get("description")) or "",
                "base-type": res.get("type", ""),
                # a StructureMap's sample source, see scripts/build_maps.py
                "map-source": read_text(INPUT / "maps" / f"{res['id']}.json").strip(),
                **extension_vars(res),
            }), encoding="utf-8")
            entries.append({"name": res["id"], "filename": f"{res['id']}.page.md"})
        write_toc(folder, entries)
        print(f"  {len(groups[name])} {name} page(s)")
    write_toc(artifacts, toc)
    if (artifacts / "structuredefinition").is_dir():
        profile_diagram.main(artifacts / "structuredefinition" / "index.page.md",
                             *artifacts.parent.rglob("profile-relationships.page.md"))
    actor_requirements.main(*artifacts.parent.rglob("actor-requirements.page.md"))


def found_entries(folder):
    """toc entries for the pages and page-holding subfolders in folder, index first."""
    files = sorted(folder.glob("*.page.md"), key=lambda f: (f.name.lower() != "index.page.md", f.name))
    dirs = sorted(d for d in folder.iterdir()
                  if d.is_dir() and d.name[0] not in "._"
                  and any(d.rglob("*.page.md")))
    return ([{"name": title(f.name[:-len(".page.md")]), "filename": f.name} for f in files]
            + [{"name": title(d.name), "filename": d.name} for d in dirs])


def sync_toc(folder):
    """Drop toc.yaml entries that no longer exist and append new pages and folders."""
    found = found_entries(folder)
    present = {e["filename"] for e in found}
    kept = [e for e in read_toc(folder) if e["filename"] in present]
    known = {e["filename"] for e in kept}
    write_toc(folder, kept + [e for e in found if e["filename"] not in known])


def sync_tocs(home, artifacts):
    for folder in [home, *sorted(d for d in home.rglob("*") if d.is_dir())]:
        parts = folder.relative_to(home).parts
        if artifacts in (folder, *folder.parents) or any(p[0] == "." for p in parts):
            continue
        if any(p[0] == "_" for p in parts):  # _pagetemplates etc.: fragments, not pages; Simplifier only needs the file
            if not (folder / "toc.yaml").is_file():
                write_toc(folder, [])
        else:
            sync_toc(folder)


def page_tree(folder, url, name):
    """Page node for folder; its index.page.md is the folder node itself, as Simplifier does it."""
    node = {"nameUrl": url, "title": name, "generation": "generated"}
    children = [{"nameUrl": f"{url}/{e['filename']}", "title": e["name"], "generation": "markdown"}
                if e["filename"].endswith(".page.md")
                else page_tree(folder / e["filename"], f"{url}/{e['filename']}", e["name"])
                for e in read_toc(folder) if e["filename"].lower() != "index.page.md"]
    if children:
        node["page"] = children
    return node


def text_of(value):
    """Plain string from a string, HumanName[] or CodeableConcept."""
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        value = value[0] if value else {}
    if isinstance(value, dict):
        if value.get("text"):
            return value["text"]
        if value.get("given") or value.get("family"):
            return " ".join(value.get("given", []) + [value.get("family", "")]).strip()
        return next((c["display"] for c in value.get("coding", []) if c.get("display")), None)
    return None


def describe(res):
    """The resource's own description, else '<type> for <subject>' when it has a subject display."""
    if text := text_of(res.get("description")):
        return text
    subject = (res.get("subject") or res.get("patient") or {}).get("display")
    return f"{res['resourceType']} for {subject}" if subject else None


def build_ig_resource(cfg, pkg, variables, home):
    entries = []
    for is_example, res in ([(False, r) for r in load_resources(INPUT / "resources", FSH_RESOURCES)]
                            + [(True, r) for r in load_resources(INPUT / "examples")]):
        entry = {"reference": {"reference": f"{res['resourceType']}/{res['id']}"},
                 "name": res.get("title") or text_of(res.get("name")) or title(res["id"])}
        if description := describe(res):
            entry["description"] = description
        profiles = res.get("meta", {}).get("profile", [])
        if is_example and profiles:
            entry["exampleCanonical"] = profiles[0]
        else:
            entry["exampleBoolean"] = is_example
        entries.append(entry)

    ig = {
        "resourceType": "ImplementationGuide",
        "id": pkg["name"],
        "url": f"{pkg['canonical'].rstrip('/')}/ImplementationGuide/{pkg['name']}",
        "version": pkg["version"],
        "name": cfg["title"].replace(" ", ""),
        "title": cfg["title"],
        "status": str(variables.get("guide-status", "draft")).lower(),
        "publisher": pkg.get("author"),
        "description": pkg.get("description") or cfg.get("description"),
        "jurisdiction": [{"coding": [dict(zip(("system", "code"), j.split("#", 1)))]}
                         for j in [pkg.get("jurisdiction")] if j and "#" in j],
        "packageId": pkg["name"],
        "license": pkg.get("license"),
        "fhirVersion": pkg["fhirVersions"],
        "definition": {"resource": entries, "page": page_tree(home, "Home", "Home")},
    }
    ig = {k: v for k, v in ig.items() if v}  # drop empty optional elements
    (home.parent / "ImplementationGuide.json").write_text(
        json.dumps(ig, indent=2, ensure_ascii=False), encoding="utf-8")


def main():
    cfg = yaml.safe_load((GUIDE / "guide.yaml").read_text(encoding="utf-8"))
    pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    variables = yaml.safe_load((GUIDE / "variables.yaml").read_text(encoding="utf-8")) or {}
    if str(cfg.get("version")) != pkg["version"]:
        print(f"Warning: guide.yaml version {cfg.get('version')} differs from package.json {pkg['version']}")
    home = GUIDE / "Home"
    artifacts = home / cfg.get("artifacts-path", "artifacts")
    print(f"Building {GUIDE.relative_to(ROOT)}")
    build_artifacts(artifacts)
    sync_tocs(home, artifacts)
    build_ig_resource(cfg, pkg, variables, home)
    add_page_toc.main()
    print("Done.")


if __name__ == "__main__":
    main()
