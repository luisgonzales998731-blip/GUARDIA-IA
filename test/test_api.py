from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def sample_answers(value="yes"):
    return {
        "security_testing": value, "tool_permissions": value, "incident_plan": value,
        "data_inventory": value, "data_controls": value, "financial_review": value,
        "high_impact_review": value, "critical_human": value, "provenance": value,
        "fairness": value, "human_override": value, "evaluation": value,
        "environment_review": value, "accountability": value, "worker_impact": value
    }

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_home_and_static_assets():
    assert client.get("/").status_code == 200
    assert client.get("/static/app.js").status_code == 200
    assert client.get("/static/styles.css").status_code == 200

def test_question_catalog():
    response = client.get("/api/questions")
    assert response.status_code == 200
    assert len(response.json()["questions"]) == 15

def test_assessment_returns_caveats_and_coverage():
    response = client.post("/api/assess", json={
        "system_name": "Demo IA",
        "purpose": "Asistente de preguntas frecuentes para clientes.",
        "answers": sample_answers()
    })
    assert response.status_code == 200
    data = response.json()
    assert data["human_review_required"] is True
    assert data["answer_coverage_percent"] == 100
    assert "no es certificación" in data["interpretation"]

def test_missing_answers_are_unknown_and_reduce_coverage():
    response = client.post("/api/assess", json={
        "system_name": "Demo IA",
        "purpose": "Asistente de preguntas frecuentes para clientes.",
        "answers": {"security_testing": "yes"}
    })
    assert response.status_code == 200
    data = response.json()
    assert data["answer_coverage_percent"] < 100
    missing = [x for x in data["results"] if x["answer"] == "unknown"]
    assert len(missing) == 14

def test_rejects_unknown_answer_id():
    response = client.post("/api/assess", json={
        "system_name": "Demo IA",
        "purpose": "Asistente de preguntas frecuentes para clientes.",
        "answers": {"invented_control": "yes"}
    })
    assert response.status_code == 422

def test_rejects_extra_fields():
    response = client.post("/api/assess", json={
        "system_name": "Demo IA",
        "purpose": "Asistente de preguntas frecuentes para clientes.",
        "answers": sample_answers(),
        "unexpected": "value"
    })
    assert response.status_code == 422
