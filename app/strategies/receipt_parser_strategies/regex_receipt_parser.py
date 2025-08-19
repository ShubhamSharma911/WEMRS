from app.utils.logger import get_logger
from app.strategies.receipt_parser_strategies.base_receipt_parser import BaseReceiptParser
from app.ocr.receipt_patterns import (
    AMOUNT_PATTERN, DATE_PATTERN, VENDOR_PATTERN, BILLED_TO_PATTERN
)

logger = get_logger(__name__)

class RegexReceiptParser(BaseReceiptParser):
    def parse(self, text: str) -> dict:
        logger.info("Starting regex-based receipt parsing")
        logger.debug("Parsing text snippet (first 200 chars): %s", (text[:200] if text else None))

        amount = self._extract_amount(text)
        date = self._extract_date(text)
        vendor = self._extract_vendor(text)
        billed_to = self._extract_billed_to(text)

        logger.info(
            "Parsed receipt data: amount=%s, date=%s, vendor=%s, billed_to=%s",
            amount, date, vendor, billed_to
        )

        return {
            "amount": amount,
            "date": date,
            "vendor": vendor,
            "billed_to": billed_to
        }

    @staticmethod
    def _extract_amount(text: str):
        matches = AMOUNT_PATTERN.findall(text)
        if matches:
            try:
                # Remove commas and convert to float for comparison
                amounts = [float(m.replace(",", "")) for m in matches]
                max_amount = str(max(amounts))
                logger.debug("Extracted amount (max from matches): %s", max_amount)
                return max_amount
            except Exception as e:
                logger.warning("Error parsing amounts: %s", e)
        logger.debug("No valid amount found")
        return None

    @staticmethod
    def _extract_date(text: str):
        match = DATE_PATTERN.search(text)
        value = match.group(1) if match else None
        logger.debug("Extracted date: %s", value)
        return value

    @staticmethod
    def _extract_vendor(text: str):
        for line in text.split("\n"):
            line_stripped = line.strip()
            if VENDOR_PATTERN.match(line_stripped):
                logger.debug("Extracted vendor: %s", line_stripped)
                return line_stripped
        logger.debug("Vendor not found in text")
        return None

    @staticmethod
    def _extract_billed_to(text: str):
        match = BILLED_TO_PATTERN.search(text)
        value = match.group(1).strip() if match else None
        logger.debug("Extracted billed_to: %s", value)
        return value
