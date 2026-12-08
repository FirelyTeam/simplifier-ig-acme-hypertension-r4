#!/usr/bin/env python3
"""Draw a Mermaid class diagram of the IG's FHIR profiles and how the examples connect them.

Each profile (non-logical StructureDefinition in input/resources/) is a box listing the
elements of its differential with their cardinality. The arrows come from the examples
(input/examples/): every reference in an example is an arrow from the example's profile
to the profile of the example it points to, labelled with the element. A reference to
something that is not an example of this IG points to a grey box for its resource type.
Cardinalities the differential leaves open come from FHIR R4 core in the package cache
(~/.fhir/packages); without it they show as '?'.

build_ig.py calls main() with the pages to draw on; the diagram goes between their
PROFILE-DIAGRAM markers (or is appended when they are missing).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESOURCES = ROOT / "input" / "resources"
EXAMPLES = ROOT / "input" / "examples"
CORE = Path.home() / ".fhir" / "packages" / "hl7.fhir.r4.core#4.0.1" / "package"

START = "<!-- PROFILE-DIAGRAM:START -->"
END = "<!-- PROFILE-DIAGRAM:END -->"

# ACME house palette, see styles/custom/style.css. Single braces only: {{ is Simplifier's placeholder syntax.
THEME = ('%%{init: { "theme": "base", "themeVariables": { "fontFamily": "Roboto, Arial, sans-serif", '
         '"fontSize": "14px", "primaryColor": "#EAF5FA", "primaryBorderColor": "#205069", '
         '"primaryTextColor": "#205069", "lineColor": "#205069", "edgeLabelBackground": "#FFFFFF" } } }%%')


def read_all(folder):
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(folder.glob("*.json"))]


def load_profiles():
    return [sd for sd in read_all(RESOURCES) if sd.get("resourceType") == "StructureDefinition"
            and sd.get("kind") == "resource" and sd.get("derivation") == "constraint"]


def core_elements(type_name, cache={}):
    """path -> snapshot element of a core resource or datatype, empty without the package cache."""
    if type_name not in cache:
        path = CORE / f"StructureDefinition-{type_name}.json"
        cache[type_name] = ({e["path"]: e for e in json.loads(path.read_text(encoding="utf-8"))["snapshot"]["element"]}
                            if path.is_file() else {})
    return cache[type_name]


def base_element(path):
    """Core element for a path, following one datatype hop (Patient.identifier.system -> Identifier.system)."""
    parts = path.split(".")
    elements = core_elements(parts[0])
    if path in elements:
        return elements[path]
    for i in range(len(parts) - 1, 0, -1):
        types = elements.get(".".join(parts[:i]), {}).get("type", [])
        if len(types) == 1:
            return core_elements(types[0]["code"]).get(".".join([types[0]["code"], *parts[i:]]), {})
    return {}


def cardinality(el):
    base = base_element(el["path"])
    base_min = 0 if "sliceName" in el else base.get("min", "?")  # a new slice starts from 0 within its element
    return f'{el.get("min", base_min)}..{el.get("max", base.get("max", "?"))}'


def references(node, path=""):
    """(element path, 'Type/id') for every literal reference in an example."""
    if isinstance(node, list):
        for item in node:
            yield from references(item, path)
    elif isinstance(node, dict):
        if isinstance(node.get("reference"), str):
            yield path, node["reference"]
        for key, value in node.items():
            yield from references(value, f"{path}.{key}" if path else key)


def build_diagram(profiles, examples):
    alias = {sd["url"]: sd["id"].replace("-", "_") for sd in profiles}
    by_url = {sd["url"]: sd for sd in profiles}
    example_profile = {f'{ex["resourceType"]}/{ex["id"]}': next(iter(ex.get("meta", {}).get("profile", [])), None)
                       for ex in examples}

    lines = [THEME, "classDiagram", "direction LR"]
    for sd in profiles:
        lines.append(f'class {alias[sd["url"]]}["{sd.get("title") or sd["name"]}"] {{')
        for el in sd.get("differential", {}).get("element", []):
            # only elements the profile constrains: not those that are only there for a mapping or obligation
            if "." in el["id"] and set(el) - {"id", "path", "extension", "mapping", "sliceName"}:
                types = ", ".join(t["code"] for t in el.get("type", []))
                member = f'{el["id"].split(".", 1)[1]} {cardinality(el)}{" " + types if types else ""}'
                # A trailing * marks an abstract member in Mermaid (italic, * dropped): write it as entity code #42;
                lines.append("  " + member.replace("*", "#42;"))
        lines.append("}")

    edges, externals = {}, set()  # edges: a dict keeps the first-seen order without duplicates
    for ex in examples:
        profile = by_url.get(example_profile[f'{ex["resourceType"]}/{ex["id"]}'])
        if not profile:
            continue
        for element, ref in references({k: v for k, v in ex.items() if k != "meta"}):
            dst = alias.get(example_profile.get(ref))
            if not dst:
                dst = ref.split("/")[-2] if "/" in ref else "Resource"
                externals.add(dst)
            path = f'{ex["resourceType"]}.{element}'
            el = next((e for e in profile["differential"]["element"] if e["id"] == path), {"path": path})
            edges.setdefault(f'{alias[profile["url"]]} --> "{cardinality(el)}" {dst} : {element}', None)
    for name in sorted(externals):
        lines.append(f'class {name}["{name} (FHIR R4)"]')
    lines += edges
    if externals:
        lines.append("classDef base fill:#F3F5F6,stroke:#98B4C0,color:#555")
        lines += [f'cssClass "{name}" base' for name in sorted(externals)]
    return "\n".join(lines)


def main(*pages):
    block = f"{START}\n<mermaid>\n{build_diagram(load_profiles(), read_all(EXAMPLES))}\n</mermaid>\n{END}"
    for page in pages:
        text = page.read_text(encoding="utf-8")
        if START in text:
            text = text[:text.index(START)] + block + text[text.index(END) + len(END):]
        else:
            text = text.rstrip() + "\n\n### Profile relationships\n\n" + block + "\n"
        page.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    print(build_diagram(load_profiles(), read_all(EXAMPLES)))
