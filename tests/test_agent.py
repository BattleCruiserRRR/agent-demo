from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "ok"
    assert body["agent"] == "demo-agent"


def test_metadata():
    resp = client.get("/metadata")
    assert resp.status_code == 200
    body = resp.json()
    assert body["name"] == "demo-agent"
    assert "/invoke" == body["endpoints"]["invoke"]


def test_invoke():
    resp = client.post("/invoke", json={"message": "test"})
    assert resp.status_code == 200
    body = resp.json()
    assert body["agent"] == "demo-agent"
    assert body["input"] == "test"
    assert "hello" in body["output"]


def test_metrics():
    resp = client.get("/metrics")
    assert resp.status_code == 200
    assert "http_requests_total" in resp.text or "python_info" in resp.text
