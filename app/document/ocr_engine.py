import pytesseract
from PIL import Image
import numpy as np


class OCREngine:

    def extract_text(self, image: np.ndarray) -> str:

        pil_image = Image.fromarray(image)

        extracted_text = pytesseract.image_to_string(
            pil_image,
            lang="eng"
        )

        return extracted_text.strip()