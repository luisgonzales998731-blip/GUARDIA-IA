from datetime import datetime, timezone
from uuid import uuid4
from app.risk_catalog import QUESTIONS
from app.schemas import AssessmentRequest

WEIGHTS = {"yes": 0, "partial": 1, "unknown": 2, "no": 3, "not_applicable": None}

def assess(payload: AssessmentRequest):
    known = {q["id"] for q in QUESTIONS}
    unexpected = set(payload.answers) - known
    if unexpected:
        raise ValueError("Identificadores de respuesta no reconocidos: " + ", ".join(sorted(unexpected)))

    results = []
    total = 0
    max_score = 0
    answered = 0
    for q in QUESTIONS:
        answer = payload.answers.get(q["id"], "unknown")
        weight = WEIGHTS[answer]
        if weight is None:
            results.append({
                "question_id": q["id"], "domain": q["domain"], "question": q["question"],
                "answer": answer, "severity": "not_applicable",
                "recommendation": "Documentar la justificación de por qué este control no aplica."
            })
            continue
        answered += 1
        total += weight
        max_score += 3
        if weight >= 2:
            severity = "high"
            recommendation = "No asumir que el control existe. Asignar responsable, obtener evidencia y resolver antes de un despliegue de alto impacto."
        elif weight == 1:
            severity = "medium"
            recommendation = "Completar el control, documentar evidencia y fijar fecha de revisión."
        else:
            severity = "lower"
            recommendation = "Conservar evidencia y revisar periódicamente que el control siga funcionando."
        results.append({
            "question_id": q["id"], "domain": q["domain"], "question": q["question"],
            "answer": answer, "severity": severity, "recommendation": recommendation
        })

    score = round((total / max_score) * 100) if max_score else 0
    coverage = round((answered / len(QUESTIONS)) * 100) if QUESTIONS else 0
    if score >= 60:
        band = "Elevado"
    elif score >= 30:
        band = "Moderado"
    else:
        band = "Inicial"

    return {
        "assessment_id": "GIA-" + uuid4().hex[:12].upper(),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "system": {
            "name": payload.system_name,
            "organization": payload.organization,
            "purpose": payload.purpose,
            "deployment_context": payload.deployment_context,
            "reviewer": payload.reviewer
        },
        "indicative_risk_score": score,
        "indicative_risk_band": band,
        "answer_coverage_percent": coverage,
        "controls_total": len(QUESTIONS),
        "controls_assessed": answered,
        "interpretation": "Resultado orientativo de autoevaluación según respuestas declaradas. No es certificación, auditoría independiente ni predicción de incidentes. Las respuestas sin evidencia deben verificarse.",
        "human_review_required": True,
        "results": results,
        "next_steps": [
            "Verificar cada respuesta con evidencia verificable.",
            "Priorizar hallazgos altos y asignar responsables y fechas.",
            "Justificar los controles marcados como no aplicables.",
            "Consultar especialistas sectoriales y requisitos legales locales.",
            "Repetir la evaluación después de cambios o incidentes."
        ]
    }
