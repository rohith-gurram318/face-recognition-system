from datetime import datetime, date
from database.db import db

class Person(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    person_code = db.Column(db.String(40), unique=True, nullable=False)
    full_name = db.Column(db.String(120), nullable=False)
    consent_given = db.Column(db.Boolean, default=False, nullable=False)
    consent_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    samples_count = db.Column(db.Integer, default=0, nullable=False)

class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    person_id = db.Column(db.Integer, db.ForeignKey("person.id"), nullable=False)
    attendance_date = db.Column(db.Date, default=date.today, nullable=False)
    recorded_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    person = db.relationship("Person", backref="attendance_records")
    __table_args__ = (db.UniqueConstraint("person_id", "attendance_date", name="uq_person_day"),)
