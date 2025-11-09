# Image to PDF Converter

A command-line tool for converting multiple images into a single optimized PDF file.

## Features

- **Batch Processing**: Convert multiple images to a single PDF
- **Image Optimization**: Reduce resolution and file size
- **Customizable Settings**:
  - DPI adjustment (72, 96, 150, 200, 300)
  - JPEG quality control (1-100%)
  - Page size presets (A4, Letter, Auto-fit)
- **CLI Interface**: Simple command-line usage with arguments
- **Wildcard Support**: Use shell wildcards to select images
- **Progress Feedback**: Verbose mode for detailed output
- **Supported Formats**: JPG, PNG, BMP, GIF, TIFF

## Installation

### Prerequisites
- Python 3.12 or higher

### Setup

1. Clone or download this repository

2. Install dependencies using `uv` (recommended):
```bash
uv sync
```

Or using pip:
```bash
pip install pillow img2pdf
```

## Usage

### Basic Usage

```bash
python main.py image1.jpg image2.png -o output.pdf
```

### With Options

```bash
python main.py *.jpg -o output.pdf --dpi 150 --quality 85 --page-size A4
```

### Using Wildcards

```bash
# Convert all JPG files in current directory
python main.py *.jpg -o photos.pdf

# Convert all images in a subdirectory
python main.py photos/*.png -o album.pdf
```

### Verbose Mode

```bash
python main.py *.jpg -o output.pdf -v
```

### Command-Line Arguments

```
positional arguments:
  images                Image files to convert (supports wildcards)

required arguments:
  -o, --output OUTPUT   Output PDF file path

optional arguments:
  --dpi {72,96,150,200,300}
                        Target DPI for images (default: 150)
  --quality 1-100       JPEG compression quality 1-100 (default: 85)
  --page-size {A4,A4_LANDSCAPE,LETTER,LETTER_LANDSCAPE,AUTO}
                        PDF page size (default: A4)
  -v, --verbose         Enable verbose output
  -h, --help            Show help message and exit
```

### Settings Guide

- **DPI (Dots Per Inch)**:
  - 72-96: Screen viewing (smallest file size)
  - 150: Good balance for most uses (default)
  - 200-300: High quality printing

- **Quality**:
  - 60-70: Maximum compression
  - 85: Recommended default
  - 90-100: Minimal compression

- **Page Size**:
  - `A4`: Standard international paper (portrait)
  - `A4_LANDSCAPE`: A4 landscape orientation
  - `LETTER`: US letter size (portrait)
  - `LETTER_LANDSCAPE`: US letter landscape
  - `AUTO`: Fit to image dimensions

## Examples

```bash
# Basic conversion with defaults (DPI=150, Quality=85, A4)
python main.py photo1.jpg photo2.jpg -o album.pdf

# High-quality print version
python main.py *.png -o print.pdf --dpi 300 --quality 95

# Optimized for web/screen viewing
python main.py images/*.jpg -o web.pdf --dpi 96 --quality 70

# Landscape orientation
python main.py *.jpg -o landscape.pdf --page-size A4_LANDSCAPE

# Auto-fit to image size
python main.py scans/*.png -o scans.pdf --page-size AUTO

# Verbose output to see processing details
python main.py *.jpg -o output.pdf -v
```

## Project Structure

```
imagetopdf/
├── main.py                 # CLI entry point with argparse
├── src/
│   ├── __init__.py
│   ├── image_processor.py # Image optimization logic
│   └── pdf_generator.py   # PDF creation logic
├── pyproject.toml         # Project dependencies
└── README.md
```

## Dependencies

- **Pillow**: Image processing and optimization
- **img2pdf**: Efficient image to PDF conversion

## Troubleshooting

**Issue**: "No module named 'PIL'"
- **Solution**: Install Pillow: `pip install pillow`

**Issue**: Images appear blurry in PDF
- **Solution**: Increase DPI setting (try 200 or 300)

**Issue**: Wildcard not working
- **Solution**: On Windows, use quotes: `python main.py "*.jpg" -o output.pdf`

**Issue**: File not found errors
- **Solution**: Use absolute paths or ensure you're in the correct directory

## License

This project is open source and available for personal and commercial use.

## Future Enhancements

- Image rotation support
- Watermark addition
- PDF password protection
- OCR for searchable PDFs
- Parallel image processing for faster conversion
