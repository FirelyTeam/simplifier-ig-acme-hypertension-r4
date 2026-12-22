#!/usr/bin/env python3
"""Compile the FHIR Mapping Language maps in input/maps/ and run each on its sample.

For every input/maps/<id>.map, with the HL7 Java validator:
  - compile it to input/resources/StructureMap-<id>.json. The R4 map syntax has no metadata,
    so the map's `/// key = "value"` lines (url, name, title, status, publisher, description)
    are set on the StructureMap by this script, and the FML as written becomes its narrative,
  - transform input/maps/<id>.json, a sample in the shape of the logical model the map reads,
    into the example input/examples/<ResourceType>-<id>-result.json. The QC of the build
    (fhir check) validates that example against the profiles it claims.

Run it after changing a map or a sample, then run the build. Needs Java 11 or later; downloads
the validator on the first run. Each validator call takes about a minute.

Usage: python scripts/build_maps.py
"""
import html
import json
import re
import subprocess
import sys
import tempfile
import urllib.request
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAPS = ROOT / "input" / "maps"
# The validator's own home, so it keeps its FHIR package cache apart from ~/.fhir/packages: it
# empties a package cache whose packages.ini it doesn't recognise, also the one Firely Terminal uses.
# Outside the repo, because fhir check reads every JSON file in it.
HOME = Path(tempfile.gettempdir()) / "fhir-java-validator"
_work = tempfile.TemporaryDirectory()  # intermediate files, out of reach of fhir check
WORK = Path(_work.name)
# ponytail: pinned. Validator 7.0.10 fails on R4 maps: it snapshots R4 core's Definition and Event
# patterns, which have none. Try a newer version when that is fixed.
VALIDATOR = "6.7.1"
JAR = HOME / f"validator_cli-{VALIDATOR}.jar"
HEADER = re.compile(r'^/// *(\w+) *= *"?(.*?)"? *$\n?', re.M)


def validator(output, *args):
    output.unlink(missing_ok=True)
    run = subprocess.run(["java", f"-Duser.home={HOME}", "-jar", str(JAR), *args, "-version", "4.0.1", "-output", str(output)],
                         capture_output=True, text=True, encoding="utf-8", errors="replace")
    if run.returncode or not output.is_file():
        sys.exit(f"Validator failed: {' '.join(args)}\n{run.stdout[-3000:]}{run.stderr[-3000:]}")
    return output.read_text(encoding="utf-8")


def compile_map(fml):
    """StructureMap JSON for the map, with its /// metadata and the FML as narrative."""
    text = fml.read_text(encoding="utf-8")
    meta = dict(HEADER.findall(text))
    r4 = WORK / fml.name  # the same map in R4 syntax: `map "url" = "name"` instead of the metadata
    r4.write_text(f'map "{meta["url"]}" = "{meta["name"]}"\n{HEADER.sub("", text)}', encoding="utf-8")
    compiled = json.loads(validator(WORK / f"{fml.stem}.compiled.json", "-compile", meta["url"], "-ig", str(r4)))
    div = f'<div xmlns="http://www.w3.org/1999/xhtml"><pre>{html.escape(text, quote=False)}</pre></div>'
    sm = {"resourceType": "StructureMap", "id": fml.stem, "text": {"status": "generated", "div": div}, **meta}
    sm.update({k: v for k, v in compiled.items() if k not in sm and k != "text"})
    return sm


def transform(sample, map_url, map_file):
    """The sample transformed by the map, with stable urn:uuids."""
    result = validator(WORK / f"{sample.stem}.result.json", str(sample), "-transform", map_url,
                       "-ig", str(map_file), "-ig", str(ROOT / "fsh-generated" / "resources"))
    # ponytail: uuid() in a map mints random ids; renumber them so a rerun doesn't change the example
    for n, old in enumerate(dict.fromkeys(re.findall(r"urn:uuid:([0-9a-f-]{36})", result))):
        result = result.replace(old, str(uuid.uuid5(uuid.NAMESPACE_URL, f"{map_url}/{n}")))
    return json.loads(result)


def write(path, resource):
    path.write_text(json.dumps(resource, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"  {path.relative_to(ROOT)}")


def main():
    HOME.mkdir(exist_ok=True)
    if not JAR.is_file():
        print(f"Downloading validator {VALIDATOR}")
        urllib.request.urlretrieve(
            f"https://github.com/hapifhir/org.hl7.fhir.core/releases/download/{VALIDATOR}/validator_cli.jar", JAR)
    for fml in sorted(MAPS.glob("*.map")):
        print(fml.relative_to(ROOT))
        sm = compile_map(fml)
        sm_file = ROOT / "input" / "resources" / f"StructureMap-{fml.stem}.json"
        write(sm_file, sm)
        result = transform(fml.with_suffix(".json"), sm["url"], sm_file)
        result = {"resourceType": result["resourceType"], "id": f"{fml.stem}-result", **result}
        write(ROOT / "input" / "examples" / f"{result['resourceType']}-{result['id']}.json", result)


if __name__ == "__main__":
    main()
