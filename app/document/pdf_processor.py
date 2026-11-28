
import pymupdf
import numpy as np

from app.document.ocr_engine import OCREngine


class PDFProcessor:

    def __init__(self):
        self.ocr = OCREngine()

    def process(self, pdf_bytes: bytes) -> str:

        document = pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        extracted_pages = []

        for page_number, page in enumerate(document):

            text = page.get_text("text").strip()

            # Use OCR when the page has no selectable text.
            if not text:

                pixmap = page.get_pixmap(
                    matrix=pymupdf.Matrix(2, 2),
                    colorspace=pymupdf.csRGB,
                    alpha=False
                )

                image = np.frombuffer(
                    pixmap.samples,
                    dtype=np.uint8
                ).reshape(
                    pixmap.height,
                    pixmap.width,
                    3
                )

                text = self.ocr.extract_text(image)

            extracted_pages.append(
                f"[PAGE {page_number + 1}]\n{text}"
            )

        document.close()

        return "\n\n".join(extracted_pages)
