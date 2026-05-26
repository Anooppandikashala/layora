from __future__ import annotations
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from . import builder
from .config import load_config

app = typer.Typer(name="layora", help="HTML-first static site generator.", add_completion=False)
console = Console()


def _root(project: Optional[Path]) -> Path:
    root = Path(project) if project else Path.cwd()
    if not root.exists():
        console.print(f"[red]Not found: {root}[/red]")
        raise typer.Exit(1)
    return root


@app.command()
def build(
    project: Optional[Path] = typer.Option(None, "--project", "-p"),
    incremental: bool = typer.Option(False, "--incremental", "-i"),
) -> None:
    """Build the static site."""
    root = _root(project)
    config = load_config(root)
    console.print("[bold]Building...[/bold]")
    result = builder.build(root, config, incremental=incremental)

    t = Table(show_header=False, box=None)
    t.add_row("[green]Pages built[/green]", str(result.pages_built))
    t.add_row("[cyan]Skipped[/cyan]", str(result.pages_skipped))
    t.add_row("[blue]Duration[/blue]", f"{result.duration:.3f}s")
    console.print(t)

    if result.errors:
        for err in result.errors:
            console.print(f"[red]  • {err}[/red]")
        raise typer.Exit(1)
    console.print("[bold green]Done![/bold green]")


@app.command()
def serve(
    project: Optional[Path] = typer.Option(None, "--project", "-p"),
    port: int = typer.Option(3000, "--port"),
) -> None:
    """Build and serve with live reload."""
    root = _root(project)
    config = load_config(root)
    from .server import serve as _serve
    _serve(root, config, port=port)


@app.command()
def watch(
    project: Optional[Path] = typer.Option(None, "--project", "-p"),
) -> None:
    """Watch for changes and rebuild."""
    root = _root(project)
    config = load_config(root)
    from .watcher import watch as _watch
    _watch(root, config)


@app.command()
def clean(
    project: Optional[Path] = typer.Option(None, "--project", "-p"),
    yes: bool = typer.Option(False, "--yes", "-y"),
) -> None:
    """Remove output and cache directories."""
    root = _root(project)
    config = load_config(root)
    if not yes and not typer.confirm(f"Delete output/ and cache/?"):
        raise typer.Abort()
    builder.clean(root, config)
    console.print("[green]Cleaned.[/green]")


@app.command()
def new(
    type: str = typer.Argument(help="page | post"),
    name: str = typer.Argument(help="slug name"),
    project: Optional[Path] = typer.Option(None, "--project", "-p"),
) -> None:
    """Scaffold a new content file."""
    root = _root(project)
    config = load_config(root)
    content_dir = root / config.content_dir
    pretty_name = name.replace("-", " ").title()

    if type in ("post", "blog"):
        target = content_dir / "blog" / f"{name}.md"
        body = f'---\ntitle = "{pretty_name}"\ndate = "2024-01-01"\nlayout = "layouts/blog.html"\ntags = []\ndescription = ""\n---\n\n# {pretty_name}\n\nWrite your post here.\n'
    else:
        target = content_dir / f"{name}.md"
        body = f'---\ntitle = "{pretty_name}"\nlayout = "layouts/base.html"\n---\n\n# {pretty_name}\n\nWrite your content here.\n'

    if target.exists():
        console.print(f"[red]Already exists: {target}[/red]")
        raise typer.Exit(1)

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(body)
    console.print(f"[green]Created: {target.relative_to(root)}[/green]")
