# app/services/receipt_service.py
from app.factories.parser_factory import ParserFactory

class ReceiptService:
    def __init__(self, parser_type="regex"):
        self.parser = ParserFactory.get_parser(parser_type)

    def process_receipt(self, text: str):
        return self.parser.parse(text)
