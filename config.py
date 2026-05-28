import os
from dotenv import load_dotenv

# Load variables from the root .env file
load_dotenv()

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
    # Disables overhead performance tracking
    SQLALCHEMY_TRACK_MODIFICATIONS = False 