from io import BytesIO

from PIL import Image
import numpy as np

from app.document.ocr_engine import OCREngine


class ImageProcessor:

    def __init__(self):
        self.ocr = OCREngine()

    def process(self, image_bytes: bytes) -> str:

        image = Image.open(
            BytesIO(image_bytes)
        ).convert("RGB")

        image_array = np.array(image)

        return self.ocr.extract_text(image_array)