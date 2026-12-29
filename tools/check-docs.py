#!/usr/bin/env python3
"""Check repository documentation using tracked file metadata."""

from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import unicodedata
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
import yaml


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = MarkdownIt("commonmark").enable("table")
INVENTORY_ROW = re.compile(r"^\| `([^`]+)` \|", re.MULTILINE)


def read(path):
    source = ROOT / path
    if not source.resolve().is_relative_to(ROOT) or source.is_symlink():
        raise ValueError(f"{path}: expected a regular file inside the repository")
    return source.read_text(encoding="utf-8")


class HtmlReferences(HTMLParser):
    def __init__(self):
        super().__init__()
        self.anchors = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.anchors.add(values["id"])
        if tag == "a" and values.get("name"):
            self.anchors.add(values["name"])
        for attr in ("href", "src"):
            if values.get(attr):
                self.links.append(values[attr])


def inspect_markdown(text):
    tokens = MARKDOWN.parse(text)
    heading_anchors = set()
    html = HtmlReferences()
    links = []
    for index, token in enumerate(tokens):
        if token.type == "heading_open":
            title = "".join(
                child.content
                for child in tokens[index + 1].children
                if child.type in {"text", "code_inline", "image"}
            )
            base = "".join(
                char for char in title.lower()
                if char.isalnum() or unicodedata.category(char).startswith("M") or char in " _-"
            ).replace(" ", "-")
            anchor = base
            suffix = 1
            while anchor in heading_anchors:
                anchor = f"{base}-{suffix}"
                suffix += 1
            heading_anchors.add(anchor)

        line = 1 if token.map is None else token.map[0] + 1
        for child in token.children or [token]:
            if child.type in {"html_inline", "html_block"}:
                previous_count = len(html.links)
                html.feed(child.content)
                links.extend((line, target) for target in html.links[previous_count:])
            elif child.type == "link_open":
                links.append((line, child.attrGet("href")))
            elif child.type == "image":
                links.append((line, child.attrGet("src")))
    return heading_anchors | html.anchors, links


def check_links():
    git_paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    files = set(git_paths.decode("utf-8").split("\0")) - {""}
    directories = {str(parent) for path in files for parent in PurePosixPath(path).parents}
    documents = {
        path: inspect_markdown(read(path))
        for path in sorted(files)
        if path.lower().endswith(".md")
    }
    for path, (_, links) in documents.items():
        for line, target in links:
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            local_path = unquote(parsed.path)
            resolved = path
            if local_path:
                resolved = posixpath.normpath(
                    local_path.lstrip("/") if local_path.startswith("/")
                    else posixpath.join(posixpath.dirname(path), local_path)
                )
            if resolved not in files and resolved not in directories:
                yield f"{path}:{line}: local link target not tracked: {target}"
            elif parsed.fragment and resolved in documents:
                if unquote(parsed.fragment) not in documents[resolved][0]:
                    yield f"{path}:{line}: Markdown anchor not found: {target}"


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
    print("Local documentation links and anchors, artifact inventory, and issue form passed.")
