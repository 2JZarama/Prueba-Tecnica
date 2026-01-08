import os
from dotenv import load_dotenv

load_dotenv()

ORDS_BASE_URL = os.getenv("ORDS_BASE_URL")
ORDS_USER = os.getenv("ORDS_USER")
ORDS_PASSWORD = os.getenv("ORDS_PASSWORD")