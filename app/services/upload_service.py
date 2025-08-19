# app/services/upload_service.py

import os
import uuid
from datetime import datetime
from fastapi import UploadFile, BackgroundTasks
from app.utils.file_utils import save_upload_file
from app.repositories.upload_repository import UploadRepository
from app.services.receipt_service import ReceiptService
from app.utils.logger import get_logger

logger = get_logger(__name__)

class UploadService:
    def __init__(self, db):
        self.db = db
        self.upload_repository = UploadRepository(db)

    async def handle_upload(
        self,
        file: UploadFile,
        user_id: int,
        description: str = None,
        background_tasks: BackgroundTasks = None
    ) -> str:
        logger.debug(f"Starting upload process for user_id={user_id}, file={file.filename}")

        # Generate unique filename with extension
        file_extension = os.path.splitext(file.filename)[1]
        unique_filename = f"{uuid.uuid4().hex}_{int(datetime.utcnow().timestamp())}{file_extension}"
        logger.debug(f"Generated unique filename: {unique_filename}")

        # Save file to disk
        file_path = await save_upload_file(file, unique_filename)
        logger.info(f"File saved to disk at {file_path}")

        # Save metadata in DB
        try:
            receipt_id = self.upload_repository.save_file_record(
                user_id=user_id,
                file_path=file_path,
                expense_type_id=1,    # default for now
                amount=0.0,           # default until parsed
                description=description
            )
            logger.info(f"Saved file metadata in DB with receipt_id={receipt_id}")
        except Exception as e:
            logger.error(f"Error saving file record to DB: {e}", exc_info=True)
            raise

        # Schedule background parsing (OCR + DB update)
        if background_tasks:
            logger.debug(f"Scheduling background receipt parsing for receipt_id={receipt_id}")
            background_tasks.add_task(
                self._run_receipt_service,
                receipt_id,
                file_path
            )

        logger.debug(f"Upload process completed for receipt_id={receipt_id}")
        return unique_filename

    async def _run_receipt_service(self, receipt_id: int, file_path: str):
        """Background task to process receipt"""
        try:
            logger.info(f"Background task started for receipt_id={receipt_id}")
            receipt_service = ReceiptService(self.db)
            await receipt_service.process_and_save(
                receipt_id=receipt_id,
                file_path=file_path,
                upload_repository=self.upload_repository
            )
            logger.info(f"Background task completed for receipt_id={receipt_id}")
        except Exception as e:
            logger.error(f"Background task failed for receipt_id={receipt_id}: {e}", exc_info=True)
