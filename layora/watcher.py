from __future__ import annotations
import time
from pathlib import Path

from rich.console import Console

from .config import SiteConfig
from . import builder

console = Console()


def watch(project_root: Path, config: SiteConfig) -> None:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler

    templates_dir = project_root / config.templates_dir

    class _Handler(FileSystemEventHandler):
        def _handle(self, path: str) -> None:
            p = Path(path)
            incremental = not str(p).startswith(str(templates_dir))
            console.print(f"[yellow]Changed: {p.name}[/yellow]")
            r = builder.build(project_root, config, incremental=incremental)
            console.print(f"[green]Rebuilt {r.pages_built} pages ({r.duration:.3f}s)[/green]")

        def on_modified(self, event):
            if not event.is_directory:
                self._handle(event.src_path)

        def on_created(self, event):
            if not event.is_directory:
                self._handle(event.src_path)

    result = builder.build(project_root, config)
    console.print(f"[green]Built {result.pages_built} pages[/green]")
    console.print("[bold cyan]Watching for changes... (Ctrl+C to stop)[/bold cyan]")

    observer = Observer()
    handler = _Handler()
    for d in [config.content_dir, config.templates_dir, config.static_dir]:
        watch_path = project_root / d
        if watch_path.exists():
            observer.schedule(handler, str(watch_path), recursive=True)

    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
