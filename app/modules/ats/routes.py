from fastapi import APIRouter, UploadFile, File, Form
import os
import uuid
from enum import Enum

from app.agent.ats_agent import run_agent

router = APIRouter(prefix="/ats", tags=["ATS"])
UPLOAD_DIR = "/tmp/cv_uploads"

class CvProcessorMode(str, Enum):
    SAFE = "safe"
    AUGMENT = "augment"
    EMBELLISH = "embellish"

@router.post("/process")
async def process_cv(
    file: UploadFile = File(...),
    jd: str = Form(...),
    mode: CvProcessorMode = Form(...),
):
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_ext = os.path.splitext(file.filename)[1]
    filename = f"{uuid.uuid4()}{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    try:
        result = await run_agent(cv_path=file_path, jd_text=jd, mode=mode)
        return result
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
