# app/strategies/receipt_parser_strategies/base_receipt_parser.py

from abc import ABC, abstractmethod
from typing import Dict

class BaseReceiptParser(ABC):
    @abstractmethod
    def parse(self, ocr_text: str) -> Dict[str, str]:
        """
        Parse the given OCR text and return a dictionary
        of extracted fields.
        """
        pass
