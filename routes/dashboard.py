from flask import Blueprint, render_template
from database.models import Person, Attendance

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.get("/")
def dashboard():
    return render_template("dashboard.html",
        total_users=Person.query.count(),
        consented_users=Person.query.filter_by(consent_given=True).count(),
        attendance_today=Attendance.query.filter_by().count())
