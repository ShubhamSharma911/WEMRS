# app/ocr/patterns/receipt_patterns
import re

AMOUNT_PATTERN = re.compile(
    r"(?:Rs\.?|INR|₹)\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})?)",
    re.IGNORECASE
)

DATE_PATTERN = re.compile(
    r"(\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b|\b\d{4}[-/]\d{1,2}[-/]\d{1,2}\b)",
    re.IGNORECASE
)

VENDOR_PATTERN = re.compile(r"^[A-Za-z0-9&.,' -]{3,}$")

BILLED_TO_PATTERN = re.compile(
    r"(?:Billed\s+To|Bill\s+To)[:\s]+(.+)",
    re.IGNORECASE
)