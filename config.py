from dotenv import load_dotenv
import os
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
MAX_FILE_SIZE=30*1024*1024
UPLOAD_FOLDER="uploads"