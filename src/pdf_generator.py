"""PDF generation module for converting images to PDF"""

from pathlib import Path
from typing import List
import img2pdf
from PIL import Image


class PDFGenerator:
    """Handles PDF generation from images"""

    # Page size presets in points (1 point = 1/72 inch)
    PAGE_SIZES = {
        'A4': (595, 842),  # A4 portrait
        'A4_LANDSCAPE': (842, 595),
        'LETTER': (612, 792),  # US Letter portrait
        'LETTER_LANDSCAPE': (792, 612),
        'AUTO': None  # Fit to image size
    }

    def __init__(self, page_size: str = 'A4', auto_orient: bool = True):
        """
        Initialize the PDF generator

        Args:
            page_size: Page size preset ('A4', 'LETTER', 'AUTO', etc.)
            auto_orient: Automatically choose portrait/landscape based on image
        """
        self.page_size = page_size
        self.auto_orient = auto_orient

    def create_pdf(
        self,
        image_data_list: List[bytes],
        output_path: Path,
        image_paths: List[Path] = None
    ) -> None:
        """
        Create a PDF from a list of image data

        Args:
            image_data_list: List of image data as bytes
            output_path: Path where the PDF will be saved
            image_paths: Optional list of original image paths for orientation detection
        """
        if not image_data_list:
            raise ValueError("No images provided for PDF generation")

        # Prepare layout parameters
        layout_kwargs = {}

        if self.page_size != 'AUTO':
            page_size_pts = self.PAGE_SIZES.get(self.page_size)
            if page_size_pts:
                layout_kwargs['pagesize'] = page_size_pts

        # Create PDF
        try:
            pdf_bytes = img2pdf.convert(image_data_list, **layout_kwargs)

            # Write to file
            output_path.parent.mkdir(parents=True, exist_ok=True)
            with open(output_path, 'wb') as f:
                f.write(pdf_bytes)

        except Exception as e:
            raise RuntimeError(f"Failed to create PDF: {str(e)}")

    def create_pdf_from_files(
        self,
        image_paths: List[Path],
        output_path: Path
    ) -> None:
        """
        Create a PDF directly from image files

        Args:
            image_paths: List of paths to image files
            output_path: Path where the PDF will be saved
        """
        if not image_paths:
            raise ValueError("No images provided for PDF generation")

        # Read all images
        image_data_list = []
        for img_path in image_paths:
            with open(img_path, 'rb') as f:
                image_data_list.append(f.read())

        self.create_pdf(image_data_list, output_path, image_paths)

    @staticmethod
    def get_image_orientation(image_path: Path) -> str:
        """
        Determine if an image is portrait or landscape

        Args:
            image_path: Path to the image

        Returns:
            'portrait' or 'landscape'
        """
        with Image.open(image_path) as img:
            return 'portrait' if img.height >= img.width else 'landscape'
