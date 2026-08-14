import os
from datetime import timedelta
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


class Config:

    # ----------------------------
    # Flask
    # ----------------------------
    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "ThisIsMyVeryLongSecretKey@2026"
    )

    DEBUG = True

    # ----------------------------
    # Database
    # ----------------------------
    DATABASE = "database/student.db"

    # ----------------------------
    # JWT
    # ----------------------------
    JWT_SECRET_KEY = os.getenv(
        "JWT_SECRET_KEY",
        SECRET_KEY
    )

    # ----------------------------
    # Session
    # ----------------------------
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SECURE = False      # True when using HTTPS
    SESSION_COOKIE_SAMESITE = "Lax"

    # ----------------------------
    # File Upload
    # ----------------------------
    UPLOAD_FOLDER = "uploads"

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024

    ALLOWED_EXTENSIONS = {
        "pdf",
        "png",
        "jpg",
        "jpeg",
        "docx",
        "xlsx"
    }

    # ----------------------------
    # Email
    # ----------------------------
    MAIL_SERVER = os.getenv("MAIL_SERVER")

    MAIL_PORT = int(os.getenv("MAIL_PORT", 587))

    MAIL_USE_TLS = os.getenv(
        "MAIL_USE_TLS",
        "True"
    ) == "True"

    MAIL_USE_SSL = os.getenv(
        "MAIL_USE_SSL",
        "False"
    ) == "True"

    MAIL_USERNAME = os.getenv("MAIL_USERNAME")

    MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")

    MAIL_DEFAULT_SENDER = MAIL_USERNAME

    # ----------------------------
    # Security
    # ----------------------------
    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_DURATION = timedelta(days=7)