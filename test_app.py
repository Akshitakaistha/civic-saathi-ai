import app as a

def test_chat(monkeypatch):
    monkeypatch.setattr(a, "ask_model", lambda h: ("Namaste", []))
    c = a.app.test_client()
    assert c.post("/api/chat", json={"messages": [{"role": "user", "text": "hi"}]}).json["reply"] == "Namaste"
    assert c.post("/api/chat", json={}).status_code == 400
