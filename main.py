from fastapi import FastAPI, Depends, HTTPException, UploadFile, File,Query
import os,uvicorn,pypdf
from pydantic import BaseModel
import uuid
from sqlalchemy.orm import Session
from models import User,Pdf
from data_base import SessionLocal,Base,engine
from sqlalchemy import func
from schemas import RegUser
from config import UPLOAD_FOLDER,MAX_FILE_SIZE
from dependencies import get_db
from routers.user import router as user_router
from routers.pdfs import router as pdf_router
app=FastAPI()





Base.metadata.create_all(bind=engine)


app.include_router(user_router)
app.include_router(pdf_router)

    
if __name__=="__main__":
    uvicorn.run("main:app",reload=True,port=8000,host="127.0.0.1")