# app/ocr/base_ocr_engine.py

from abc import ABC, abstractmethod

class BaseOCREngine(ABC):
    @abstractmethod
    async def extract_text(self, file_path: str) -> str:
        """
        Extract raw text from a receipt file (image or PDF).
        Must be implemented by concrete OCR engines.
        """
        pass
