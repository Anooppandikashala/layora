from __future__ import annotations
import re
try:
    import tomllib
except ImportError:
    import tomli as tomllib  # type: ignore
from typing import Tuple

_FM_RE = re.compile(r"^---\n(.*?)\n---\s*\n?", re.DOTALL)


def parse_frontmatter(text: str) -> Tuple[dict, str]:
    match = _FM_RE.match(text)
    if not match:
        return {}, text
    try:
        metadata = tomllib.loads(match.group(1))
    except Exception:
        metadata = {}
    return metadata, text[match.end():]
