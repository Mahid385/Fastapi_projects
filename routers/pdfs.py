from sqlalchemy.orm import Session
from fastapi import Depends,HTTPException,APIRouter
from services.pdf_service import search_user,search_pdf,search_pdf_name
from models import User,Pdf
from dependencies import get_db

router = APIRouter(
    prefix="/pdfs",
    tags=["PDFs"]
)
@router.get("/{user_id}/pdfs")
def get_pdf(user_id:int,db:Session=Depends(get_db)):
    user= search_user(User,user_id,db)
    if not user:
        raise HTTPException(
            status_code=404,
            detail="user not found"
        )
    pdfs=user.pdf
    return{
        "message":"pdf extracted successfully",
        "pdfs":pdfs
    }
@router.get("/{pdf_id}")
def find_pdf(pdf_id:int,db:Session=Depends(get_db)):
    pdf=search_pdf(Pdf,pdf_id,db)

    if not pdf:
        raise HTTPException(
            status_code=404,
            detail="Pdf not found"
        )
    
    return{
        "message":"pdf found successfully",
        "pdf_id":pdf.pdf_id,
        "pdf_name":pdf.pdf_name,
        "pdf_size":pdf.pdf_size,
        "pdf_owner":pdf.owner.user_name,
        "Upload_time":pdf.pdf_upload_time
    }
@router.delete("/delete/{pdf_id}")
def delete_pdf(pdf_id:int,db:Session=Depends(get_db)):
    pdf=search_pdf(Pdf,pdf_id,db)
    if not pdf:
        raise HTTPException(
            status_code=404,
            detail="pdf not found"

        )
    db.delete(pdf)
    db.commit()
    return {
        "message":"pdf deleted succcessfully"
    }
@router.get("/search/{pdf_name}")
def search_pdf(pdf_name:str,db:Session=Depends(get_db)):
    pdf=search_pdf_name(Pdf,pdf_name,db)

    if not pdf:
        raise HTTPException(
            status_code=404,
            detail="pdf not found"

        )

    return {
        "pdf":pdf,
        "owner":pdf.owner.user_name
    }