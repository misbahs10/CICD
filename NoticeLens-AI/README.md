# ✨ NoticeLens AI

### Clarity for Every Announcement. Intelligence in Every Detail.

NoticeLens AI is an AI-powered notice analysis application designed to make announcements, official notices, and public communications easier to understand.

It analyzes notices, extracts important information, identifies missing details and confusing statements, evaluates clarity, and generates an improved version using Generative AI.

---

## 📌 Project Overview

Notices and announcements often contain unclear instructions, missing information, or confusing statements. NoticeLens AI helps users understand these communications and improve their quality.

The application uses a FastAPI backend and a Streamlit frontend, powered by Groq's LLM API.

## ✨ Key Features

- **AI-Powered Notice Analysis:** Automatically analyzes submitted notices.
- **Notice Summary:** Generates a concise summary of the notice.
- **Important Points Extraction:** Identifies key information and instructions.
- **Missing Information Detection:** Highlights details that may be missing.
- **Confusing Statements Detection:** Identifies unclear or ambiguous wording.
- **Clarity Score:** Evaluates notice clarity with a score from 0 to 100.
- **Notice Improvement:** Generates a clearer and more professional version of the original notice.
- **REST API:** Provides notice analysis through FastAPI.
- **Interactive Dashboard:** Offers a user-friendly Streamlit interface.

## 🛠️ Technology Stack

| Technology     | Purpose                    |
| -------------- | -------------------------- |
| Python         | Core programming language  |
| FastAPI        | Backend API development    |
| Streamlit      | Interactive frontend       |
| Groq API       | LLM integration            |
| Pydantic       | Data validation            |
| Requests       | Frontend API communication |
| Pytest         | Automated testing          |
| Git & GitHub   | Version control            |
| GitHub Actions | CI workflow                |

## 🏗️ Project Architecture

```text
NoticeLens-AI/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── .streamlit/
│   └── config.toml
│
├── app/
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── tests/
│   └── test_main.py
│
├── .env
├── .gitignore
└── requirements.txt
```

## ⚙️ How It Works

1. The user enters a notice through the Streamlit interface.
2. The frontend sends the notice to the FastAPI backend.
3. The backend processes the request and communicates with the Groq API.
4. The AI model analyzes the notice.
5. The application returns structured analysis results.
6. The frontend displays the analysis and improved notice.

## 📋 Analysis Output

NoticeLens AI generates the following results:

| Output               | Description                            |
| -------------------- | -------------------------------------- |
| Summary              | Short overview of the notice           |
| Important Points     | Key information and instructions       |
| Missing Information  | Details that may be absent             |
| Confusing Statements | Unclear or ambiguous content           |
| Clarity Score        | Notice clarity score (0–100)           |
| Improved Notice      | Refined version of the original notice |

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/misbahs10/CICD.git
```

### 2. Navigate to the Project Directory

```bash
cd CICD/NoticeLens-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the `NoticeLens-AI` directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your actual Groq API key.

**Important:** Never upload your `.env` file or API keys to GitHub.

## ▶️ Run the Application

NoticeLens AI requires the backend and frontend to run separately.

### Start FastAPI Backend

Open the first terminal:

```powershell
uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

### Start Streamlit Frontend

Open a second terminal, activate the virtual environment, and run:

```powershell
streamlit run frontend/app.py
```

The frontend will be available at:

```text
http://localhost:8501
```

## 🔌 API Information

**Endpoint:** `/analyze`

**Method:** `POST`

**Base URL:** `http://127.0.0.1:8000`

The analysis endpoint returns structured information containing:

- `summary`
- `important_points`
- `missing_information`
- `confusing_statements`
- `clarity_score`
- `improved_notice`

For request schemas, response details, and interactive API testing, visit the FastAPI Swagger documentation at `/docs`.

## 🧪 Run Tests

Run the automated test suite using:

```bash
pytest -v
```

## 🔐 Environment & Security

- API credentials are stored in environment variables.
- `.env` files are excluded through `.gitignore`.
- Virtual environments and cache directories are excluded from version control.
- Pydantic is used for request and response validation.

## 🎨 User Interface

NoticeLens AI features a professional New Year's Eve-inspired design with:

- Midnight navy background
- Champagne gold accents
- Elegant typography
- Glassmorphism-inspired components
- Clean and interactive dashboard layout

## 🔮 Future Improvements

- Support for PDF and document uploads.
- Multilingual notice analysis.
- Notice readability and tone analysis.
- Downloadable analysis reports.
- Historical notice analysis.
- Advanced evaluation of AI-generated results.

## 👩‍💻 Developer

**Misbah Sajjad**

Artificial Intelligence & Data Science Student | Python Developer

**GitHub:** [@misbahs10](https://github.com/misbahs10)

**Project Repository:** [CICD – NoticeLens AI](https://github.com/misbahs10/CICD/tree/main/NoticeLens-AI)

---

## 📄 License

This project is developed for educational and portfolio purposes. A formal open-source license can be added to the repository if distribution under specific terms is intended.

---

\<p align="center">   \<b>NoticeLens AI — Making Every Announcement Clearer and Smarter. ✨\</b> \</p>
