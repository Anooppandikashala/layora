"""Example plugin: generates sitemap.xml on build complete."""
from pathlib import Path
from layora.plugins import Plugin
from layora.page import Page


class SitemapPlugin(Plugin):
    name = "sitemap"

    def on_build_complete(self, pages: list[Page], output_dir: Path) -> None:
        from xml.etree.ElementTree import Element, SubElement, tostring, indent

        root = Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
        for page in pages:
            url = SubElement(root, "url")
            SubElement(url, "loc").text = page.url
            if page.date:
                SubElement(url, "lastmod").text = str(page.date)

        indent(root)
        sitemap_path = output_dir / "sitemap.xml"
        sitemap_path.write_bytes(b'<?xml version="1.0" encoding="UTF-8"?>\n' + tostring(root))
