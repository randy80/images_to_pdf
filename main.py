"""Image to PDF Converter - CLI Tool"""

import argparse
import sys
from pathlib import Path
from typing import List

from src.image_processor import ImageProcessor
from src.pdf_generator import PDFGenerator


def parse_arguments():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description="Convert multiple images to a single optimized PDF file",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s image1.jpg image2.png -o output.pdf
  %(prog)s *.jpg -o scanned.pdf --dpi 150 --quality 85
  %(prog)s photos/*.png -o album.pdf --page-size A4
        """
    )

    parser.add_argument(
        'images',
        nargs='+',
        help='Image files to convert (supports wildcards)'
    )

    parser.add_argument(
        '-o', '--output',
        required=True,
        help='Output PDF file path'
    )

    parser.add_argument(
        '--dpi',
        type=int,
        default=150,
        choices=[72, 96, 150, 200, 300],
        help='Target DPI for images (default: 150)'
    )

    parser.add_argument(
        '--quality',
        type=int,
        default=85,
        metavar='1-100',
        help='JPEG compression quality 1-100 (default: 85)'
    )

    parser.add_argument(
        '--page-size',
        default='A4',
        choices=['A4', 'A4_LANDSCAPE', 'LETTER', 'LETTER_LANDSCAPE', 'AUTO'],
        help='PDF page size (default: A4)'
    )

    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )

    return parser.parse_args()


def validate_images(image_paths: List[Path]) -> List[Path]:
    """
    Validate image files and return valid ones

    Args:
        image_paths: List of image file paths

    Returns:
        List of valid image paths
    """
    valid_images = []
    invalid_images = []

    for img_path in image_paths:
        if not img_path.exists():
            invalid_images.append((img_path, "File not found"))
        elif not img_path.is_file():
            invalid_images.append((img_path, "Not a file"))
        elif not ImageProcessor.is_valid_image(img_path):
            invalid_images.append((img_path, "Invalid image format"))
        else:
            valid_images.append(img_path)

    # Report invalid images
    if invalid_images:
        print("Warning: Skipping invalid images:", file=sys.stderr)
        for img_path, reason in invalid_images:
            print(f"  - {img_path}: {reason}", file=sys.stderr)

    return valid_images


def main():
    """Main entry point for CLI"""
    args = parse_arguments()

    # Validate quality range
    if not 1 <= args.quality <= 100:
        print("Error: Quality must be between 1 and 100", file=sys.stderr)
        sys.exit(1)

    # Convert image arguments to Path objects
    image_paths = [Path(img) for img in args.images]

    # Validate images
    valid_images = validate_images(image_paths)

    if not valid_images:
        print("Error: No valid images found", file=sys.stderr)
        sys.exit(1)

    # Sort images by name for consistent ordering
    valid_images.sort()

    if args.verbose:
        print(f"Found {len(valid_images)} valid image(s)")
        print(f"Settings: DPI={args.dpi}, Quality={args.quality}, Page Size={args.page_size}")

    # Initialize processors
    processor = ImageProcessor(target_dpi=args.dpi, quality=args.quality)
    generator = PDFGenerator(page_size=args.page_size)

    # Process images
    processed_images = []
    print(f"Processing {len(valid_images)} image(s)...")

    for i, img_path in enumerate(valid_images, 1):
        if args.verbose:
            print(f"  [{i}/{len(valid_images)}] {img_path.name}...", end=' ')

        try:
            optimized = processor.optimize_image(img_path)
            processed_images.append(optimized)

            if args.verbose:
                original_size = img_path.stat().st_size
                optimized_size = len(optimized)
                reduction = (1 - optimized_size / original_size) * 100
                print(f"OK (reduced {reduction:.1f}%)")

        except Exception as e:
            print(f"FAILED: {e}", file=sys.stderr)
            sys.exit(1)

    # Generate PDF
    output_path = Path(args.output)

    if args.verbose:
        print(f"Generating PDF: {output_path}...")

    try:
        generator.create_pdf(processed_images, output_path)
        output_size = output_path.stat().st_size
        output_size_mb = output_size / (1024 * 1024)

        print(f"✓ PDF created successfully: {output_path}")
        print(f"  Size: {output_size_mb:.2f} MB")

    except Exception as e:
        print(f"Error: Failed to create PDF: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
