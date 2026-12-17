import json

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_chat():
    r = client.post("/chat", json={"message": "你好"})
    assert r.status_code == 200
    assert "你好" in r.json()["answer"]


def test_chat_empty_message():
    r = client.post("/chat", json={"message": ""})
    assert r.status_code == 422


def test_chat_missing_message():
    r = client.post("/chat", json={})
    assert r.status_code == 422


def test_chat_extra_message():
    r = client.post("/chat", json={"message": "a" * 2001})
    assert r.status_code == 422


def test_chat_whitespace_only():
    r = client.post("/chat", json={"message": "   "})
    assert r.status_code == 422


def test_chat_message_trimmed():
    r = client.post("/chat", json={"message": " 你好 "})
    assert r.status_code == 200
    assert r.json()["answer"] == "收到: 你好"