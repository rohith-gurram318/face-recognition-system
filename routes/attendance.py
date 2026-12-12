import csv
import io
from flask import Blueprint, Response, render_template
from database.models import Attendance

attendance_bp = Blueprint("attendance", __name__)

@attendance_bp.get("/attendance")
def attendance_page():
    records = Attendance.query.order_by(Attendance.recorded_at.desc()).all()
    return render_template("attendance.html", records=records)

@attendance_bp.get("/attendance/export")
def export_attendance():
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Name", "Person ID", "Date", "Recorded At"])
    for row in Attendance.query.order_by(Attendance.recorded_at.desc()).all():
        writer.writerow([row.person.full_name, row.person.person_code,
                         row.attendance_date.isoformat(), row.recorded_at.isoformat()])
    return Response(output.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=attendance.csv"})
