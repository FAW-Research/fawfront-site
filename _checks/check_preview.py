"""Check offline PDF reading links and compare bundled downloads with a site build."""
import argparse
import base64
from collections import defaultdict
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote
import pymupdf


class Snapshot(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.route = "/"
        self.pages = defaultdict(list)
        self.images = defaultdict(int)
        self.links = defaultdict(list)
        self.manifest = []
        self.in_manifest = False
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "template":
            self.route = a.get("data-route", "/")
        elif tag == "a":
            self.links[self.route].append(a)
        elif tag == "section" and a.get("class") == "pdf-page":
            self.pages[self.route].append(a)
        elif tag == "img" and a.get("src", "").startswith("data:image/webp;"):
            self.images[self.route] += 1
        elif tag == "script" and a.get("id") == "preview-files":
            self.in_manifest = True

    def handle_endtag(self, tag):
        if tag == "template":
            self.route = "/"
        elif tag == "script":
            self.in_manifest = False

    def handle_data(self, data):
        if self.in_manifest:
            self.manifest.append(data)


def check(build, preview):
    snapshot = Snapshot(preview.read_text(encoding="utf-8"))
    files = json.loads("".join(snapshot.manifest))
    for path, file in files.items():
        original = (build / unquote(path).lstrip("/")).read_bytes()
        if base64.b64decode(file["bytes"], validate=True) != original:
            raise ValueError(f"Download differs from the original: {path}")
    for origin, links in snapshot.links.items():
        for link in links:
            if "data-pdf-title" not in link:
                continue
            href = link.get("href", "")
            if href.startswith(("http://", "https://")):
                continue
            destination = href.removeprefix("#").split("#", 1)[0]
            if destination not in snapshot.pages or link.get("target", "_self") != "_self":
                raise ValueError(f"{origin} cannot open its PDF reader in the same tab: {href}")
    for route, pages in snapshot.pages.items():
        source, = {a["data-preview-file"] for a in snapshot.links[route] if "download" in a}
        with pymupdf.open(build / unquote(source).lstrip("/")) as pdf:
            expected = [f"pdf-page-{i + 1}" for i in range(len(pdf))]
        if [p.get("id") for p in pages] != expected or snapshot.images[route] != len(expected):
            raise ValueError(f"{route} is missing pages from {source}")
        if [p.get("id") for p in pages if "hidden" not in p] != [expected[0]]:
            raise ValueError(f"{route} does not start on the first page")
        if not any(a.get("class") == "pdf-return" and a.get("href", "").startswith("#/") for a in snapshot.links[route]):
            raise ValueError(f"{route} has no return link")
    print(f"Verified {len(snapshot.pages)} offline PDF reader(s) and {len(files)} original download(s).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path)
    parser.add_argument("preview", type=Path)
    args = parser.parse_args()
    check(args.build, args.preview)
