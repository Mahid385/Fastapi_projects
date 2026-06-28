from pydantic import BaseModel
class RegUser(BaseModel):
    user_name:str
    email:str
    password:str