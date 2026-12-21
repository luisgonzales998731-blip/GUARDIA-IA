from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_assessment():
    answers = {
        "security_testing":"yes", "tool_permissions":"yes", "incident_plan":"yes",
        "data_inventory":"yes", "data_controls":"yes", "financial_review":"yes",
        "high_impact_review":"yes", "critical_human":"yes", "provenance":"yes",
        "fairness":"yes", "human_override":"yes", "evaluation":"yes",
        "environment_review":"yes", "accountability":"yes", "worker_impact":"yes"
    }
    response = client.post("/api/assess", json={
        "system_name":"Demo IA", "purpose":"Asistente de preguntas frecuentes para clientes.",
        "answers":answers
    })
    assert response.status_code == 200
    assert response.json()["human_review_required"] is True

def test_rejects_unknown_answer_id():
    response = client.post("/api/assess", json={
        "system_name":"Demo IA", "purpose":"Asistente de preguntas frecuentes para clientes.",
        "answers":{"invented_control":"yes"}
    })
    assert response.status_code == 422
