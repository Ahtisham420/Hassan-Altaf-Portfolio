from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from .config import Config

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)

    db.init_app(app)
    migrate.init_app(app, db)

    from .routes.auth import auth_bp
    from .routes.user_progress import progress_bp
    from .routes.recommendations import recommend_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(progress_bp)
    app.register_blueprint(recommend_bp)

    # Create database tables and add sample data
    with app.app_context():
        db.create_all()
        from .models.models import UserProgress
        # Add sample data if database is empty
        if not UserProgress.query.first():
            sample_data = [
                UserProgress(email="john@example.com", course="Python Programming", progress=75),
                UserProgress(email="john@example.com", course="Web Development", progress=45),
                UserProgress(email="john@example.com", course="Data Science", progress=30),
                UserProgress(email="jane@example.com", course="JavaScript", progress=90),
                UserProgress(email="jane@example.com", course="React Development", progress=60),
                # Add a user with generic course names for guaranteed recommendations
                UserProgress(email="recommend@example.com", course="Science", progress=80),
                UserProgress(email="recommend@example.com", course="Love", progress=60),
                UserProgress(email="recommend@example.com", course="Adventure", progress=50),
            ]
            for data in sample_data:
                db.session.add(data)
            db.session.commit()

    return app
