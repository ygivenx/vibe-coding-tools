# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A collection of tools for content creators, available as both CLI and MCP server. Currently includes `pdf2img` - a tool to convert PDF pages to images (useful for Instagram carousels).

## Development Commands

```bash
# Install dependencies (requires uv)
uv sync

# Run the MCP server
uv run python server.py

# Run the standalone CLI
uv run python convert_pdf_to_image.py <pdf_path> [options]
```

## MCP Server

The MCP server (`server.py`) exposes two tools:

- **convert_pdf_to_images** - Convert PDF pages to image files
- **get_pdf_info** - Get page count and file size of a PDF

### Claude Desktop Configuration

Add to `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "pdf2img": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/vibe-coding-tools", "python", "server.py"]
    }
  }
}
```

## System Requirements

- Python 3.13+
- Poppler (for PDF conversion): `brew install poppler` on macOS

## Architecture

- `server.py` - MCP server using FastMCP, exposes PDF tools
- `convert_pdf_to_image.py` - Standalone CLI using Typer/Rich
- Uses `uv` for dependency management
