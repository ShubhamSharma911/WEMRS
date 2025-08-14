# app/factories/parser_factory.py
from app.strategies.receipt_parser_strategies.regex_receipt_parser import RegexReceiptParser
# from .ml_receipt_parser import MLReceiptParser  # future import

class ParserFactory:
    @staticmethod
    def get_parser(parser_type: str):
        parsers = {
            "regex": RegexReceiptParser,
            # "ml": MLReceiptParser
        }
        if parser_type not in parsers:
            raise ValueError(f"Unknown parser type: {parser_type}")
        return parsers[parser_type]()
