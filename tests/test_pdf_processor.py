
import pymupdf

from app.document.pdf_processor import PDFProcessor


def test_digital_pdf_extraction():

    # Create a sample PDF in memory.
    document = pymupdf.open()

    page = document.new_page()

    page.insert_text(
        (50, 50),
        "LEGAL CASE DOCUMENT TEST 2026"
    )

    pdf_bytes = document.tobytes()

    document.close()

    processor = PDFProcessor()

    result = processor.process(pdf_bytes)

    assert "LEGAL CASE DOCUMENT TEST 2026" in result
    assert "[PAGE 1]" in result
from PIL import Image, ImageDraw
from io import BytesIO


def test_scanned_pdf_extraction():
    # Create an image containing text
    image = Image.new("RGB", (800, 200), "white")
    draw = ImageDraw.Draw(image)
    draw.text((50, 70), "SCANNED LEGAL DOCUMENT 2026", fill="black")

    # Convert image into PNG bytes
    image_buffer = BytesIO()
    image.save(image_buffer, format="PNG")

    # Insert image into a PDF
    document = pymupdf.open()
    page = document.new_page()
    page.insert_image(
        pymupdf.Rect(50, 50, 550, 200),
        stream=image_buffer.getvalue()
    )

    pdf_bytes = document.tobytes()
    document.close()

    # Test OCR fallback
    processor = PDFProcessor()
    result = processor.process(pdf_bytes)

    assert "SCANNED LEGAL DOCUMENT" in result.upper()