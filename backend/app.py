import os
import re
import sqlite3
import smtplib
from datetime import datetime
from email.message import EmailMessage
from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
DB_PATH = BASE_DIR / "messages.db"

app = Flask(__name__, static_folder=str(STATIC_DIR), static_url_path="/static")
CORS(app)


def get_db_connection():
    """Create a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the messages table if it does not already exist."""
    with get_db_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


init_db()


EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def validate_contact_payload(data):
    """Validate required contact form fields."""
    if not isinstance(data, dict):
        return "Invalid JSON body."

    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip().lower()
    message = str(data.get("message", "")).strip()

    if not name:
        return "Name is required."

    if len(name) < 2:
        return "Name must be at least 2 characters long."

    if not email or not EMAIL_REGEX.match(email):
        return "A valid email address is required."

    if not message:
        return "Message is required."

    if len(message) < 5:
        return "Message must be at least 5 characters long."

    if len(message) > 2000:
        return "Message is too long."

    return {
        "name": name,
        "email": email,
        "message": message,
    }


def send_email_notification(name, email, message):
    """Send an optional SMTP notification if environment variables are present."""
    smtp_host = os.getenv("SMTP_HOST")
    smtp_port = os.getenv("SMTP_PORT", "587")
    smtp_user = os.getenv("SMTP_USER")
    smtp_password = os.getenv("SMTP_PASSWORD")
    smtp_from = os.getenv("SMTP_FROM")
    smtp_to = os.getenv("SMTP_TO")

    if not all([smtp_host, smtp_user, smtp_password, smtp_from, smtp_to]):
        app.logger.warning(
            "SMTP email notification skipped because SMTP_* environment settings are not configured."
        )
        return False

    try:
        msg = EmailMessage()
        msg["Subject"] = f"Portfolio contact message from {name}"
        msg["From"] = smtp_from
        msg["To"] = smtp_to
        msg.set_content(
            f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"
        )

        server = smtplib.SMTP(smtp_host, int(smtp_port))
        server.starttls()
        server.login(smtp_user, smtp_password)
        server.send_message(msg)
        server.quit()
        return True
    except Exception as exc:
        app.logger.warning("SMTP email notification failed: %s", exc)
        return False


@app.route("/api/contact", methods=["POST"])
def contact():
    """Receive a portfolio contact message and save it to SQLite."""
    data = request.get_json(silent=True)
    payload = validate_contact_payload(data)

    if isinstance(payload, str):
        return jsonify({"message": payload}), 400

    name = payload["name"]
    email = payload["email"]
    message = payload["message"]

    try:
        with get_db_connection() as conn:
            conn.execute(
                "INSERT INTO messages (name, email, message, created_at) VALUES (?, ?, ?, ?)",
                (name, email, message, datetime.utcnow().isoformat(" ")),
            )
            conn.commit()
    except sqlite3.Error as exc:
        app.logger.error("Database insert failed: %s", exc)
        return jsonify({"message": "Sorry, the message could not be saved."}), 500

    email_sent = send_email_notification(name, email, message)

    if email_sent:
        response_message = "Thank you, your message has been submitted."
    else:
        response_message = (
            "Thank you, your message has been saved locally. "
            "Email delivery is not configured on this server."
        )

    return jsonify({"message": response_message}), 201


@app.route("/api/resume", methods=["GET"])
def download_resume():
    """Serve a PDF resume file for download."""
    resume_file = "resume.pdf"
    try:
        return send_from_directory(STATIC_DIR, resume_file, as_attachment=True)
    except Exception:
        return jsonify({"message": "Resume file could not be found."}), 404


