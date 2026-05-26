from __future__ import annotations
try:
    import tomllib
except ImportError:
    import tomli as tomllib  # type: ignore
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlparse


@dataclass
class SiteConfig:
    site_name: str = "My Site"
    base_url: str = "/"
    base_path: str = ""  # computed from base_url if not set explicitly
    description: str = ""
    content_dir: str = "content"
    templates_dir: str = "templates"
    static_dir: str = "static"
    output_dir: str = "output"
    cache_dir: str = "cache"
    plugins_dir: str = "plugins"
    default_layout: str = "layouts/base.html"
    pretty_urls: bool = True
    extra: dict = field(default_factory=dict)


def _derive_base_path(base_url: str) -> str:
    if base_url.startswith("http"):
        path = urlparse(base_url).path
    else:
        path = base_url
    return path.rstrip("/")


def load_config(project_root: Path) -> SiteConfig:
    config_path = project_root / "config.toml"
    if not config_path.exists():
        return SiteConfig()
    with open(config_path, "rb") as f:
        data = tomllib.load(f)
    known = set(SiteConfig.__dataclass_fields__) - {"extra"}
    config = SiteConfig(
        **{k: v for k, v in data.items() if k in known},
        extra={k: v for k, v in data.items() if k not in known},
    )
    if not config.base_path:
        config.base_path = _derive_base_path(config.base_url)
    return config
