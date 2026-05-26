from __future__ import annotations
import hashlib
import json
from pathlib import Path


class BuildCache:
    def __init__(self, cache_dir: Path) -> None:
        self._dir = cache_dir
        cache_dir.mkdir(parents=True, exist_ok=True)
        self._path = cache_dir / "hashes.json"
        self._data: dict[str, str] = self._load()
        self._dirty = False

    def _load(self) -> dict:
        if self._path.exists():
            try:
                return json.loads(self._path.read_text())
            except Exception:
                pass
        return {}

    def save(self) -> None:
        if self._dirty:
            self._path.write_text(json.dumps(self._data))
            self._dirty = False

    def _hash(self, path: Path) -> str:
        return hashlib.md5(path.read_bytes()).hexdigest()

    def is_changed(self, path: Path) -> bool:
        if not path.exists():
            return False
        return self._data.get(str(path)) != self._hash(path)

    def update(self, path: Path) -> None:
        if path.exists():
            self._data[str(path)] = self._hash(path)
            self._dirty = True

    def invalidate(self, path: Path) -> None:
        key = str(path)
        if key in self._data:
            del self._data[key]
            self._dirty = True
