# Portfolio Flask Backend

This project is a beginner-friendly Flask portfolio website that serves a static HTML, CSS, and JavaScript frontend and exposes API routes for portfolio content.

## Project Structure

```text
backend/
  app.py                # Flask application and API routes
  static/               # Static frontend files and downloadable assets
  messages.db           # SQLite database generated at runtime
```

## Run Locally

1. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r backend/requirements.txt
```

3. Start Flask:

```bash
python backend/app.py
```

4. Open the app in your browser:

```text
http://localhost:5000/
```

## Environment Variables

The contact API can optionally send messages by email using SMTP.

```bash
export SMTP_HOST="smtp.gmail.com"
export SMTP_PORT="587"
export SMTP_USER="your-email@example.com"
export SMTP_PASSWORD="your-password"
export SMTP_FROM="your-email@example.com"
export SMTP_TO="your-target-email@example.com"
```

If these variables are not added, the application will still save messages to SQLite.

## API Endpoints

- POST /api/contact
- GET /api/resume
- GET /api/projects
- GET /api/certifications
- GET /api/health
