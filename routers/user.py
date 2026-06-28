from fastapi import APIRouter
from models import User,Pdf
from schemas import RegUser
from sqlalchemy.orm import Session
from fastapi import Depends,UploadFile,File,HTTPException,Query
from config import UPLOAD_FOLDER,MAX_FILE_SIZE
from dependencies import get_db
from utils.file_utils import generate_unique_filename,allowed_file,save_file
import os
router=APIRouter(
    prefix="/users",
    tags=["Users"]
)
os.makedirs(UPLOAD_FOLDER,exist_ok=True)
@router.post("/register_user")
def reg_user(info:RegUser,db:Session=Depends(get_db)):
    new_user=User(
        user_name=info.user_name,
        email=info.email,
        password=info.password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return{
        "message":"user added successfuly",
        "user_name":new_user.user_name,
        "email":new_user.email
    }

@router.post("/upload_pdf/{user_id}")
async def upload_pdf(user_id:int,file:UploadFile=File(...),db:Session=Depends(get_db)):
    
    content=allowed_file(file)
    
    
    file_name=generate_unique_filename(file)
    file_path=save_file(file_name,content)

    

    new_pdf=Pdf(
        pdf_name=file_name,
        pdf_size=len(content)
    )
    user=db.query(User).filter(
        User.user_id==user_id
    ).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    user.pdf.append(new_pdf)
    db.commit()
    db.refresh(new_pdf)
    
    return {
        "message":"pdf saved successfully",
        "pdf_name":new_pdf.pdf_name,
        "pdf_id":new_pdf.pdf_id,
        "upload_time":new_pdf.pdf_upload_time,
        "size":new_pdf.pdf_size,
        "owner":user.user_name
    }
@router.get("/{user_id}/pdfs")
def multi_pdf(user_id:int,
    page:int=Query(default=1,ge=1),
    limit:int=Query(default=1,ge=1,le=100),
    db:Session=Depends(get_db)
    ):
    offset=(page-1)*limit
    pdf=(
        db.query(Pdf)
        .filter(
            Pdf.user_id==user_id
        )
        .offset(offset)
        .limit(limit)
        .all()
    )
    return {
        "page":page,
        "limit":limit,
        "count":len(pdf),
        "pdf":pdf
    }