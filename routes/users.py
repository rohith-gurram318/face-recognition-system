import shutil
from pathlib import Path
from flask import Blueprint, current_app, render_template, redirect, url_for, flash
from database.db import db
from database.models import Person

users_bp = Blueprint("users", __name__)

@users_bp.get("/users")
def users_page():
    return render_template("users.html", people=Person.query.order_by(Person.created_at.desc()).all())

@users_bp.post("/users/<int:person_id>/delete")
def delete_user(person_id):
    person = db.session.get(Person, person_id)
    if person:
        folder = Path(current_app.config["FACE_DATA_DIR"]) / str(person.id)
        shutil.rmtree(folder, ignore_errors=True)
        db.session.delete(person)
        db.session.commit()
        flash("User and local face samples deleted.", "success")
    return redirect(url_for("users.users_page"))
