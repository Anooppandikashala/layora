from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Page:
    source_path: Path
    output_path: Path
    url: str
    metadata: dict
    raw_content: str
    rendered_content: str = ""
    layout: str = ""
    collection: str = ""

    @property
    def title(self) -> str:
        return self.metadata.get("title", "")

    @property
    def description(self) -> str:
        return self.metadata.get("description", "")

    @property
    def date(self):
        return self.metadata.get("date")

    @property
    def tags(self) -> list:
        return self.metadata.get("tags", [])

    @property
    def draft(self) -> bool:
        return self.metadata.get("draft", False)

    @property
    def slug(self) -> str:
        return self.source_path.stem


class SiteContext:
    def __init__(self, config, collections: dict) -> None:
        from dataclasses import asdict
        config_dict = asdict(config)
        extra = config_dict.pop("extra", {})
        for k, v in config_dict.items():
            setattr(self, k, v)
        for k, v in extra.items():
            setattr(self, k, v)
        for name, pages in collections.items():
            setattr(self, name, pages)
