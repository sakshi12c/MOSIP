"""
Additional Image Processing Utilities
"""

from PIL import Image, ImageEnhance
import numpy as np

class ImageProcessor:
    @staticmethod
    def resize_image(image: Image.Image, max_width: int = 2000) -> Image.Image:
        """Resize image if too large"""
        if image.width > max_width:
            ratio = max_width / image.width
            new_height = int(image.height * ratio)
            return image.resize((max_width, new_height), Image.LANCZOS)
        return image
    
    @staticmethod
    def enhance_contrast(image: Image.Image, factor: float = 1.5) -> Image.Image:
        """Enhance image contrast"""
        enhancer = ImageEnhance.Contrast(image)
        return enhancer.enhance(factor)
    
    @staticmethod
    def enhance_sharpness(image: Image.Image, factor: float = 2.0) -> Image.Image:
        """Enhance image sharpness"""
        enhancer = ImageEnhance.Sharpness(image)
        return enhancer.enhance(factor)
    
    @staticmethod
    def convert_to_grayscale(image: Image.Image) -> Image.Image:
        """Convert image to grayscale"""
        return image.convert('L')