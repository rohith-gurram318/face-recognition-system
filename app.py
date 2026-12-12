from pathlib import Path
from flask import Flask, render_template
from flask_wtf.csrf import CSRFProtect
from config import Config
from database.db import db
from routes.dashboard import dashboard_bp
from routes.registration import registration_bp
from routes.recognition import recognition_bp
from routes.users import users_bp
from routes.attendance import attendance_bp
from routes.settings import settings_bp

BASE_DIR = Path(__file__).resolve().parent

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    (BASE_DIR / "instance").mkdir(exist_ok=True)
    (BASE_DIR / "data").mkdir(exist_ok=True)
    (BASE_DIR / "data" / "faces").mkdir(exist_ok=True)

    db.init_app(app)
    CSRFProtect(app)

    from database import models  # noqa: F401
    with app.app_context():
        db.create_all()

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(registration_bp)
    app.register_blueprint(recognition_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(attendance_bp)
    app.register_blueprint(settings_bp)

    @app.errorhandler(413)
    def too_large(_error):
        return {"ok": False, "error": "Image is too large. Maximum upload size is 5 MB."}, 413

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("placeholder.html", page_title="Page not found",
                               description="The requested page does not exist."), 404

    @app.errorhandler(500)
    def server_error(_error):
        return render_template("placeholder.html", page_title="Something went wrong",
                               description="Check the terminal for the error details."), 500

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
