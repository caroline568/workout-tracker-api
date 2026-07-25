from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

from config import Config

db = SQLAlchemy()
migrate = Migrate()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    # Import models here so Flask-Migrate can detect them.
    from app import models  # noqa: F401

    from app.routes.workouts import workouts_bp
    from app.routes.exercises import exercises_bp

    app.register_blueprint(workouts_bp)
    app.register_blueprint(exercises_bp)

    @app.route("/")
    def index():
        return {"message": "Workout Tracker API is running."}

    return app
