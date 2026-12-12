"""Build a single-file offline preview from a Jekyll build made with --baseurl ""."""
import argparse
from base64 import b64encode
from html import escape, unescape
from io import BytesIO
import json
import mimetypes
from pathlib import Path
import re
from urllib.parse import quote, unquote, urlsplit

HERE = Path(__file__).parent
MAIN = re.compile(r"<main\b[^>]*>.*?</main>", re.S)
ANCHOR = re.compile(r"<a\b[^>]*>")
HREF = re.compile(r'\shref="([^"]+)"')
DOCUMENT_TYPES = {
    ".pdf": "application/pdf",
    ".ppt": "application/vnd.ms-powerpoint",
    ".pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
}


def attribute(tag, name):
    match = re.search(r'\s' + name + r'="([^"]*)"', tag)
    return unescape(match[1]) if match else ""


def page_hashes(source, route):
    def rewrite(match):
        tag = match[0]
        href = HREF.search(tag)
        if not href:
            return tag
        value = href[1]
        if value.startswith("#") and not value.startswith("#/"):
            return tag.replace(href[0], f' href="#{route}{value}"', 1)
        if value.startswith("/") and not value.startswith(("//", "/assets/")):
            return tag.replace(href[0], f' href="#{value}"', 1)
        return tag
    return ANCHOR.sub(rewrite, source)


def image_data(source, build):
    def embed(match):
        asset = build / unquote(unescape(match[2])).lstrip("/")
        mime = mimetypes.guess_type(asset.name)[0]
        payload = b64encode(asset.read_bytes()).decode("ascii")
        return f'{match[1]}="data:{mime};base64,{payload}"'
    return re.sub(r'(src|href)="(/assets/[^"]+\.(?:webp|svg|jpe?g|png))"', embed, source, flags=re.I)


def reader_route(path):
    return "/read/" + quote(unquote(path.removeprefix("/assets/")), safe="/-._~") + "/"


def pdf_sheets(pdf, route):
    import pymupdf
    from PIL import Image

    sheets = []
    with pymupdf.open(pdf) as document:
        count = len(document)
        for number, page in enumerate(document, 1):
            scale = min(2.2, 1620 / max(page.rect.width, page.rect.height))
            pixels = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), colorspace=pymupdf.csRGB, alpha=False)
            output = BytesIO()
            Image.frombytes("RGB", (pixels.width, pixels.height), pixels.samples).save(output, "WEBP", quality=87, method=2)
            image = b64encode(output.getvalue()).decode("ascii")
            words = []
            for block in page.get_text("blocks", sort=True, flags=pymupdf.TEXTFLAGS_TEXT):
                if block[6] == 0 and block[4].strip():
                    words.append("<p>" + escape(" ".join(block[4].split())) + "</p>")
            text_view = (f'<details class="pdf-text"><summary>Read page {number} as text</summary>'
                         + "".join(words) + "</details>") if words else ""
            links = []
            for link in page.get_links():
                if link["kind"] == pymupdf.LINK_GOTO and 0 <= link.get("page", -1) < count:
                    destination = link["page"] + 1
                    href = f"#{route}#pdf-page-{destination}"
                    fallback = f"Go to page {destination}"
                elif link["kind"] == pymupdf.LINK_URI and urlsplit(link.get("uri", "")).scheme in ("http", "https", "mailto"):
                    href = link["uri"]
                    fallback = href
                else:
                    continue
                rect = link["from"] & page.rect
                if rect.is_empty:
                    continue
                label = " ".join(page.get_textbox(rect).split())
                label = re.sub(r"\s*\.{3,}\s*", " · ", label) or fallback
                style = (f"left:{100*rect.x0/page.rect.width:.3f}%;top:{100*rect.y0/page.rect.height:.3f}%;"
                         f"width:{100*rect.width/page.rect.width:.3f}%;height:{100*rect.height/page.rect.height:.3f}%")
                links.append(f'<a href="{escape(href)}" aria-label="{escape(label)}" style="{style}"></a>')
            sheets.append(
                f'<section class="pdf-page" id="pdf-page-{number}" tabindex="-1" aria-labelledby="sheet-heading-{number}"'
                + ('' if number == 1 else ' hidden') + '>'
                + f'<h2 id="sheet-heading-{number}">Page {number} of {count}</h2>{text_view}'
                + f'<div class="pdf-paper"><img loading="lazy" width="{pixels.width}" height="{pixels.height}" '
                  f'src="data:image/webp;base64,{image}" alt="Original document, page {number} of {count}">'
                + "".join(links) + "</div></section>")
    return sheets


