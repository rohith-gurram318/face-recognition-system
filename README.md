# FACE AI — Consent-based local face recognition demo

A local Flask application for voluntary enrollment, face detection, recognition of enrolled participants, and attendance logging.

## Requirements
- Windows 10/11
- Python 3.12 recommended
- VS Code

## Setup (Command Prompt)
```cmd
cd /d C:\projects\face_recognition_system
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

If the virtual environment already exists, only activate it; do not recreate it.

## Important
- This is a local educational prototype, not a production identity/security system.
- Only enroll people who have explicitly agreed to participate.
- Explain the purpose and retention period before capturing samples.
- Do not use this for covert monitoring, access control, policing, employment decisions, or other high-impact decisions.
- A face match can be wrong. Always provide manual verification and a non-biometric alternative.
- Recognition uses OpenCV's LBPH algorithm and a configurable distance threshold. Calibrate it with varied lighting and test subjects; the default is intentionally conservative but is not a guarantee.
- Raw face samples are stored locally in `data/faces/`. Restrict access to this folder and delete samples when consent is withdrawn.
- `.env`, database, and biometric data are excluded from Git by `.gitignore`.
- The development server has debug enabled. Do not expose it to the public internet.
