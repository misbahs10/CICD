
# JSON module import kar rahe hain.
# Iska use Python dictionary ko JSON string mein convert karne ke liye hoga.
import json

# SimpleNamespace import kar rahe hain.
# Is se hum simple objects create kar sakte hain jin main attributes hon.
# Hum isay fake Groq API response banane ke liye use karenge.
from types import SimpleNamespace

# FastAPI ka TestClient import kar rahe hain.
# Iski help se API endpoints ko HTTP requests send karke test kar sakte hain.
# Iske liye actual server start karne ki zaroorat nahi hoti.
from fastapi.testclient import TestClient

# NoticeLens AI ka main application module import kar rahe hain.
# Is module mein FastAPI app aur Groq client defined hain.
import app.main as main


# TestClient ka object create kar rahe hain.
# main.app hamari FastAPI application hai.
# Ab hum is client se API endpoints test kar sakte hain.
client = TestClient(main.app)


# Fake AI response define kar rahe hain.
# Tests mein actual Groq API response ki jagah isi data ko use karenge.
MOCK_RESPONSE = {

    # Notice ka short summary.
    "summary": "Final project submission deadline is 30 December 2026.",

    # Notice ki important information ki list.
    "important_points": [
        "Deadline: 30 December 2026",
        "Submission method: online portal"
    ],

    # Notice mein jo information missing hai.
    "missing_information": [
        "Portal URL",
        "Time zone"
    ],

    # Confusing statements ki list.
    # Empty list ka matlab koi confusing statement identify nahi hui.
    "confusing_statements": [],

    # Notice ki clarity score.
    # Iski valid range 0 se 100 hai.
    "clarity_score": 90,

    # AI ke improved notice ka example.
    "improved_notice": "Submit your project by 30 December 2026."
}


# Fake Groq client class create kar rahe hain.
# Iska purpose actual Groq API ko call kiye baghair
# application ke AI response handling ko test karna hai.
class MockGroqClient:

    # Chat class actual Groq client ke chat interface ko simulate karti hai.
    class Chat:

        # Completions class chat completion API ko simulate karti hai.
        class Completions:

            # create() method actual Groq API ke create() method
            # ki tarah behave karega.
            # **kwargs API ko send hone wale arguments receive karta hai.
            def create(self, **kwargs):

                # Fake response return kar rahe hain.
                return SimpleNamespace(

                    # choices list mein generated response hota hai.
                    choices=[

                        # Pehli choice ka message create kar rahe hain.
                        SimpleNamespace(
                            message=SimpleNamespace(

                            # message ka content JSON string hoga.
                            # json.dumps() dictionary ko JSON string banata hai.
                            content=json.dumps(MOCK_RESPONSE)
                            )
                        )
                    ]
                )

        # Chat class ka constructor.
        # Completions ka object create karta hai.
        def __init__(self):
            self.completions = self.Completions()

    # MockGroqClient ka constructor.
    # Chat ka object create karta hai.
    def __init__(self):
        self.chat = self.Chat()


# TEST 1: Home endpoint test.
# Check karte hain ke root endpoint properly respond kar raha hai.
def test_home():

    # Root URL "/" par GET request send kar rahe hain.
    response = client.get("/")

    # Check karte hain ke HTTP status code 200 hai.
    # 200 ka matlab request successfully process hui.
    assert response.status_code == 200

    # Response JSON mein status ki value "running" honi chahiye.
    assert response.json()["status"] == "running"


# TEST 2: Health check endpoint test.
# Check karte hain ke health endpoint healthy response return karta hai.
def test_health():

    # "/health" endpoint par GET request send kar rahe hain.
    response = client.get("/health")

    # Successful HTTP response verify kar rahe hain.
    assert response.status_code == 200

    # JSON response ka status "healthy" hona chahiye.
    assert response.json()["status"] == "healthy"


# TEST 3: Invalid notice test.
# Check karte hain ke chhota notice reject ho raha hai.
def test_invalid_notice():

    # "/analyze" endpoint par POST request send kar rahe hain.
    response = client.post(

        # API ka endpoint.
        "/analyze",

        # JSON request body.
        # "Too short" ki length 20 characters se kam hai.
        # Isliye Pydantic validation fail honi chahiye.
        json={"notice": "Too short"}
    )

    # HTTP 422 verify kar rahe hain.
    # 422 ka matlab request data validation fail hui.
    assert response.status_code == 422


# TEST 4: Successful notice analysis test.
# Check karte hain ke valid notice successfully analyze hota hai.
# monkeypatch pytest ka fixture hai jo temporary changes allow karta hai.
def test_analyze_notice_success(monkeypatch):

    # main module ke original Groq client ko temporarily replace kar rahe hain.
    monkeypatch.setattr(

        # Jis module mein variable defined hai.
        main,

        # Replace kiya jane wala variable.
        "client",

        # Fake Groq client ka object.
        MockGroqClient()
    )

    # Notice analysis endpoint par POST request send kar rahe hain.
    response = client.post(

        # Endpoint path.
        "/analyze",

        # Valid notice JSON format mein send kar rahe hain.
        json={

            # Notice 20 se zyada aur 5000 se kam characters ka hai.
            "notice": (
                "All students must submit their final project "
                "by 30 December 2026 through the online portal."
            )
        }
    )

    # Check kar rahe hain ke analysis successful hui.
    assert response.status_code == 200

    # API response ko Python dictionary mein convert kar rahe hain.
    data = response.json()

    # Summary ko expected mock summary se compare kar rahe hain.
    assert data["summary"] == MOCK_RESPONSE["summary"]

    # Clarity score 90 honi chahiye.
    assert data["clarity_score"] == 90

    # Important points ka data type list hona chahiye.
    assert isinstance(data["important_points"], list)

    # Response mein improved_notice field available honi chahiye.
    assert "improved_notice" in data


# TEST 5: Notice analysis failure test.
# Check karte hain ke Groq API failure ki situation mein
# application proper HTTP 502 error return karti hai.
def test_analyze_notice_failure(monkeypatch):

    # Fake client create kar rahe hain jo API failure simulate karega.
    class FailingClient:

        # Chat interface simulate kar rahe hain.
        class Chat:

            # Completions interface simulate kar rahe hain.
            class Completions:

                # create() call hone par intentionally error raise hoga.
                def create(self, **kwargs):

                    # RuntimeError fake API failure represent karta hai.
                    raise RuntimeError("Mock API failure")

            # Completions object initialize kar rahe hain.
            def __init__(self):
                self.completions = self.Completions()

        # Chat object initialize kar rahe hain.
        def __init__(self):
            self.chat = self.Chat()

    # Original Groq client ko temporarily failing client se replace kar rahe hain.
    monkeypatch.setattr(

        # Main application module.
        main,

        # Replace hone wala variable.
        "client",

        # Failing client ka object.
        FailingClient()
    )

    # Valid notice ke saath analysis request send kar rahe hain.
    # Notice valid hai, isliye input validation pass honi chahiye.
    # Failure AI API call ke waqt simulate hogi.
    response = client.post(

        # Analysis endpoint.
        "/analyze",

        # Valid JSON request body.
        json={

            # Notice text.
            "notice": (
                "All students must submit their final project "
                "by 30 December 2026 through the online portal."
            )
        }
    )

    # Check karte hain ke API HTTP 502 return kar rahi hai.
    assert response.status_code == 502

    # Error response ka message bhi verify kar rahe hain.
    assert response.json()["detail"] == "Unable to analyze notice."
