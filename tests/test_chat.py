import re
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_chat_endpoint():
    response = client.post(
        "/chat",
        json={"user_message": "hello", "thread_id": None}
    )
    
    assert response.status_code == 200
    data = response.json()
    
    # Assert all required keys exist
    assert "reply" in data
    assert "trace_id" in data
    assert "model" in data
    
    # Assert reply content
    assert data["reply"] == "stubbed response"
    
    # Assert model name
    assert data["model"] == "stub-model-v0"
    
    # Assert trace_id is a non-empty string and looks like a UUID
    assert isinstance(data["trace_id"], str)
    assert len(data["trace_id"]) > 0
    uuid_pattern = re.compile(
        r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$',
        re.IGNORECASE
    )
    assert uuid_pattern.match(data["trace_id"]) is not None
