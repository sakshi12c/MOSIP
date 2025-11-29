"""
Image Preprocessing Service
Enhances image quality for better OCR accuracy
"""

import cv2
import numpy as np
from PIL import Image

class ImagePreprocessor:
    def enhance_image(self, image: Image.Image) -> Image.Image:
        """
        Apply image enhancement techniques for better OCR
        
        Args:
            image: PIL Image object
            
        Returns:
            Enhanced PIL Image
        """
        # Convert PIL to OpenCV format
        img_array = np.array(image)
        
        # Convert to grayscale if not already
        if len(img_array.shape) == 3:
            gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        else:
            gray = img_array
        
        # Apply denoising
        denoised = cv2.fastNlMeansDenoising(gray, None, 10, 7, 21)
        
        # Apply adaptive thresholding
        thresh = cv2.adaptiveThreshold(
            denoised, 255, 
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
            cv2.THRESH_BINARY, 11, 2
        )
        
        # Deskew if needed
        deskewed = self._deskew(thresh)
        
        # Convert back to PIL Image
        enhanced_image = Image.fromarray(deskewed)
        
        return enhanced_image
    
    def _deskew(self, image: np.ndarray) -> np.ndarray:
        """
        Deskew image to correct rotation
        """
        coords = np.column_stack(np.where(image > 0))
        if len(coords) == 0:
            return image
            
        angle = cv2.minAreaRect(coords)[-1]
        
        if angle < -45:
            angle = -(90 + angle)
        else:
            angle = -angle
        
        # Only deskew if angle is significant
        if abs(angle) < 0.5:
            return image
        
        (h, w) = image.shape[:2]
        center = (w // 2, h // 2)
        M = cv2.getRotationMatrix2D(center, angle, 1.0)
        rotated = cv2.warpAffine(
            image, M, (w, h),
            flags=cv2.INTER_CUBIC,
            borderMode=cv2.BORDER_REPLICATE
        )
        
        return rotated