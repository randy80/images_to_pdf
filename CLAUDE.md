# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A command-line tool that converts multiple images into a single optimized PDF file. Built with Python 3.12 using argparse for CLI interface.

## Development Environment

- **Python Version**: 3.12 (specified in `.python-version`)
- **Package Manager**: `uv` (recommended) or `pip`
- **Platform**: Cross-platform (Windows, Linux, macOS)
- **Key Dependencies**: Pillow (image processing), img2pdf (PDF generation)

## Common Commands

### Installation
```bash
# Using uv (recommended)
uv sync

# Or using pip
pip install pillow img2pdf
```

### Running the application
```bash
# With uv
uv run python main.py image1.jpg image2.png -o output.pdf

# Or directly
python main.py *.jpg -o output.pdf --dpi 150 --quality 85

# Show help
python main.py --help
```

### Testing the application
```bash
# Basic test (create test images first if needed)
python main.py test_images/*.jpg -o test_output.pdf -v
```

## Architecture

### Module Structure

- **main.py**: CLI entry point with argparse
  - `parse_arguments()`: Parses command-line arguments
  - `validate_images()`: Validates image files before processing
  - `main()`: Orchestrates the entire conversion process
  - Uses argparse for argument parsing
  - Exits with status codes (0 = success, 1 = error)

- **src/image_processor.py**: Image optimization and preprocessing
  - `ImageProcessor` class handles DPI adjustment and compression
  - Converts images to RGB (handles RGBA, transparency)
  - Uses Pillow for image manipulation
  - Only downscales images (never upscales) based on DPI ratio

- **src/pdf_generator.py**: PDF creation from processed images
  - `PDFGenerator` class uses img2pdf for efficient conversion
  - Supports multiple page size presets (A4, Letter, Auto)
  - Page size definitions in points (1/72 inch)

### Key Design Patterns

1. **Separation of Concerns**: CLI, image processing, and PDF generation are separate modules
2. **Simple Sequential Processing**: No threading/async - processes images one by one
3. **Settings-based Configuration**: User settings (DPI, quality, page size) passed to processors
4. **Explicit Error Handling**: Clear error messages with sys.exit(1) on failure

### Data Flow

1. User runs CLI with arguments → `parse_arguments()` validates and parses
2. Image paths validated → `validate_images()` checks existence and format
3. Images sorted by filename for consistent ordering
4. For each image:
   - `ImageProcessor.optimize_image()` → compressed bytes
5. All processed images → `PDFGenerator.create_pdf()`
6. Output written to user-specified file path
7. Success message with file size displayed

## Important Implementation Notes

### CLI Design
- Uses `argparse.ArgumentParser` with clear help messages
- Required argument: `-o/--output` (output PDF path)
- Optional arguments: `--dpi`, `--quality`, `--page-size`, `-v/--verbose`
- Positional arguments: image file paths (supports multiple files)
- Quality validation: 1-100 range enforced

### Image Processing
- **Image Conversion**: RGBA/transparent images converted to RGB with white background
- **DPI Scaling**: Images only downscaled (never upscaled) based on DPI ratio
- **Error Handling**: Image validation happens before processing; invalid images skipped with warnings

### Output and Feedback
- **Default mode**: Simple progress message ("Processing N image(s)...")
- **Verbose mode** (`-v`): Shows per-image details and compression percentages
- **Success**: Shows checkmark, file path, and file size
- **Errors**: Written to stderr with clear messages

## Cross-Platform Considerations

- Uses `pathlib.Path` for cross-platform file path handling
- Wildcard expansion handled by shell (Windows may need quotes: `"*.jpg"`)
- No GUI dependencies - runs in terminal/command prompt
- Exit codes follow Unix convention (0 = success, 1 = error)

## Example Usage Patterns

```bash
# Single command with all options
python main.py img1.jpg img2.png -o out.pdf --dpi 150 --quality 85 --page-size A4 -v

# Wildcard usage (shell expands)
python main.py photos/*.jpg -o album.pdf

# High quality for printing
python main.py scans/*.png -o document.pdf --dpi 300 --quality 95

# Optimized for web
python main.py images/*.jpg -o web.pdf --dpi 96 --quality 70
```
