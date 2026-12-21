from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from app.schemas import AssessmentRequest
from app.risk_engine import assess
from app.risk_catalog import QUESTIONS, RISK_DOMAINS

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
LEGACY_STATIC_DIR = BASE_DIR / "staric"
if not STATIC_DIR.exists() and LEGACY_STATIC_DIR.exists():
    STATIC_DIR = LEGACY_STATIC_DIR

app = FastAPI(
    title="GUARDIA IA",
    description="Plataforma de evaluación documentada de riesgos de sistemas de IA.",
    version="0.2.0",
    docs_url="/docs",
    redoc_url="/redoc",
)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/health")
def health():
    return {"status": "ok", "project": "GUARDIA IA", "version": "0.2.0"}

@app.get("/", response_class=HTMLResponse)
def home():
    index = STATIC_DIR / "index.html"
    if not index.is_file():
        raise HTTPException(status_code=500, detail="No se encontró la interfaz web.")
    return index.read_text(encoding="utf-8")

@app.get("/api/domains")
def domains():
    return {"domains": RISK_DOMAINS}

@app.get("/api/questions")
def questions():
    return {"questions": QUESTIONS}

@app.post("/api/assess")
def create_assessment(payload: AssessmentRequest):
    try:
        return assess(payload)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
