#!/usr/bin/env python3
"""Draw a PlantUML diagram of how the IG's FHIR profiles reference each other.

Reads every non-logical StructureDefinition in input/resources/ and draws an
arrow for each Reference element whose targetProfile is another profile of
this IG (references to plain base resources are left out to keep it readable).

build_ig.py calls main() with the generated Profiles overview page; the diagram goes
between its PROFILE-DIAGRAM markers (or is appended when they are missing).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESOURCES = ROOT / "input" / "resources"

START = "<!-- PROFILE-DIAGRAM:START -->"
END = "<!-- PROFILE-DIAGRAM:END -->"


def load_profiles():
    profiles = []
    for path in sorted(RESOURCES.glob("StructureDefinition-*.json")):
        sd = json.loads(path.read_text(encoding="utf-8"))
        if sd.get("kind") == "resource" and sd.get("derivation", "constraint") == "constraint":
            profiles.append(sd)
    return profiles


def build_diagram(profiles):
    by_url = {sd["url"]: sd for sd in profiles}
    links = {}  # (source id, target id) -> element names, in order
    for sd in profiles:
        for el in sd.get("differential", {}).get("element", []):
            element = el["path"].split(".", 1)[1] if "." in el["path"] else el["path"]
            for t in el.get("type", []):
                for target in t.get("targetProfile", []):
                    if target in by_url:
                        names = links.setdefault((sd["id"], by_url[target]["id"]), [])
                        if element not in names:
                            names.append(element)

    lines = [
        "@startuml",
        "!theme plain",
        "skinparam backgroundColor transparent",
        "skinparam classAttributeIconSize 0",
        "hide empty members",
        "hide circle",
        "",
    ]
    for sd in profiles:
        lines.append(f'class "{sd.get("title") or sd["name"]}" as {alias(sd["id"])} <<{sd["type"]}>>')
    lines.append("")
    for (src, dst), names in links.items():
        label = "\\n".join(names)  # PlantUML line break between element names
        lines.append(f"{alias(src)} --> {alias(dst)} : {label}")
    lines.append("@enduml")
    return "\n".join(lines)


def alias(profile_id):
    return profile_id.replace("-", "_")


def main(page):
    block = f"{START}\n<plantuml>\n{build_diagram(load_profiles())}\n</plantuml>\n{END}"
    text = page.read_text(encoding="utf-8")
    if START in text:
        text = text[:text.index(START)] + block + text[text.index(END) + len(END):]
    else:
        text = text.rstrip() + "\n\n### Profile relationships\n\n" + block + "\n"
    page.write_text(text, encoding="utf-8")
