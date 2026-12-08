#!/usr/bin/env python3
"""Set, check or print the release version of the IG. package.json holds the version.

  python scripts/set_version.py 5.1.0   set the version and today's date everywhere,
                                        turn the change log's Unreleased section into
                                        5.1.0 and rebuild the guide (needs PyYAML)
  python scripts/set_version.py --check check that everything matches package.json
                                        (standard library only, so CI can run it as is)
  python scripts/set_version.py --notes print the change log section of that version,
                                        for the GitHub release notes

"Everywhere" is: package.json, guide.yaml, version and date of every resource in input/
that has a version, ImplementationGuide.json (via build_ig.py), and the
'<package> <version>' and '"<package>": "<version>"' snippets on the hand-written pages.
"""
import datetime
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "package.json"
GUIDE = next((ROOT / "guides").glob("*/guide.yaml")).parent
CHANGE_LOG = GUIDE / "Home" / "change-log.page.md"
UNRELEASED = "### Unreleased"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def resources():
    return [p for folder in ("resources", "examples") for p in sorted((ROOT / "input" / folder).glob("*.json"))
            if "version" in read_json(p)]


def pages():
    """Hand-written pages: everything under Home except the generated artifacts folder."""
    return [p for p in (GUIDE / "Home").rglob("*.page.md") if "artifacts" not in p.relative_to(GUIDE).parts]


def snippet_pattern(name):
    """'acme.hypertension.r4 1.0.0' and '"acme.hypertension.r4": "1.0.0"'; group 1 is the version."""
    n = re.escape(name)
    return re.compile(rf'(?:(?<=\b{n} )|(?<="{n}": "))(\d+\.\d+\.\d+[\w.-]*)')


def section(version):
    """The change log section of a version, without its heading."""
    text = CHANGE_LOG.read_text(encoding="utf-8")
    m = re.search(rf"^### {re.escape(version)}\b.*?\n(.*?)(?=^### |\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else None


def set_version(version):
    import build_ig  # imported here: it needs PyYAML, --check and --notes do not

    today = datetime.date.today().isoformat()
    pkg = read_json(PACKAGE)
    pkg["version"] = version
    write_json(PACKAGE, pkg)

    guide_yaml = GUIDE / "guide.yaml"
    guide_yaml.write_text(re.sub(r"(?m)^version:.*$", f"version: {version}",
                                 guide_yaml.read_text(encoding="utf-8")), encoding="utf-8")

    for path in resources():
        res = read_json(path)
        res["version"] = version
        if "date" in res:
            res["date"] = today
        write_json(path, res)

    pattern = snippet_pattern(pkg["name"])
    for path in pages():
        text = path.read_text(encoding="utf-8")
        new = pattern.sub(version, text)
        if path == CHANGE_LOG:
            new = new.replace(UNRELEASED, f"### {version} ({today})", 1)
        if new != text:
            path.write_text(new, encoding="utf-8")
            print(f"Updated {path.relative_to(ROOT)}")

    build_ig.main()
    print(f"Version set to {version}. Run --check, then the QC build.")


def check():
    version = read_json(PACKAGE)["version"]
    name = read_json(PACKAGE)["name"]
    problems = []
    guide_version = re.search(r"(?m)^version:\s*(\S+)", (GUIDE / "guide.yaml").read_text(encoding="utf-8"))
    if not guide_version or guide_version.group(1) != version:
        problems.append(f"guide.yaml version is {guide_version and guide_version.group(1)}")
    ig = read_json(GUIDE / "ImplementationGuide.json")
    if ig.get("version") != version:
        problems.append(f"ImplementationGuide.json version is {ig.get('version')}; run scripts/build_ig.py")
    for path in resources():
        if read_json(path)["version"] != version:
            problems.append(f"{path.relative_to(ROOT)} version is {read_json(path)['version']}")
    pattern = snippet_pattern(name)
    for path in pages():
        for found in set(pattern.findall(path.read_text(encoding="utf-8"))) - {version}:
            problems.append(f"{path.relative_to(ROOT)} mentions {name} {found}")
    log = CHANGE_LOG.read_text(encoding="utf-8")
    if UNRELEASED in log:
        problems.append("the change log still has an Unreleased section")
    if not section(version):
        problems.append(f"the change log has no section for {version}")

    for p in problems:
        print(f"ERROR: {p}")
    print(f"{len(problems)} problem(s) for version {version}." if problems else f"All versions are {version}.")
    return 1 if problems else 0


def main():
    args = sys.argv[1:]
    if args == ["--check"]:
        sys.exit(check())
    if args == ["--notes"]:
        notes = section(read_json(PACKAGE)["version"])
        if not notes:
            sys.exit("No change log section for this version.")
        print(notes)
        return
    if len(args) == 1 and re.fullmatch(r"\d+\.\d+\.\d+(-[\w.]+)?", args[0]):
        return set_version(args[0])
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
