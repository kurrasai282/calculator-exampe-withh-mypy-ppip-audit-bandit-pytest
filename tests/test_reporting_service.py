from fastapi.testclient import TestClient
from apps.app5.main import app
from unittest.mock import patch

client = TestClient(app)


def test_health():
    assert client.get("/health").json()["status"] == "ok"


@patch("apps.app5.main.call_service")
def test_report_aggregates_four_services(mock_call):
    mock_call.side_effect = [
        ("addition", {"status": "ok", "result": 30, "summary": "10 + 20 = 30"}),
        ("subtraction", {"status": "ok", "result": -10, "summary": "10 - 20 = -10"}),
        ("multiplication", {"status": "ok", "result": 200, "summary": "10 * 20 = 200"}),
        ("division", {"status": "ok", "result": 0.5, "summary": "10 / 20 = 0.5"}),
    ]
    response = client.post("/report", json={"a": 10, "b": 20})
    assert response.status_code == 200
    assert response.json()["successful_services"] == 4
    assert response.json()["overall_status"] == "complete"
