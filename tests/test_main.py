from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_read_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json() == {"message": "Hello from basic-fastapi"}


def test_create_and_read_item():
    doc = {"id": 1, "name": "Widget", "description": "A test widget"}
    r = client.post("/items", json=doc)
    assert r.status_code == 200
    assert r.json() == doc

    r2 = client.get("/items/1")
    assert r2.status_code == 200
    assert r2.json() == doc


def test_create_duplicate_returns_400():
    # Item with id 1 already exists from previous test
    doc = {"id": 1, "name": "Widget", "description": "A test widget"}
    r = client.post("/items", json=doc)
    assert r.status_code == 400