def reader_view(build, path, info, filename):
    route = reader_route(path)
    title, origin, origin_title = info
    sheets = pdf_sheets(build / unquote(path).lstrip("/"), route)
    options = "".join(f'<option value="#{route}#pdf-page-{n}">{n} of {len(sheets)}</option>' for n in range(1, len(sheets) + 1))
    return (f'<template data-route="{escape(route)}"><main id="main" tabindex="-1" class="pdf-reader wrap">'
            f'<a class="pdf-return" href="#{escape(origin)}">Back to {escape(origin_title)}</a>'
            f'<h1>{escape(title)}</h1><div class="pdf-controls">'
            '<label>Go to page <select data-pdf-jump>' + options + '</select></label>'
            '<a data-pdf-previous aria-label="Previous page" hidden>Previous</a>'
            '<a data-pdf-next aria-label="Next page" hidden>Next</a>'
            f'<a href="{escape(path)}" data-preview-file="{escape(path)}" download="{escape(filename)}">Download PDF</a>'
            '</div>' + "".join(sheets) + '</main></template>')


def build_preview(build, output):
    files = {}
    readers = {}
    filenames = {}

    def document_links(source, route, page_name):
        def replace(match):
            tag = match[0]
            raw = HREF.search(tag)
            if not raw:
                return tag
            url = urlsplit(unescape(raw[1]))
            path = url.path
            extension = Path(path).suffix.lower()
            if url.netloc or url.scheme or not path.startswith("/assets/") or extension not in DOCUMENT_TYPES:
                return tag
            if path not in files:
                payload = (build / unquote(path).lstrip("/")).read_bytes()
                files[path] = {"type": DOCUMENT_TYPES[extension], "bytes": b64encode(payload).decode("ascii")}
            is_download = re.search(r'\sdownload(?:[\s=>])', tag)
            if is_download or extension != ".pdf":
                if attribute(tag, "download"):
                    filenames[path] = attribute(tag, "download")
                return tag.replace(raw[0], raw[0] + f' data-preview-file="{escape(path)}"', 1)
            title = attribute(tag, "data-pdf-title") or Path(unquote(path)).stem.replace("-", " ").title()
            readers.setdefault(path, (title, route, page_name))
            destination = "#" + reader_route(path)
            if url.fragment.startswith("page=") and url.fragment[5:].isdigit():
                destination += "#pdf-page-" + url.fragment[5:]
            tag = tag.replace(raw[0], f' href="{escape(destination)}"', 1)
            return tag.replace(' target="_blank"', '').replace(' (opens in a new tab)', '')
        return ANCHOR.sub(replace, source)

    templates = []
    home = None
    for file in sorted(build.rglob("index.html")):
        relative = file.parent.relative_to(build).as_posix()
        route = "/" if relative == "." else "/" + relative + "/"
        document = file.read_text(encoding="utf-8")
        main = MAIN.search(document)
        if main is None:
            continue
        title_match = re.search(r"<h1\b[^>]*>(.*?)</h1>", main[0], re.S)
        title = unescape(re.sub(r"<[^>]+>", "", title_match[1])).strip()
        if route == "/":
            home = page_hashes(document_links(document, route, title), route)
        else:
            content = page_hashes(document_links(main[0], route, title), route)
            templates.append(f'<template data-route="{escape(route)}">{content}</template>')
    if home is None:
        raise ValueError("No homepage in the build. Build Jekyll with an empty baseurl.")
    assets = build / "assets"
    css = (assets / "site.css").read_text() + "\n" + (HERE / "preview-reader.css").read_text()
    home = re.sub(r'<link rel="stylesheet" href="/assets/site\.css(\?v=\d+)?">', lambda m: '<style>\n' + css + '\n</style>', home)
    script = (assets / "site.js").read_text()
    home = re.sub(r'<script src="/assets/site\.js(\?v=\d+)?" defer></script>', lambda m: '<script>\n' + script + '\n</script>', home)
    pages = image_data(home.replace("</body>", "\n".join(templates) + "\n</body>"), build)
    reader_pages = "\n".join(
        reader_view(build, path, info, filenames.get(path, Path(unquote(path)).name))
        for path, info in readers.items()
    )
    data = json.dumps(files, separators=(",", ":")).replace("<", r"\u003c")
    router = (HERE / "preview-router.html").read_text()
    end = f'{reader_pages}\n<script id="preview-files" type="application/json">{data}</script>\n{router}</body>'
    output.write_text(pages.replace("</body>", end, 1), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build_preview(args.build, args.output)
