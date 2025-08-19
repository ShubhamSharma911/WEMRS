# app/repositories/upload_repository.py

from sqlalchemy import text

class UploadRepository:
    def __init__(self, db):
        self.db = db

    def save_file_record(self, user_id: int, file_path: str, expense_type_id: int = 1, amount: float = 0.0, description: str = None):
        query = text("""
            INSERT INTO expense_receipts (
                user_id,
                expense_type_id,
                amount,
                receipt_file_path,
                description,
                uploaded_at,
                updated_at
            )
            VALUES (
                :user_id,
                :expense_type_id,
                :amount,
                :receipt_file_path,
                :description,
                NOW(),
                NOW()
            )
            RETURNING id
        """)
        result = self.db.execute(query, {
            "user_id": user_id,
            "expense_type_id": expense_type_id,
            "amount": amount,
            "receipt_file_path": file_path,
            "description": description
        })
        receipt_id = result.scalar_one()
        self.db.commit()
        return receipt_id

    def update_extracted_data(self, receipt_id: int, extracted: dict):
        query = text("""
            UPDATE expense_receipts
            SET amount = COALESCE(:amount, amount),
                description = COALESCE(:description, description),
                updated_at = NOW()
            WHERE id = :receipt_id
        """)
        self.db.execute(query, {
            "amount": extracted.get("amount"),
            "description": extracted.get("vendor"),  # example: vendor into description
            "receipt_id": receipt_id
        })
        self.db.commit()
