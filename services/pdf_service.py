def search_user(User,user_id,db):
    user=db.query(User).filter(
            User.user_id==user_id
        ).first()
    return  user

def search_pdf(Pdf,pdf_id,db):
    pdf=db.query(Pdf).filter(
            Pdf.pdf_id==pdf_id
        ).first()
    return pdf

def search_pdf_name(Pdf,pdf_name,db):
    pdf=db.query(Pdf).filter(
            Pdf.pdf_name.ilike(f"%{pdf_name}%")
        ).first()
    return pdf