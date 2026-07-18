from datetime import datetime
from app.database.connection import db
from fastapi import APIRouter, UploadFile, File
import os
import shutil
from fastapi import Depends
from app.utils.auth import get_current_user


router = APIRouter(
    prefix="/upload",
    tags=["Log Upload"]
)
logs = db.logs

UPLOAD_FOLDER = "app/uploads"

ALLOWED_EXTENSIONS = [".log", ".txt", ".csv", ".json"]


@router.post("/log")
async def upload_log(file: UploadFile = File(...),
    current_user=Depends(get_current_user)):

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        return {"message": "Invalid file type"}

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    file_size = os.path.getsize(file_path)

    log_data = {
        "filename": file.filename,
        "filepath": file_path,
        "filetype": extension,
        "filesize": file_size,
        "uploaded_at": datetime.utcnow(),
        "uploaded_by": current_user["email"]
    }

    result = logs.insert_one(log_data)

    return {
        "message": "Log uploaded successfully",
        "log_id": str(result.inserted_id),
        "filename": file.filename
    }