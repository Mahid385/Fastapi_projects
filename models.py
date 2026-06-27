from sqlalchemy import Integer, String, ForeignKey,DateTime
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from data_base import Base

class User(Base):
    __tablename__="users"
    user_id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    user_name:Mapped[str]=mapped_column(String(100))
    email:Mapped[str]=mapped_column(String(200))
    password:Mapped[str]=mapped_column(String(225))
    pdf=relationship(
        "Pdf",
        back_populates="owner"
    )

class Pdf(Base):
    __tablename__="pdfs"
    pdf_id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    pdf_name:Mapped[str]=mapped_column(String(200))
    pdf_size:Mapped[int]=mapped_column(Integer)
    pdf_upload_time=mapped_column(
        DateTime,
        default=datetime.now
    )
    user_id:Mapped[int]=mapped_column(ForeignKey("users.user_id"))
    owner=relationship(
        "User",
        back_populates="pdf"
    )