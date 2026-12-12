from datetime import datetime
from pathlib import Path
from flask import Blueprint, current_app, render_template, request, jsonify
from database.db import db
from database.models import Person
from recognition.detector import detect_faces
from recognition.encoder import save_face_sample

registration_bp = Blueprint("registration", __name__)

@registration_bp.get("/register")
def register_page():
    return render_template("register.html")

@registration_bp.post("/api/register")
def register_person():
    name = request.form.get("full_name", "").strip()
    code = request.form.get("person_code", "").strip()
    consent = request.form.get("consent") == "yes"
    if not name or not code:
        return jsonify(ok=False, error="Enter the person's name and unique ID."), 400
    if not consent:
        return jsonify(ok=False, error="Explicit consent is required before capture."), 400
    if Person.query.filter_by(person_code=code).first():
        return jsonify(ok=False, error="That unique ID is already registered."), 409
    image = request.files.get("image")
    if not image:
        return jsonify(ok=False, error="Capture a camera image first."), 400
    try:
        faces = detect_faces(image.read(), current_app.config["MIN_FACE_SIZE"])
    except Exception as exc:
        return jsonify(ok=False, error=str(exc)), 400
    if len(faces) != 1:
        return jsonify(ok=False, error="Please capture exactly one clear face."), 400

    person = Person(person_code=code, full_name=name, consent_given=True,
                    consent_at=datetime.utcnow(), samples_count=1)
    db.session.add(person)
    db.session.flush()
    folder = Path(current_app.config["FACE_DATA_DIR"]) / str(person.id)
    save_face_sample(faces[0], folder / "sample_1.png")
    db.session.commit()
    return jsonify(ok=True, message=f"{name} registered. Capture more samples in varied lighting by registering additional samples in a future update.")
