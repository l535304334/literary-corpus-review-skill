"""Check release sources and build or verify the deterministic Skill ZIP."""

import argparse
import csv
import io
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import yaml


ROOT = Path(__file__).resolve().parents[1]
NAME = "literary-corpus-review"
CORE_FILES = ("SKILL.md", "LICENSE", "agents/openai.yaml")
CORE_DIRS = ("references", "assets")
# Release members are deliberately explicit. New resources need review and a
# conscious allowlist update; never package scratch notes, backups or binaries.
CORE_RESOURCES = (
    "references/evidence-management.md",
    "references/presentation-workflow.md",
    "references/quality-gates.md",
    "references/report-generation.md",
    "references/research-protocol.md",
    "references/visualization-guide.md",
    "assets/templates/report.md",
    "assets/templates/storyboard.md",
)
SECRET_OR_PRIVATE_PATH = re.compile(
    r"(?i)gh[pousr]_[a-z0-9]{20,}|github_pat_[a-z0-9_]{20,}|"
    r"sk-(?:proj-)?[a-z0-9_-]{20,}|-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----|"
    r"[a-z]:[/\\]+users[/\\]+[^/\\\s]+"
)


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def distribution():
    files = [ROOT / name for name in (*CORE_FILES, *CORE_RESOURCES)]
    discovered = set()
    for folder in CORE_DIRS:
        directory = ROOT / folder
        require(directory.is_dir() and not directory.is_symlink(), f"Missing or linked core directory: {folder}")
        discovered.update(p.relative_to(ROOT).as_posix() for p in directory.rglob("*")
                          if p.is_file() or p.is_symlink())
    require(discovered == set(CORE_RESOURCES), "Core resources differ from reviewed release allowlist")
    result = {}
    for p in sorted(files):
        require(p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(ROOT.resolve()),
                "Missing or linked core file")
        data = p.read_bytes()
        require(not SECRET_OR_PRIVATE_PATH.search(data.decode("utf-8-sig")),
                f"Sensitive pattern in packaged file: {p.name}")
        result[f"{NAME}/{p.relative_to(ROOT).as_posix()}"] = data
    return result


def check_metadata():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.+?)\n---\n", skill, re.DOTALL)
    require(match, "Missing front matter")
    meta = yaml.safe_load(match[1])
    require(meta.get("name") == NAME, "Incorrect skill name")
    require(isinstance(meta.get("description"), str) and 0 < len(meta["description"]) <= 1024,
            "Incorrect description")
    require(meta.get("license") == "MIT" and meta.get("metadata", {}).get("version") == "2.0.0",
            "Incorrect license or version")
    agent = yaml.safe_load((ROOT / "agents/openai.yaml").read_text(encoding="utf-8"))
    require(set(agent) == {"interface", "policy"}, "Unexpected Codex metadata keys")
    interface = agent["interface"]
    require(set(interface) == {"display_name", "short_description", "default_prompt"}
            and all(isinstance(value, str) and value for value in interface.values()),
            "Incorrect interface")
    require(25 <= len(interface["short_description"]) <= 64, "Incorrect UI description length")
    require(f"${NAME}" in interface["default_prompt"], "Default prompt omits explicit invocation")
    require(agent["policy"] == {"allow_implicit_invocation": True}, "Unexpected invocation policy")
    for doc in (ROOT / "references").glob("*.md"):
        require(f"(references/{doc.name})" in skill, f"Unrouted reference {doc.name}")


def check_links_and_text():
    text_suffixes = {".md", ".txt", ".csv", ".svg", ".json", ".yml", ".yaml"}
    folders = ("agents", "assets", "references", "examples", "evals", ".github")
    paths = list(ROOT.glob("*.md"))
    for folder in folders:
        paths.extend(p for p in (ROOT / folder).rglob("*") if p.suffix in text_suffixes)
    for path in paths:
        require(path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(ROOT.resolve()),
                f"Linked or outside-project text file: {path.name}")
        content = path.read_text(encoding="utf-8-sig")
        require(not SECRET_OR_PRIVATE_PATH.search(content), f"Sensitive pattern in {path.name}")
        if path.suffix == ".md":
            for target in re.findall(r"\]\(([^\s)]+)\)", content):
                url = urlsplit(target)
                if url.scheme or not url.path:
                    continue
                resolved = (path.parent / unquote(url.path)).resolve()
                require(resolved.is_relative_to(ROOT) and resolved.exists(),
                        f"Broken local link in {path.name}: {target}")


def check_sample_quotes():
    evidence = ROOT / "examples/demo/evidence.csv"
    require(evidence.is_file(), "Missing public sample evidence")
    seen = set()
    with evidence.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            locator = row["file"]
            require(re.fullmatch(r"corpus/[A-Za-z0-9][A-Za-z0-9._-]*[.]txt", locator),
                    f"Invalid corpus locator: {row['id']}")
            source = ROOT / "examples" / locator
            require(source.is_file() and not source.is_symlink()
                    and source.resolve().is_relative_to((ROOT / "examples/corpus").resolve())
                    and source.resolve().is_relative_to(ROOT.resolve()),
                    f"Missing or linked corpus source: {row['id']}")
            lines = source.read_text(encoding="utf-8-sig").splitlines()
            line = int(row["line"])
            require(row["id"] and row["id"] == row["id"].strip() and row["id"] not in seen,
                    f"Blank or duplicate evidence ID: {row['id']}")
            require(row["quote"].strip() and 1 <= line <= len(lines) and row["quote"] in lines[line - 1],
                    f"Unverified quote: {row['id']}")
            seen.add(row["id"])
    require(seen, "Empty evidence index")
    print(f"Verified {len(seen)} exact sample quotes")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--package", type=Path, help="Create a new ZIP at this path")
    options.add_argument("--verify-zip", type=Path, help="Compare a ZIP with the core source bytes")
    parser.add_argument("--installed", type=Path, help="Compare a user-scope installation with source")
    args = parser.parse_args()
    files = distribution()
    check_metadata()
    check_links_and_text()
    check_sample_quotes()
    if args.installed:
        require(args.installed.name == NAME, "Incorrect installation directory name")
        installed_paths = {p.relative_to(args.installed).as_posix()
                           for p in args.installed.rglob("*") if p.is_file()}
        require(installed_paths == {k.split("/", 1)[1] for k in files}, "Installed files differ")
        for name, data in files.items():
            require((args.installed / name.split("/", 1)[1]).read_bytes() == data, f"Mismatch: {name}")

    buffer = io.BytesIO()
    with ZipFile(buffer, "w") as archive:
        for name, data in files.items():
            archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
    if args.package:
        with args.package.open("xb") as stream:
            stream.write(buffer.getvalue())
    archive_path = args.verify_zip or buffer
    with ZipFile(archive_path) as archive:
        require(archive.testzip() is None, "ZIP checksum mismatch")
        require(archive.namelist() == list(files), "Unexpected ZIP members or order")
        require(all(archive.read(name) == data for name, data in files.items()), "ZIP differs from source")
    print(f"Static checks passed; {len(files)} core ZIP entries verified")


if __name__ == "__main__":
    main()
