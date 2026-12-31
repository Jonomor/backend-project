import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    DEBUG = False
    TESTING = False
    JWT_SECRET = os.getenv("JWT_SECRET")
    APP_LABEL = os.getenv("APP_LABEL", "default-label")


class DevelopmentConfig(Config):
    DEBUG = True
    ENV_NAME = "development"
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///dev.db")


class TestingConfig(Config):
    TESTING = True
    ENV_NAME = "testing"
    SQLALCHEMY_DATABASE_URI = os.environ["DATABASE_URL"]
    JWT_SECRET = os.environ["JWT_SECRET"]


class ProductionConfig(Config):
    DEBUG = False
    ENV_NAME = "production"
    SQLALCHEMY_DATABASE_URI = os.environ["DATABASE_URL"]
    JWT_SECRET = os.environ["JWT_SECRET"]
