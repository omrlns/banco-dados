import os
from dotenv import load_dotenv

load_dotenv()

mongo_db_infos = {
    "MONGO_URI": os.getenv("MONGO_URI"),
    "DATABASE_NAME": "MarlonDB"
}

