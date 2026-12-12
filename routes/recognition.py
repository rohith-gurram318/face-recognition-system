from datetime import date
from flask import Blueprint, current_app, render_template, request, jsonify
from database.db import db
from database.models import Person, Attendance
from recognition.detector import detect_faces
from recognition.matcher import recognize_face

recognition_bp = Blueprint("recognition", __name__)

@recognition_bp.get("/recognition")
def recognition_page():
    return render_template("recognize.html")

@recognition_bp.post("/api/recognize")
def recognize():
    image = request.files.get("image")
    if not image:
        return jsonify(ok=False, error="Capture a camera image first."), 400
    try:
        faces = detect_faces(image.read(), current_app.config["MIN_FACE_SIZE"])
        if len(faces) != 1:
            return jsonify(ok=True, match="Unknown Person", message="Show exactly one face to the camera.")
        label, distance = recognize_face(faces[0], current_app.config["FACE_DATA_DIR"],
                                         current_app.config["FACE_MATCH_THRESHOLD"])
    except Exception as exc:
        return jsonify(ok=False, error=str(exc)), 400
    if label is None:
        return jsonify(ok=True, match="Unknown Person", distance=distance)
    person = db.session.get(Person, label)
    if not person or not person.consent_given:
        return jsonify(ok=True, match="Unknown Person")
    existing = Attendance.query.filter_by(person_id=person.id, attendance_date=date.today()).first()
    if not existing:
        db.session.add(Attendance(person_id=person.id))
        db.session.commit()
    return jsonify(ok=True, match=person.full_name, person_code=person.person_code,
                   distance=distance, attendance="already recorded" if existing else "recorded")
