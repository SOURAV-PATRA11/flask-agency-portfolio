import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-this-development-secret")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{BASE_DIR / 'instance' / 'agency.db'}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    BRAND_NAME = os.environ.get("BRAND_NAME", "Your Agency")
    ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "ChangeMe123!")
    UPLOAD_FOLDER = str(BASE_DIR / "static" / "uploads")
