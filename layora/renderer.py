from __future__ import annotations
from pathlib import Path
from jinja2 import Environment, FileSystemLoader


def create_env(templates_dir: Path, base_path: str = "") -> Environment:
    env = Environment(
        loader=FileSystemLoader(str(templates_dir)),
        autoescape=False,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
    )

    def url(path: str) -> str:
        return base_path + "/" + path.lstrip("/")

    env.globals["url"] = url
    env.globals["base_path"] = base_path
    return env
