from fastapi import FastAPI, Depends, HTTPException, UploadFile, File,Query
import os,uvicorn,pypdf
from pydantic import BaseModel
import uuid
from sqlalchemy.orm import Session
from models import User,Pdf
from data_base import SessionLocal,Base,engine
from sqlalchemy import func
app=FastAPI()
UPLOAD_FOLDER="uploads"
os.makedirs(UPLOAD_FOLDER,exist_ok=True)



Base.metadata.create_all(bind=engine)
class RegUser(BaseModel):
    user_name:str
    email:str
    password:str

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/user/register_user")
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

@app.post("/user/upload_pdf/{user_id}")
async def upload_pdf(user_id:int,file:UploadFile=File(...),db:Session=Depends(get_db)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="file type is invalid"
        )
    
    content=await file.read()

    if (len(content)>=(30*1024*1024)):
        raise HTTPException(
            status_code=400,
            detail="only max 30MB file allowed"
        )
    
    pdf_id=str(uuid.uuid4())
    
    file_name=f"{pdf_id}_{file.filename}"
    file_path=os.path.join(
        UPLOAD_FOLDER,
        file_name
    )
    with open(file_path,"wb") as f:
        f.write(content)

    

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
@app.get("/pdf/{user_id}/pdfs")
def get_pdf(user_id:int,db:Session=Depends(get_db)):
    user=db.query(User).filter(
        User.user_id==user_id
    ).first()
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
@app.get("/pdf/{pdf_id}")
def find_pdf(pdf_id:int,db:Session=Depends(get_db)):
    pdf=db.query(Pdf).filter(
        Pdf.pdf_id==pdf_id
    ).first()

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
@app.delete("/pdf/delete/{pdf_id}")
def delete_pdf(pdf_id:int,db:Session=Depends(get_db)):
    pdf=db.query(Pdf).filter(
        Pdf.pdf_id==pdf_id
    ).first()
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
@app.get("/pdf/search/{pdf_name}")
def search_pdf(pdf_name:str,db:Session=Depends(get_db)):
    pdf=db.query(Pdf).filter(
        Pdf.pdf_name.ilike(f"%{pdf_name}%")
    ).first()

    if not pdf:
        raise HTTPException(
            status_code=404,
            detail="pdf not found"

        )

    return {
        "pdf":pdf,
        "owner":pdf.owner.user_name
    }
@app.get("/user/{user_id}/pdfs")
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
    
if __name__=="__main__":
    uvicorn.run("main:app",reload=True,port=8000,host="127.0.0.1")