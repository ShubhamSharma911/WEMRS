# app/services/receipt_service.py

from app.factories.parser_factory import ParserFactory
from app.ocr.tesseract_ocr_engine import TesseractOCREngine
from app.utils.logger import get_logger

logger = get_logger(__name__)

class ReceiptService:
    def __init__(self, db, parser_type="regex"):
        self.parser = ParserFactory.get_parser(parser_type)
        self.db = db
        logger.debug(f"ReceiptService initialized with parser_type={parser_type}")

    async def process_and_save(self, receipt_id: int, file_path: str, upload_repository):
        logger.info(f"Starting OCR and parsing for receipt_id={receipt_id}, file_path={file_path}")

        # Step 1: OCR
        try:
            ocr_engine = TesseractOCREngine()
            text = await ocr_engine.extract_text(file_path)
            logger.debug(f"OCR extraction completed for receipt_id={receipt_id}, chars_extracted={len(text)}")
        except Exception as e:
            logger.error(f"OCR failed for receipt_id={receipt_id}, error={e}")
            raise

        # Step 2: Parse
        try:
            extracted = self.parser.parse(text)
            logger.debug(f"Parsing completed for receipt_id={receipt_id}, extracted={extracted}")
        except Exception as e:
            logger.error(f"Parsing failed for receipt_id={receipt_id}, error={e}")
            raise

        # Step 3: Update DB
        try:
            upload_repository.update_extracted_data(receipt_id, extracted)
            logger.info(f"DB update successful for receipt_id={receipt_id}, extracted_data={extracted}")
        except Exception as e:
            logger.error(f"DB update failed for receipt_id={receipt_id}, error={e}")
            raise

        return extracted
