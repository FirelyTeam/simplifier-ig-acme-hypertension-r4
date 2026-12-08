#!/usr/bin/env python3
"""Write a table of requirements per actor: logical model element, FHIR element, obligations.

Reads the actors (ActorDefinitions as Basic, see input/fsh/actors.fsh), the profiles in
input/resources/ with their obligation extensions and their mappings to the logical models,
and the logical models (fsh-generated/resources/). Per actor, every profiled element with an
obligation for that actor is a row: the logical model element it maps from (none when the
element is not in a logical model), the FHIR element and what the actor must do with it.

build_ig.py calls main() with the pages to write on; the tables go between their
ACTOR-REQUIREMENTS markers (or are appended when they are missing).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = [ROOT / "input" / "resources", ROOT / "fsh-generated" / "resources"]
OBLIGATION = "http://hl7.org/fhir/StructureDefinition/obligation"
ACTOR_EXT = "http://hl7.org/fhir/5.0/StructureDefinition/extension-ActorDefinition."
# Readable obligation codes ('SHALL:handle' -> 'SHALL correctly handle'); without the package cache the code is shown
CODES = Path.home() / ".fhir" / "packages" / "hl7.fhir.uv.extensions.r4#5.4.0" / "package" / "CodeSystem-obligation.json"
START, END = "<!-- ACTOR-REQUIREMENTS:START -->", "<!-- ACTOR-REQUIREMENTS:END -->"


def read_all():
    return [json.loads(p.read_text(encoding="utf-8")) for folder in FOLDERS for p in sorted(folder.glob("*.json"))]


def code_displays():
    if not CODES.is_file():
        return {}
    out = {}
    stack = json.loads(CODES.read_text(encoding="utf-8"))["concept"]
    while stack:
        c = stack.pop()
        out[c["code"]] = c.get("display", c["code"])
        stack += c.get("concept", [])
    return out


def ext(res, name):
    return next((e.get(k) for e in res.get("extension", []) + res.get("modifierExtension", [])
                 if e["url"] == ACTOR_EXT + name for k in e if k.startswith("value")), None)


def tables(resources):
    actors = sorted((r for r in resources if r["resourceType"] == "Basic"
                     and any(c.get("code") == "ActorDefinition" for c in r.get("code", {}).get("coding", []))),
                    key=lambda a: ext(a, "title") or a["id"])
    sds = [r for r in resources if r["resourceType"] == "StructureDefinition"]
    profiles = sorted((sd for sd in sds if sd.get("derivation") == "constraint" and sd.get("kind") == "resource"),
                      key=lambda sd: sd.get("title") or sd["name"])
    models = sorted((sd for sd in sds if sd.get("kind") == "logical"), key=lambda sd: sd.get("title") or sd["name"])
    model_ids = {sd["id"] for sd in models}
    displays = code_displays()

    out = []
    for actor in actors:
        mapped, unmapped = {}, []  # logical model element id -> [(fhir, needs)]; cells without a logical model
        for sd in profiles:
            for el in sd["differential"]["element"]:
                codes = [c["valueCode"] for o in el.get("extension", []) if o["url"] == OBLIGATION
                         if any(a.get("valueCanonical") == ext(actor, "url") for a in o["extension"] if a["url"] == "actor")
                         for c in o["extension"] if c["url"] == "code"]
                if not codes:
                    continue
                cell = (f'{{{{pagelink:structuredefinition-{sd["id"]}, text:{el["id"]}}}}}',
                        "<br/>".join(displays.get(c, c) for c in codes))
                maps = [m["map"] for m in el.get("mapping", []) if m["identity"] in model_ids]
                for m in maps:
                    mapped.setdefault(m, []).append(cell)
                if not maps:
                    unmapped.append(cell)

        rows = []
        for lm in models:
            elements = lm["differential"]["element"]
            # the mapped elements and their ancestors, so the tree has no gaps
            shown = {".".join(e["id"].split(".")[:n]) for e in elements if e["id"] in mapped
                     for n in range(1, e["id"].count(".") + 2)}
            for e in elements:
                if e["id"] not in shown:
                    continue
                depth = e["id"].count(".")
                if depth == 0:
                    name = f'**{{{{pagelink:logical-{lm["id"]}, text:{e["id"]}}}}}**'
                else:  # indented by depth; the description shows on hover
                    tip = e.get("short", "").replace('"', "&quot;")
                    name = "&emsp;" * depth + f'<span title="{tip}">{e["id"].rsplit(".", 1)[-1]}</span>'
                cells = mapped.get(e["id"]) or [("", "")]
                rows += [f"| {name if i == 0 else ''} | {fhir} | {needs} |" for i, (fhir, needs) in enumerate(cells)]
        if unmapped:  # profiled, but not in a logical model
            rows += ["| *Not in a logical model* | | |"] + [f"| | {fhir} | {needs} |" for fhir, needs in unmapped]

        cap = (ext(actor, "capabilities") or "").rstrip("/").rsplit("/", 1)[-1]
        out += [f"### {ext(actor, 'title') or actor['id']}", "",
                f"{ext(actor, 'description') or ''} See the {{{{pagelink:actordefinition-{actor['id']}, text:ActorDefinition}}}}"
                + (f" and the {{{{pagelink:capabilitystatement-{cap}, text:CapabilityStatement}}}}." if cap else "."), "",
                "| Logical model element | FHIR element | Requirements |", "|---|---|---|", *rows, ""]
    return "\n".join(out).rstrip()


def main(*pages):
    block = f"{START}\n{tables(read_all())}\n{END}"
    for page in pages:
        text = page.read_text(encoding="utf-8")
        if START in text and END in text:
            text = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
        else:
            text = text.rstrip() + "\n\n" + block + "\n"
        page.write_text(text, encoding="utf-8")
        print(f"  actor requirements -> {page.relative_to(ROOT)}")


if __name__ == "__main__":
    main(*(Path(p) for p in sys.argv[1:]))
