#!/usr/bin/env python3
"""
pdf2img - Convert PDF pages to images for Instagram
A beautiful CLI tool with rich terminal output

Requirements:
    pip install pdf2image rich typer
    brew install poppler  # macOS
"""

from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.progress import (
    BarColumn,
    Progress,
    SpinnerColumn,
    TaskProgressColumn,
    TextColumn,
)
from rich.text import Text

from pdf2image import convert_from_path

app = typer.Typer(add_completion=False)
console = Console()


def print_header():
    """Print a fancy header"""
    header = Text()
    header.append("╭─────────────────────────────────────╮\n", style="dim")
    header.append("│  ", style="dim")
    header.append("pdf2img", style="bold magenta")
    header.append("  ·  PDF → Images for Instagram  ", style="dim white")
    header.append("│\n", style="dim")
    header.append("╰─────────────────────────────────────╯", style="dim")
    console.print(header)
    console.print()


def print_success(message: str):
    """Print a success message"""
    console.print(f"  [green]✓[/green] {message}")


def print_info(message: str):
    """Print an info message"""
    console.print(f"  [blue]→[/blue] {message}")


def print_error(message: str):
    """Print an error message"""
    console.print(f"  [red]✗[/red] {message}")


@app.command()
def convert(
    pdf_path: Path = typer.Argument(..., help="Path to the PDF file"),
    output_dir: Optional[Path] = typer.Option(
        None, "-o", "--output", help="Output directory (default: same as PDF)"
    ),
    dpi: int = typer.Option(300, "--dpi", help="Image resolution in DPI"),
    format_: str = typer.Option(
        "png", "-f", "--format", help="Output format (png, jpg, webp)"
    ),
    prefix: str = typer.Option(
        "slide", "-p", "--prefix", help="Output filename prefix"
    ),
):
    """
    Convert a PDF file to a series of images.

    Perfect for turning presentation slides into Instagram carousel posts.
    """
    print_header()

    # Validate input
    if not pdf_path.exists():
        print_error(f"File not found: {pdf_path}")
        raise typer.Exit(1)

    if pdf_path.suffix.lower() != ".pdf":
        print_error("Input file must be a PDF")
        raise typer.Exit(1)

    # Set output directory
    if output_dir is None:
        output_dir = pdf_path.parent / f"{pdf_path.stem}_images"

    output_dir.mkdir(parents=True, exist_ok=True)

    print_info(f"Input:  [white]{pdf_path}[/white]")
    print_info(f"Output: [white]{output_dir}/[/white]")
    print_info(f"Format: [white]{format_.upper()}[/white] @ [white]{dpi} DPI[/white]")
    console.print()

    # Convert PDF to images
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(bar_width=30),
        TaskProgressColumn(),
        console=console,
        transient=True,
    ) as progress:

        # Loading task
        task = progress.add_task("[cyan]Reading PDF...", total=None)

        try:
            images = convert_from_path(pdf_path, dpi=dpi)
        except Exception as e:
            print_error(f"Failed to read PDF: {e}")
            console.print()
            console.print("  [dim]Make sure poppler is installed:[/dim]")
            console.print("  [dim]  brew install poppler[/dim]")
            raise typer.Exit(1)

        progress.remove_task(task)

        # Saving task
        task = progress.add_task("[cyan]Saving images...", total=len(images))

        saved_files = []
        for i, image in enumerate(images, 1):
            filename = f"{prefix}_{i:02d}.{format_}"
            filepath = output_dir / filename
            image.save(filepath, format_.upper())
            saved_files.append(filepath)
            progress.update(task, advance=1)

    # Summary
    console.print()
    console.print(
        Panel(
            f"[green]✓[/green] Converted [bold]{len(saved_files)}[/bold] pages to images\n\n"
            f"[dim]Files saved to:[/dim]\n"
            f"[white]{output_dir}/[/white]",
            title="[green]Complete[/green]",
            border_style="green",
            padding=(1, 2),
        )
    )

    # List files
    console.print()
    for f in saved_files[:5]:
        console.print(f"  [dim]•[/dim] {f.name}")
    if len(saved_files) > 5:
        console.print(f"  [dim]  ... and {len(saved_files) - 5} more[/dim]")
    console.print()


@app.command()
def info(pdf_path: Path = typer.Argument(..., help="Path to the PDF file")):
    """Show information about a PDF file."""
    print_header()

    if not pdf_path.exists():
        print_error(f"File not found: {pdf_path}")
        raise typer.Exit(1)

    try:
        from pdf2image.pdf2image import pdfinfo_from_path

        info_ = pdfinfo_from_path(pdf_path)

        console.print(
            Panel(
                f"[bold]Pages:[/bold]  {info_.get('Pages', 'Unknown')}\n"
                f"[bold]Size:[/bold]   {pdf_path.stat().st_size / 1024:.1f} KB",
                title=f"[cyan]{pdf_path.name}[/cyan]",
                border_style="cyan",
                padding=(1, 2),
            )
        )
    except Exception as e:
        print_error(f"Could not read PDF info: {e}")
        raise typer.Exit(1)


if __name__ == "__main__":
    app()
