from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

# Create the FastAPI app. This is the main "brain" of our backend.
app = FastAPI(title="Simple DevOps Dashboard")

# Figure out where our files live on disk.
BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
TEMPLATES_DIR = BASE_DIR / "templates"

# Tell FastAPI where static files (CSS, JS) are.
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# Tell FastAPI where HTML templates are.
templates = Jinja2Templates(directory=TEMPLATES_DIR)

# === EASY TEXT TO CHANGE ===
# Change this message anytime you want to test your CI/CD pipeline.
# After you change it, push to master and watch GitHub Actions deploy it.
DASHBOARD_MESSAGE = "Hello! This is my first DevOps CI/CD pipeline. Version 1."


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    """Show the dashboard web page."""
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"message": DASHBOARD_MESSAGE},
    )


@app.get("/api/message")
def get_message():
    """A simple API endpoint that returns the dashboard message as JSON."""
    return {
        "message": DASHBOARD_MESSAGE,
        "status": "ok",
    }


@app.get("/health")
def health_check():
    """A simple health check endpoint. Useful for monitoring and deployment checks."""
    return {"status": "healthy"}
