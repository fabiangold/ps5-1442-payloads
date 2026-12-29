#!/usr/bin/env python3
"""Check repository documentation using tracked file metadata."""

from collections import Counter
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
DOCS = (
    "README.md",
    "SOURCE-NOTES.md",
    "CHANGELOG.md",
    "docs/CONFIRMED-14.42.md",
)
MARKDOWN_LINK = re.compile(r"\]\(<?([^\s)>]+)>?")
INVENTORY_ROW = re.compile(r"^\| `([^`]+)` \|", re.MULTILINE)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def check_links():
    git_paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    files = set(git_paths.decode("utf-8").split("\0"))
    directories = {str(parent) for path in files for parent in PurePosixPath(path).parents}
    for path in DOCS:
        in_code_block = False
        for line_number, line in enumerate(read(path).splitlines(), start=1):
            if line.lstrip().startswith(("```", "~~~")):
                in_code_block = not in_code_block
                continue
            if in_code_block:
                continue
            for target in MARKDOWN_LINK.findall(line):
                link = urlsplit(target)
                if link.scheme or link.netloc or not link.path:
                    continue
                resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(link.path)))
                if resolved not in files and resolved not in directories:
                    yield f"{path}:{line_number}: local link target not tracked: {target}"


def check_inventory():
    rows = Counter(INVENTORY_ROW.findall(read("SOURCE-NOTES.md")))
    catalog = Counter(item["filename"] for item in json.loads(read("payloads.json"))["payloads"])
    for filename, count in sorted(rows.items()):
        if count > 1:
            yield f"SOURCE-NOTES.md: duplicate artifact: {filename}"
    for filename, count in sorted(catalog.items()):
        if count > 1:
            yield f"payloads.json: duplicate artifact: {filename}"
    for filename in sorted(catalog.keys() - rows.keys()):
        yield f"SOURCE-NOTES.md: missing artifact: {filename}"
    for filename in sorted(rows.keys() - catalog.keys()):
        yield f"SOURCE-NOTES.md: artifact absent from payloads.json: {filename}"


def check_issue_form():
    path = ".github/ISSUE_TEMPLATE/bug_report.yml"
    form = yaml.safe_load(read(path))
    if not isinstance(form, dict) or not isinstance(form.get("body"), list):
        yield f"{path}: expected an issue form with a body list"
        return
    if not form.get("name") or not form.get("description"):
        yield f"{path}: name and description are required"
    fields = {}
    for field in form["body"]:
        if not isinstance(field, dict) or not field.get("id"):
            yield f"{path}: expected an ID for each form field"
            continue
        field_id = field["id"]
        if field_id in fields:
            yield f"{path}: duplicate field ID: {field_id}"
        fields[field_id] = field
    for field_id in ("category", "reference", "file", "description"):
        field = fields.get(field_id, {})
        if field.get("validations", {}).get("required") is not True:
            yield f"{path}: expected required field: {field_id}"


if __name__ == "__main__":
    errors = [*check_links(), *check_inventory(), *check_issue_form()]
    if errors:
        raise SystemExit("\n".join(errors))
    print("Local documentation links, artifact inventory, and issue form passed.")
