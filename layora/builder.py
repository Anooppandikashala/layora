from __future__ import annotations
import shutil
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from rich.console import Console

import re

from .cache import BuildCache
from .collections import build_collections, get_collection_name
from .config import SiteConfig, load_config
from .frontmatter import parse_frontmatter
from .page import Page, SiteContext
from .plugins import Plugin, load_plugins
from .processor import process_jinja, render_markdown
from .renderer import create_env

console = Console()

CONTENT_EXTS = {".md", ".html", ".htm"}


@dataclass
class BuildResult:
    pages_built: int
    pages_skipped: int
    duration: float
    errors: list[str]


def _url_and_output(
    source: Path, content_dir: Path, output_dir: Path, pretty_urls: bool, config=None
) -> tuple[Path, str]:
    rel = source.relative_to(content_dir)
    stem = rel.stem
    parent_parts = list(rel.parent.parts)

    base_path = config.base_path if config else ""

    if stem == "index":
        out = (
            output_dir.joinpath(*parent_parts, "index.html")
            if parent_parts
            else output_dir / "index.html"
        )
        rel_url = ("/" + "/".join(parent_parts) + "/") if parent_parts else "/"
    elif pretty_urls:
        out = output_dir.joinpath(*parent_parts, stem, "index.html")
        rel_url = "/" + "/".join(parent_parts + [stem]) + "/"
    else:
        out = output_dir.joinpath(*parent_parts, stem + ".html")
        rel_url = "/" + "/".join(parent_parts + [stem + ".html"])

    url = base_path + rel_url
    return out, url


def _scan(content_dir: Path) -> list[Path]:
    if not content_dir.exists():
        return []
    return [p for p in content_dir.rglob("*") if p.is_file() and p.suffix in CONTENT_EXTS]


def _parse(source: Path, content_dir: Path, output_dir: Path, pretty_urls: bool, config=None) -> Page:
    raw = source.read_text(encoding="utf-8")
    metadata, raw_content = parse_frontmatter(raw)
    output_path, url = _url_and_output(source, content_dir, output_dir, pretty_urls, config)
    collection = get_collection_name(source, content_dir)
    return Page(
        source_path=source,
        output_path=output_path,
        url=url,
        metadata=metadata,
        raw_content=raw_content,
        layout=metadata.get("layout", ""),
        collection=collection,
    )


def _render(page: Page, site_ctx: SiteContext, env, default_layout: str) -> str:
    ctx = {"page": page, "site": site_ctx}
    raw = page.raw_content

    if re.match(r"^\s*{%-?\s*extends\s", raw):
        return env.from_string(raw).render(**ctx)

    processed = process_jinja(raw, ctx, env)

    if page.source_path.suffix == ".md":
        rendered = render_markdown(processed)
    else:
        rendered = processed

    page.rendered_content = rendered

    layout = page.layout or default_layout
    if layout:
        try:
            return env.get_template(layout).render(content=rendered, **ctx)
        except Exception as e:
            raise RuntimeError(f"Layout '{layout}': {e}") from e

    return rendered


def copy_static(static_dir: Path, output_dir: Path) -> None:
    if not static_dir.exists():
        return
    for src in static_dir.rglob("*"):
        if src.is_file():
            dst = output_dir / src.relative_to(static_dir)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)


def build(
    project_root: Path,
    config: Optional[SiteConfig] = None,
    incremental: bool = False,
) -> BuildResult:
    t0 = time.perf_counter()
    config = config or load_config(project_root)

    content_dir = project_root / config.content_dir
    templates_dir = project_root / config.templates_dir
    output_dir = project_root / config.output_dir
    static_dir = project_root / config.static_dir
    cache_dir = project_root / config.cache_dir
    plugins_dir = project_root / config.plugins_dir

    output_dir.mkdir(parents=True, exist_ok=True)
    env = create_env(templates_dir, base_path=config.base_path)
    cache = BuildCache(cache_dir)
    plugins = load_plugins(plugins_dir)

    for plugin in plugins:
        plugin.on_site_init(config)

    sources = _scan(content_dir)
    pages: list[Page] = []
    errors: list[str] = []
    skipped = 0

    for src in sources:
        try:
            page = _parse(src, content_dir, output_dir, config.pretty_urls, config)
            if page.draft:
                continue
            pages.append(page)
            for plugin in plugins:
                plugin.on_page_parsed(page)
        except Exception as e:
            errors.append(f"{src.name}: {e}")
            console.print(f"[red]Parse error {src.name}: {e}[/red]")

    collections = build_collections(pages)
    site_ctx = SiteContext(config, collections)
    built = 0

    for page in pages:
        if incremental and not cache.is_changed(page.source_path):
            skipped += 1
            continue
        try:
            html = _render(page, site_ctx, env, config.default_layout)
            page.rendered_content = html
            page.output_path.parent.mkdir(parents=True, exist_ok=True)
            page.output_path.write_text(html, encoding="utf-8")
            cache.update(page.source_path)
            built += 1
            for plugin in plugins:
                plugin.on_page_rendered(page)
        except Exception as e:
            errors.append(f"{page.source_path.name}: {e}")
            console.print(f"[red]Build error {page.source_path.name}: {e}[/red]")

    copy_static(static_dir, output_dir)
    cache.save()

    for plugin in plugins:
        plugin.on_build_complete(pages, output_dir)

    return BuildResult(
        pages_built=built,
        pages_skipped=skipped,
        duration=time.perf_counter() - t0,
        errors=errors,
    )


def clean(project_root: Path, config: Optional[SiteConfig] = None) -> None:
    config = config or load_config(project_root)
    for d in [project_root / config.output_dir, project_root / config.cache_dir]:
        if d.exists():
            shutil.rmtree(d)
