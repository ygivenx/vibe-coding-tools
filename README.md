# pdf2img

Convert PDF pages to images. Available as both a CLI tool and an MCP server for AI assistants.

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/vibe-coding-tools.git
cd vibe-coding-tools

# Install dependencies
uv sync

# Install poppler (required for PDF conversion)
brew install poppler  # macOS
# apt install poppler-utils  # Ubuntu/Debian
```

## CLI Usage

```bash
# Convert PDF to images
uv run python convert_pdf_to_image.py slides.pdf

# Specify output directory and format
uv run python convert_pdf_to_image.py slides.pdf -o output/ --dpi 300 -f png

# Get PDF info
uv run python convert_pdf_to_image.py info slides.pdf
```

### CLI Options

| Option | Description | Default |
|--------|-------------|---------|
| `-o, --output` | Output directory | `<pdf_name>_images/` |
| `--dpi` | Image resolution | 300 |
| `-f, --format` | Output format (png, jpg, webp) | png |
| `-p, --prefix` | Filename prefix | slide |

## MCP Server

The MCP server exposes two tools for AI assistants:

- **convert_pdf_to_images** - Convert PDF pages to image files
- **get_pdf_info** - Get page count and file size of a PDF

### Running the Server

```bash
uv run python server.py
```

### Claude Desktop Configuration

Add to `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "pdf2img": {
      "command": "uv",
      "args": ["run", "--directory", "/absolute/path/to/vibe-coding-tools", "python", "server.py"]
    }
  }
}
```

### Claude Code Configuration

Add to your Claude Code MCP settings:

```json
{
  "mcpServers": {
    "pdf2img": {
      "command": "uv",
      "args": ["run", "--directory", "/absolute/path/to/vibe-coding-tools", "python", "server.py"]
    }
  }
}
```

## Requirements

- Python 3.13+
- [Poppler](https://poppler.freedesktop.org/) for PDF rendering
