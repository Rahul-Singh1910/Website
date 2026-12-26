import os
from datetime import timedelta

class Config:
    _DATABASE_URL = os.environ.get("DATABASE_URL")
    SQLALCHEMY_DATABASE_URI = _DATABASE_URL or "sqlite:///portfolio.db"
    # Supabase/Neon give postgres:// URLs; SQLAlchemy needs postgresql://
    # and we pin the psycopg2 driver explicitly, since newer SQLAlchemy
    # otherwise defaults to the psycopg (v3) driver, which isn't installed.
    if SQLALCHEMY_DATABASE_URI.startswith("postgres://"):
        SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI.replace(
            "postgres://", "postgresql+psycopg2://", 1
        )
    elif SQLALCHEMY_DATABASE_URI.startswith("postgresql://"):
        SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI.replace(
            "postgresql://", "postgresql+psycopg2://", 1
        )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY")
    if not JWT_SECRET_KEY:
        if _DATABASE_URL:
            # DATABASE_URL set means this is pointed at the real (Supabase)
            # database, i.e. a production-like deploy. Refuse to run with
            # a guessable hardcoded secret rather than silently accepting
            # forged admin tokens signed with a publicly-known key.
            raise RuntimeError(
                "JWT_SECRET_KEY environment variable is not set. "
                "Set it (a long random string) before starting the app "
                "against a real database."
            )
        # No DATABASE_URL -> local/dev run against sqlite. Fine to use a
        # throwaway secret here since there's no real data at stake.
        JWT_SECRET_KEY = "dev-only-secret-not-for-production"
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=12)
    CORS_ORIGINS = os.environ.get("CORS_ORIGINS", "http://localhost:5173").split(",")
    # Cap uploads (resume PDFs) at 8 MB.
    MAX_CONTENT_LENGTH = 8 * 1024 * 1024
