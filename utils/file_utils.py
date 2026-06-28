import uuid,os
from fastapi import HTTPException
from config import MAX_FILE_SIZE,UPLOAD_FOLDER
def generate_unique_filename(file):
    pdf_id=str(uuid.uuid4())
    
    file_name=f"{pdf_id}_{file.filename}"
    return file_name

async def allowed_file(file):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="file type is invalid"
        )
    content=await file.read()

    if (len(content)>=(MAX_FILE_SIZE)):
        raise HTTPException(
            status_code=400,
            detail="only max 30MB file allowed"
        )
    return content

def save_file(file_name,content):
    file_path=os.path.join(
        UPLOAD_FOLDER,
        file_name
    )
    with open(file_path,"wb") as f:
        f.write(content)
    return file_path