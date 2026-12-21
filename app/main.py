from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from app.schemas import AssessmentRequest
from app.risk_engine import assess

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(
    title="GUARDIA IA",
    description="Prototipo de evaluación y documentación de riesgos de sistemas de IA.",
    version="0.1.0",
)

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


@app.get("/health")
def health():
    return {"status": "ok", "project": "GUARDIA IA", "version": "0.1.0"}


@app.get("/", response_class=HTMLResponse)
def home():
    return (BASE_DIR / "static" / "index.html").read_text(encoding="utf-8")


@app.get("/api/domains")
def domains():
    from app.risk_catalog import RISK_DOMAINS
    return {"domains": RISK_DOMAINS}


@app.post("/api/assess")
def create_assessment(payload: AssessmentRequest):
    try:
        return assess(payload)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
