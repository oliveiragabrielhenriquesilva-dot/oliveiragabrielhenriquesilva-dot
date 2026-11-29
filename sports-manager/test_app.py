from fastapi.testclient import TestClient
from app import create_app

def test_empty():
    with TestClient(create_app()) as client:
        assert client.get("/teams").json() == []

def test_create_and_list():
    with TestClient(create_app()) as client:
        response = client.post("/teams", json={"name": "Equipe Azul"})
        assert response.status_code == 201
        assert client.get("/teams").json() == [response.json()]

def test_duplicate():
    with TestClient(create_app()) as client:
        client.post("/teams", json={"name": "Equipe Azul"})
        assert client.post("/teams", json={"name": "Equipe Azul"}).status_code == 409

def test_blank():
    with TestClient(create_app()) as client:
        assert client.post("/teams", json={"name": " "}).status_code == 422
