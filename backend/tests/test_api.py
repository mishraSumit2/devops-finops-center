from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
def test_health(): assert client.get("/health").status_code==200
def test_overview(): r=client.get("/api/overview"); assert r.status_code==200; assert "monthly_cost" in r.json()
def test_costs(): assert client.get("/api/costs/trends?days=30").status_code==200
def test_droplets(): assert client.get("/api/infrastructure/droplets").status_code==200
def test_services(): assert client.get("/api/services").status_code==200
def test_k8s(): assert client.get("/api/kubernetes/pods").status_code==200
def test_docker(): assert client.get("/api/docker/containers").status_code==200
def test_optimization(): assert client.get("/api/optimization").status_code==200
def test_alerts(): assert client.get("/api/alerts").status_code==200
def test_search(): assert client.get("/api/search?q=api").status_code==200
