from PIL import Image, ImageDraw
import numpy as np

from app.document.ocr_engine import OCREngine


def test_ocr():

    image = Image.new("RGB", (600, 150), "white")

    draw = ImageDraw.Draw(image)

    draw.text(
        (20, 40),
        "LEGAL DOCUMENT TEST 2026",
        fill="black"
    )

    image_array = np.array(image)

    ocr = OCREngine()

    result = ocr.extract_text(image_array)

    print("OCR Result:", result)

    assert "LEGAL" in result.upper()