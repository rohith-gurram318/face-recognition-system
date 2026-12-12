from flask import Blueprint, render_template, current_app

settings_bp = Blueprint("settings", __name__)

@settings_bp.get("/settings")
def settings_page():
    return render_template("settings.html",
        threshold=current_app.config["FACE_MATCH_THRESHOLD"],
        min_face=current_app.config["MIN_FACE_SIZE"])
