from fastapi import APIRouter, UploadFile
import shutil

from services.parser import parse_resume

router = APIRouter()

@router.post("/upload-resume")
def upload_resume(file: UploadFile):
    file_path = f"temp_{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    result = parse_resume(file_path)

    return {
        "message" : "Resume is parsed successfully",
        "data" : result
    }
    

