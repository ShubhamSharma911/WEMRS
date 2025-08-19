# app/ocr/tesseract_ocr_engine.py

import pytesseract
from PIL import Image
from pdf2image import convert_from_path

from app.ocr.base_ocr_engine import BaseOCREngine
from app.utils.logger import get_logger

logger = get_logger(__name__)

class TesseractOCREngine(BaseOCREngine):
    async def extract_text(self, file_path: str) -> str:
        logger.info("Starting OCR extraction with Tesseract")
        logger.debug("File path received for OCR: %s", file_path)

        text = ""

        try:
            # Handle PDF files
            if file_path.lower().endswith(".pdf"):
                logger.info("Detected PDF file, converting to images")
                pages = convert_from_path(file_path)
                logger.debug("Total pages detected: %d", len(pages))

                for idx, page in enumerate(pages, start=1):
                    page_text = pytesseract.image_to_string(page)
                    logger.debug("Extracted text from page %d: %s", idx, page_text[:200])
                    text += page_text

            else:
                # Handle image files
                logger.info("Detected image file, running OCR")
                img = Image.open(file_path)
                text = pytesseract.image_to_string(img)
                logger.debug("Extracted text snippet: %s", text[:300])

        except Exception as e:
            logger.error("Error during OCR extraction: %s", str(e), exc_info=True)
            raise

        logger.info("OCR extraction completed successfully")
        return text
