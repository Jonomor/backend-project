from flask import Flask
from app.extensions import db, migrate
from app.main import main_bp
from config import DevelopmentConfig, TestingConfig, ProductionConfig

config_map = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def create_app(config_name="development"):
    app = Flask(__name__)
    app.config.from_object(config_map[config_name])
    print("APP_LABEL:", app.config["APP_LABEL"])

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(main_bp)

    return app
