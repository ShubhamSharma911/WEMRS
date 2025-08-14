# app/strategies/receipt_parser_strategies/regex_receipt_parser.py

from app.strategies.receipt_parser_strategies.base_receipt_parser import BaseReceiptParser
from app.ocr.receipt_patterns import (
    AMOUNT_PATTERN, DATE_PATTERN, VENDOR_PATTERN, BILLED_TO_PATTERN
)

class RegexReceiptParser(BaseReceiptParser):
    def parse(self, text: str) -> dict:
        return {
            "amount": self._extract_amount(text),
            "date": self._extract_date(text),
            "vendor": self._extract_vendor(text),
            "billed_to": self._extract_billed_to(text)
        }

    @staticmethod
    def _extract_amount(text: str):
        match = AMOUNT_PATTERN.search(text)
        return match.group(1) if match else None

    @staticmethod
    def _extract_date(text: str):
        match = DATE_PATTERN.search(text)
        return match.group(1) if match else None

    @staticmethod
    def _extract_vendor(text: str):
        for line in text.split("\n"):
            if VENDOR_PATTERN.match(line.strip()):
                return line.strip()
        return None

    @staticmethod
    def _extract_billed_to(text: str):
        match = BILLED_TO_PATTERN.search(text)
        return match.group(1).strip() if match else None