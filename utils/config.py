import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_URL = os.getenv("BASE_URL", "https://petstore.swagger.io/v2")
    REQUEST_TIMEOUT = int(os.getenv("REQ_TIMEOUT", "15"))