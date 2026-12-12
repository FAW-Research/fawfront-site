"""Check a locally built FAWfront site. Uses only the Python standard library."""
import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = Counter()
        self.references = []
        self.links = []
        self.pdf_views = []
        self.external = []
        self.open_link = None
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids[attrs["id"]] += 1
        for field in ("href", "src"):
            if field in attrs:
                self.references.append((tag, attrs[field] or ""))
        if tag == "a" and attrs.get("href"):
            self.links.append((attrs["href"], (attrs.get("class") or "").split()))
            if "data-pdf-title" in attrs:
                self.pdf_views.append(attrs)
            if attrs["href"].startswith(("http://", "https://")):
                self.open_link = dict(attrs, text="")
                self.external.append(self.open_link)

    def handle_data(self, data):
        if self.open_link is not None:
            self.open_link["text"] += data

    def handle_endtag(self, tag):
        if tag == "a":
            self.open_link = None


def check(root, base):
    pages = {p: Page(p) for p in root.rglob("*.html")}
    errors = []

    def require(condition, message):
        if not condition:
            errors.append(message)

    for path, page in pages.items():
        route = "/" + path.relative_to(root).as_posix()
        location = base + route
        for view in page.pdf_views:
            require("download" not in view and view.get("target") == "_blank" and "new tab" in view.get("aria-label", ""),
                    f"{route} should open the PDF in a new tab and say so: {view['href']}")
        for link in page.external:
            name = link.get("aria-label") or link["text"]
            require(link.get("target") == "_blank" and "noopener" in link.get("rel", "") and "new tab" in name,
                    f"{route} should open this outside link in a new tab and say so: {link['href']}")
        for anchor, count in page.ids.items():
            require(count == 1, f"{route} has duplicate id {anchor}")
        for tag, reference in page.references:
            if not reference:
                errors.append(f"{route} has an empty {tag} link or source")
                continue
            parsed = urlsplit(urljoin(location, reference))
            if parsed.scheme or parsed.netloc:
                continue
            name = unquote(parsed.path)
            if base and name != base and not name.startswith(base + "/"):
                errors.append(f"{route} links outside the project path: {reference}")
                continue
            target = root / name[len(base):].lstrip("/")
            if target.is_dir():
                target = target / "index.html"
            if not target.is_file():
                errors.append(f"{route} cannot find {reference}")
            elif target.suffix.lower() == ".pdf":
                with target.open("rb") as document:
                    require(b"%PDF-" in document.read(1024), f"{route} links to an invalid PDF: {reference}")
            elif parsed.fragment and target in pages:
                require(unquote(parsed.fragment) in pages[target].ids,
                        f"{route} cannot find the target of {reference}")

    def core_page(route):
        path = root / route.strip("/") / "index.html"
        page = pages.get(path)
        require(page is not None, f"Missing core page {route}")
        return page

    def class_links(page, class_name):
        return [url for url, classes in page.links if class_name in classes]

    home = core_page("/")
    if home:
        routes = [base + route for route in ("/external-researchers/", "/about/", "/staff/")]
        require(class_links(home, "route-link") == routes, "Check the three homepage grove links and their order")
        guides = [base + route for route in ("/choose-a-route/", "/pupils-and-families/")]
        require(class_links(home, "grove-guide") == guides, "Check the route chooser and family links")

    stages = ("part-1", "part-2", "part-3", "during-project", "project-closure")
    for route in ("/external-researchers/", "/staff/"):
        page = core_page(route)
        if page:
            urls = {url for url, _ in page.links}
            for stage in stages:
                require(stage in page.ids and "#" + stage in urls, f"{route} cannot select {stage}")
            for anchor in ("project-email", "project-stages"):
                require(anchor in page.ids, f"{route} is missing {anchor}")

    charter = core_page("/charter/")
    if charter:
        expected = {base + "/charter/" + name + "/" for name in ("engage", "conduct", "reflect")}
        require(expected <= set(class_links(charter, "branch-choice")), "Check the three charter branches")

    hub = core_page("/guidance/")
    if hub:
        pages_needed = {base + "/guidance/school-documents/", base + "/guidance/research-evidence/"}
        require(pages_needed <= set(class_links(hub, "guide-tile")), "Check the two Guidance tiles")
    core_page("/guidance/school-documents/")
    guidance = core_page("/guidance/research-evidence/")
    if guidance:
        choices = set(class_links(guidance, "evidence-branch"))
        anchors = {"#educational-research", "#send-and-inclusion", "#professional-development", "#research-journals"}
        require(anchors <= choices and "research-evidence" in guidance.ids,
                "Check the research tree branches, journal notebook and return destination")

    family = core_page("/pupils-and-families/")
    if family:
        for anchor in ("for-pupils", "your-child", "suggest-a-question"):
            require(anchor in family.ids, f"The family page is missing {anchor}")
    work = core_page("/our-work/")
    if work:
        listed = {url for url, _ in work.links}
        for entry in (root / "our-work").rglob("index.html"):
            if entry.parent == root / "our-work":
                continue
            route = base + "/" + entry.parent.relative_to(root).as_posix() + "/"
            require(route in listed, f"Our work and impact has no section linking to {route}")
    for route in ("/privacy/", "/accessibility/", "/choose-a-route/"):
        core_page(route)
    return sorted(set(errors)), len(pages)


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("build", nargs="?", default="_site", help="directory containing the Jekyll build")
    args.add_argument("--baseurl", default="", help="the path passed to Jekyll, e.g. /fawfront-site")
    options = args.parse_args()
    root = Path(options.build).resolve()
    if not (root / "index.html").is_file():
        args.exit(2, f"No built site found in {root}. Build it with Jekyll first.\n")
    prefix = "/" + options.baseurl.strip("/") if options.baseurl.strip("/") else ""
    issues, count = check(root, prefix)
    if issues:
        args.exit(1, "\n".join(issues) + "\n")
    print(f"Checked {count} HTML pages, local links, assets, section targets and core navigation.")
