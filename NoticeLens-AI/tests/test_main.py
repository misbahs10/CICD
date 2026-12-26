
import json
from types import SimpleNamespace

from fastapi.testclient import TestClient

import app.main as main


client = TestClient(main.app)


MOCK_RESPONSE = {
    "summary": "Final project submission deadline is 30 December 2026.",
    "important_points": [
        "Deadline: 30 December 2026",
        "Submission method: online portal"
    ],
    "missing_information": [
        "Portal URL",
        "Time zone"
    ],
    "confusing_statements": [],
    "clarity_score": 90,
    "improved_notice": "Submit your project by 30 December 2026."
}


class MockGroqClient:

    class Chat:

        class Completions:

            def create(self, **kwargs):
                return SimpleNamespace(
                    choices=[
                        SimpleNamespace(
                            message=SimpleNamespace(
                                content=json.dumps(MOCK_RESPONSE)
                            )
                        )
                    ]
                )

        def __init__(self):
            self.completions = self.Completions()

    def __init__(self):
        self.chat = self.Chat()


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_invalid_notice():
    response = client.post(
        "/analyze",
        json={"notice": "Too short"}
    )

    assert response.status_code == 422


def test_analyze_notice_success(monkeypatch):
    monkeypatch.setattr(
        main,
        "client",
        MockGroqClient()
    )

    response = client.post(
        "/analyze",
        json={
            "notice": (
                "All students must submit their final project "
                "by 30 December 2026 through the online portal."
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["summary"] == MOCK_RESPONSE["summary"]
    assert data["clarity_score"] == 90
    assert isinstance(data["important_points"], list)
    assert "improved_notice" in data


def test_analyze_notice_failure(monkeypatch):

    class FailingClient:

        class Chat:

            class Completions:

                def create(self, **kwargs):
                    raise RuntimeError("Mock API failure")

            def __init__(self):
                self.completions = self.Completions()

        def __init__(self):
            self.chat = self.Chat()

    monkeypatch.setattr(
        main,
        "client",
        FailingClient()
    )

    response = client.post(
        "/analyze",
        json={
            "notice": (
                "All students must submit their final project "
                "by 30 December 2026 through the online portal."
            )
        }
    )

    assert response.status_code == 502
    assert response.json()["detail"] == "Unable to analyze notice."
