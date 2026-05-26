from __future__ import annotations
from pathlib import Path

from rich.console import Console

from .config import SiteConfig
from . import builder

console = Console()


def serve(project_root: Path, config: SiteConfig, port: int = 3000) -> None:
    from livereload import Server

    output_dir = project_root / config.output_dir

    result = builder.build(project_root, config)
    console.print(f"[green]Built {result.pages_built} pages ({result.duration:.3f}s)[/green]")

    srv = Server()

    def _rebuild():
        r = builder.build(project_root, config)
        console.print(f"[cyan]Rebuilt {r.pages_built} pages ({r.duration:.3f}s)[/cyan]")

    def _static():
        builder.copy_static(project_root / config.static_dir, output_dir)

    srv.watch(str(project_root / config.content_dir), _rebuild)
    srv.watch(str(project_root / config.templates_dir), _rebuild)
    srv.watch(str(project_root / config.static_dir), _static)

    console.print(f"[bold green]Serving at http://localhost:{port}[/bold green]")
    srv.serve(root=str(output_dir), port=port, open_url_delay=1)