@app.route("/api/projects", methods=["GET"])
def get_projects():
    """Return project data for the frontend portfolio."""
    projects = [
        {
            "title": "AnswerEvaluationEngine-Uptoskills",
            "description": "AI-powered evaluation and answer-processing project published under the UpToSkills portfolio workstream.",
            "tech_stack": ["Python", "AI", "Evaluation"],
            "github_link": "https://github.com/Laxmipriya-Swain/AnswerEvaluationEngine-Uptoskills",
            "demo_link": "https://github.com/Laxmipriya-Swain/AnswerEvaluationEngine-Uptoskills",
            "project_link": "https://github.com/Laxmipriya-Swain/AnswerEvaluationEngine-Uptoskills"
        },
        {
            "title": "Face_Count_Detection",
            "description": "Computer vision project focused on image/computer-vision object counting and analysis workflows.",
            "tech_stack": ["Python", "OpenCV", "Computer Vision"],
            "github_link": "https://github.com/Laxmipriya-Swain/Face_Count_Detection",
            "demo_link": "https://github.com/Laxmipriya-Swain/Face_Count_Detection",
            "project_link": "https://github.com/Laxmipriya-Swain/Face_Count_Detection"
        },
        {
            "title": "Idempotent-Operations",
            "description": "Backend-oriented project around safe, repeatable operation design and operational reliability patterns.",
            "tech_stack": ["Python", "Backend", "API"],
            "github_link": "https://github.com/Laxmipriya-Swain/Idempotent-Operations",
            "demo_link": "https://github.com/Laxmipriya-Swain/Idempotent-Operations",
            "project_link": "https://github.com/Laxmipriya-Swain/Idempotent-Operations"
        },
        {
            "title": "intelliview-orchestrator",
            "description": "An intelligent orchestration/research workflow project that aligns with AI automation and software orchestration.",
            "tech_stack": ["Python", "AI", "Automation"],
            "github_link": "https://github.com/Laxmipriya-Swain/intelliview-orchestrator",
            "demo_link": "https://github.com/Laxmipriya-Swain/intelliview-orchestrator",
            "project_link": "https://github.com/Laxmipriya-Swain/intelliview-orchestrator"
        },
        {
            "title": "Python-project",
            "description": "General Python development project covering practical coding and implementation patterns.",
            "tech_stack": ["Python", "Development"],
            "github_link": "https://github.com/Laxmipriya-Swain/Python-project",
            "demo_link": "https://github.com/Laxmipriya-Swain/Python-project",
            "project_link": "https://github.com/Laxmipriya-Swain/Python-project"
        },
        {
            "title": "Symptom-checker",
            "description": "Symptom-checking web/application portfolio project connected to AI-assisted healthcare decision support ideas.",
            "tech_stack": ["Python", "Flask", "AI", "Health"],
            "github_link": "https://github.com/Laxmipriya-Swain/Symptom-checker",
            "demo_link": "https://github.com/Laxmipriya-Swain/Symptom-checker",
            "project_link": "https://github.com/Laxmipriya-Swain/Symptom-checker"
        },
        {
            "title": "VisionFace-AI",
            "description": "Face detection and recognition system built around vision, image processing, and AI detection workflows.",
            "tech_stack": ["Python", "OpenCV", "Computer Vision", "AI"],
            "github_link": "https://github.com/Laxmipriya-Swain/VisionFace-AI",
            "demo_link": "https://github.com/Laxmipriya-Swain/VisionFace-AI",
            "project_link": "https://github.com/Laxmipriya-Swain/VisionFace-AI"
        }
    ]
    return jsonify(projects)


@app.route("/api/certifications", methods=["GET"])
def get_certifications():
    """Return certification data for the portfolio frontend."""
    certifications = [
        {
            "title": "Generative AI",
            "issuer": "Central Tool Room & Training Centre (Govt. of India)",
            "period": "June 2026",
            "serial_no": "4444776",
            "certificate_image": "/static/certificates/genai.jpg",
            "certificate_url": "/static/certificates/genai.jpg",
            "credential_url": "https://www.linkedin.com/in/laxmipriya-swain",
            "category": "GenAI"
        },
        {
            "title": "AI/ML Developer Track",
            "issuer": "Portfolio Credential",
            "period": "2026",
            "serial_no": "AI-ML-01",
            "certificate_image": "/static/certificates/genai.jpg",
            "certificate_url": "/static/certificates/genai.jpg",
            "credential_url": "https://www.linkedin.com/in/laxmipriya-swain",
            "category": "AI/ML"
        }
    ]
    return jsonify(certifications)


@app.route("/api/health", methods=["GET"])
def health():
    """Simple health check endpoint."""
    return jsonify({"status": "ok"})


@app.errorhandler(404)
def page_not_found(error):
    return jsonify({"message": "Route not found."}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({"message": "Something went wrong on the server."}), 500


@app.route("/")
def index():
    """Serve the portfolio frontend from the static folder."""
    return app.send_static_file("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
