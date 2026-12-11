#!/usr/bin/env python3
"""Generate a stable sitemap from tracked, indexable HTML and Git history."""
from html.parser import HTMLParser
from pathlib import Path
import subprocess
from urllib.parse import quote
import xml.etree.ElementTree as ET

BASE_URL = "https://animetodai-hash.github.io/zemi_studio"
ROOT_DIR = Path(__file__).resolve().parent
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
EXCLUDE_FILES = {"googleae6ad0c4a1c1fd80.html", "googled76a05602482aa7e.html"}


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT_DIR), *args], text=True).strip()


class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.noindex = False
        self.canonical = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("name", "").lower() in {"robots", "googlebot"}:
            directives = attrs.get("content", "").lower().replace(",", " ").split()
            self.noindex |= bool({"noindex", "none"}.intersection(directives))
        if tag == "link" and "canonical" in attrs.get("rel", "").lower().split():
            self.canonical = attrs.get("href")


def html_path_to_url(path):
    relative = Path(path).as_posix()
    if relative == "index.html":
        relative = ""
    elif relative.endswith("/index.html"):
        relative = relative[:-len("index.html")]
    return BASE_URL + "/" + quote(relative, safe="/")


def generate_sitemap():
    ET.register_namespace("", NS)
    root = ET.Element(f"{{{NS}}}urlset")
    for filename in sorted(git("ls-files", "-z").split("\0")):
        path = ROOT_DIR / filename
        if path.suffix != ".html" or path.name in EXCLUDE_FILES or not path.is_file():
            continue
        content = path.read_text(encoding="utf-8")
        if not content.strip():
            continue
        metadata = Metadata()
        metadata.feed(content)
        url = html_path_to_url(filename)
        if metadata.noindex or (metadata.canonical and metadata.canonical != url):
            continue
        entry = ET.SubElement(root, f"{{{NS}}}url")
        ET.SubElement(entry, f"{{{NS}}}loc").text = url
        # Do not claim the old commit date for locally modified content.
        if not git("status", "--porcelain", "--", filename):
            modified = git("log", "-1", "--format=%cI", "--", filename)
            if modified:
                ET.SubElement(entry, f"{{{NS}}}lastmod").text = modified
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="unicode", xml_declaration=True) + "\n"


def main():
    (ROOT_DIR / "sitemap.xml").write_text(generate_sitemap(), encoding="utf-8")


if __name__ == "__main__":
    main()
