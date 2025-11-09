"""Image processing module for optimizing images before PDF conversion"""

from pathlib import Path
from typing import List, Tuple
from PIL import Image
import io


class ImageProcessor:
    """Handles image optimization and processing"""

    def __init__(self, target_dpi: int = 150, quality: int = 85):
        """
        Initialize the image processor

        Args:
            target_dpi: Target DPI for output images (default: 150)
            quality: JPEG compression quality 1-100 (default: 85)
        """
        self.target_dpi = target_dpi
        self.quality = quality

    def optimize_image(self, image_path: Path) -> bytes:
        """
        Optimize a single image by reducing resolution and file size

        Args:
            image_path: Path to the image file

        Returns:
            Optimized image as bytes
        """
        with Image.open(image_path) as img:
            # Convert to RGB if necessary (for PNG with transparency, etc.)
            if img.mode in ('RGBA', 'LA', 'P'):
                # Create white background
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
                img = background
            elif img.mode != 'RGB':
                img = img.convert('RGB')

            # Calculate new size based on DPI
            # Assuming original is 300 DPI, scale accordingly
            original_dpi = img.info.get('dpi', (300, 300))[0]
            scale_factor = self.target_dpi / original_dpi

            if scale_factor < 1.0:  # Only reduce, don't enlarge
                new_size = (
                    int(img.width * scale_factor),
                    int(img.height * scale_factor)
                )
                img = img.resize(new_size, Image.Resampling.LANCZOS)

            # Save to bytes with compression
            output = io.BytesIO()
            img.save(output, format='JPEG', quality=self.quality, optimize=True)
            return output.getvalue()

    def get_image_info(self, image_path: Path) -> dict:
        """
        Get information about an image

        Args:
            image_path: Path to the image file

        Returns:
            Dictionary with image information (width, height, format, size)
        """
        with Image.open(image_path) as img:
            return {
                'width': img.width,
                'height': img.height,
                'format': img.format,
                'mode': img.mode,
                'size_bytes': image_path.stat().st_size
            }

    @staticmethod
    def is_valid_image(file_path: Path) -> bool:
        """
        Check if a file is a valid image

        Args:
            file_path: Path to check

        Returns:
            True if valid image, False otherwise
        """
        try:
            with Image.open(file_path) as img:
                img.verify()
            return True
        except Exception:
            return False
