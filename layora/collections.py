from __future__ import annotations
from pathlib import Path
from typing import Dict, List

from .page import Page


def get_collection_name(source_path: Path, content_dir: Path) -> str:
    try:
        rel = source_path.relative_to(content_dir)
    except ValueError:
        return ""
    if len(rel.parts) > 1 and rel.stem != "index":
        return rel.parts[0]
    return ""


def build_collections(pages: list[Page]) -> Dict[str, List[Page]]:
    collections: Dict[str, List[Page]] = {}
    for page in pages:
        if page.collection:
            collections.setdefault(page.collection, []).append(page)
    for name in collections:
        collections[name].sort(
            key=lambda p: (p.date or "0000", p.title),
            reverse=True,
        )
    return collections
