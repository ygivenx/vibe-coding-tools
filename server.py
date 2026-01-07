#!/usr/bin/env python3
"""
MCP server for PDF to image conversion.
Exposes tools for converting PDFs to images and getting PDF info.
"""

from pathlib import Path

from mcp.server.fastmcp import FastMCP
from pdf2image import convert_from_path
from pdf2image.pdf2image import pdfinfo_from_path

mcp = FastMCP("pdf2img")


@mcp.tool()
def convert_pdf_to_images(
    pdf_path: str,
    output_dir: str | None = None,
    dpi: int = 300,
    format: str = "png",
    prefix: str = "slide",
) -> list[str]:
    """
    Convert a PDF file to a series of images.

    Args:
        pdf_path: Path to the PDF file
        output_dir: Output directory (default: same directory as PDF with _images suffix)
        dpi: Image resolution in DPI (default: 300)
        format: Output format - png, jpg, or webp (default: png)
        prefix: Output filename prefix (default: slide)

    Returns:
        List of paths to the created image files
    """
    pdf = Path(pdf_path)

    if not pdf.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    if pdf.suffix.lower() != ".pdf":
        raise ValueError("Input file must be a PDF")

    if output_dir is None:
        out_path = pdf.parent / f"{pdf.stem}_images"
    else:
        out_path = Path(output_dir)

    out_path.mkdir(parents=True, exist_ok=True)

    images = convert_from_path(pdf, dpi=dpi)

    saved_files = []
    for i, image in enumerate(images, 1):
        filename = f"{prefix}_{i:02d}.{format}"
        filepath = out_path / filename
        image.save(filepath, format.upper())
        saved_files.append(str(filepath))

    return saved_files


@mcp.tool()
def get_pdf_info(pdf_path: str) -> dict:
    """
    Get information about a PDF file.

    Args:
        pdf_path: Path to the PDF file

    Returns:
        Dictionary with page count and file size in bytes
    """
    pdf = Path(pdf_path)

    if not pdf.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    info = pdfinfo_from_path(pdf)

    return {
        "pages": info.get("Pages"),
        "size_bytes": pdf.stat().st_size,
        "size_kb": round(pdf.stat().st_size / 1024, 1),
    }


if __name__ == "__main__":
    mcp.run()
