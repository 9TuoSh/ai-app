import pytest
import main
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

@pytest.fixture(autouse=True)
def fake_llm(monkeypatch):
    monkeypatch.setattr(main, "ask_llm", lambda message: f"收到: {message}")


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


def test_chat_passes_trimmed_message_to_llm(monkeypatch):
    received = []

    def fake_llm(message):
        received.append(message)
        return "模拟回答"

    monkeypatch.setattr(main, "ask_llm", fake_llm)

    r = client.post("/chat", json={"message": "  你好  "})

    assert r.status_code == 200
    assert r.json() == {"answer": "模拟回答"}
    assert received == ["你好"]