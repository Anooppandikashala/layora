from __future__ import annotations
import importlib.util
from pathlib import Path
from typing import List

from .page import Page


class Plugin:
    name: str = "unnamed"

    def on_site_init(self, config) -> None:
        pass

    def on_page_parsed(self, page: Page) -> None:
        pass

    def on_page_rendered(self, page: Page) -> None:
        pass

    def on_build_complete(self, pages: list[Page], output_dir: Path) -> None:
        pass


def load_plugins(plugins_dir: Path) -> List[Plugin]:
    if not plugins_dir.exists():
        return []
    plugins = []
    for path in sorted(plugins_dir.glob("*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        if spec and spec.loader:
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            for attr in vars(module).values():
                if (
                    isinstance(attr, type)
                    and issubclass(attr, Plugin)
                    and attr is not Plugin
                ):
                    plugins.append(attr())
    return plugins
