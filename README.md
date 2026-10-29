# 🎓 AI College Assistant

An AI-powered College Assistant built with **Python, Flask, and LangChain**. This project aims to answer college-related questions, retrieve information from college documents using Retrieval-Augmented Generation (RAG), and explore the development of intelligent chatbots and AI applications.

The project is being developed as a practical learning experience in **Applied AI Engineering and Backend Development**.

## 🎯 Project Goals

- Build a REST API using Flask.
- Integrate Large Language Models (LLMs) using LangChain.
- Develop an AI chatbot that answers college-related questions.
- Implement Retrieval-Augmented Generation (RAG) to answer questions using college documents.
- Learn document processing, text embeddings, and vector search.
- Practice API development, error handling, and automated testing.
- Explore integration between Python AI services and NestJS backends.

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend API framework |
| LangChain | LLM application development |
| LangChain OpenAI | Integration with OpenAI models |
| python-dotenv | Environment variable management |
| Requests | HTTP communication with other services |
| Pytest | Automated testing |
| PyPDF | PDF document processing for RAG |
| FAISS | Vector similarity search for document retrieval |

*Some technologies will be introduced as the project progresses.*

## 📁 Project Structure

```text
AI-College-Assistant/
│
├── .venv/                    # Python virtual environment
├── .vscode/                  # VS Code workspace settings
│
├── app/                      # Main application package
│   ├── __init__.py            # Flask application initialization
│   ├── routes.py              # API endpoints
│   │
│   └── services/
│       ├── __init__.py
│       └── ai_service.py      # AI-related business logic
│
├── documents/                # College documents for RAG
│
├── tests/                    # Automated tests
│   └── test_routes.py
│
├── .env                      # Local environment variables
├── .env.example              # Example environment configuration
├── .gitignore                # Files excluded from Git
├── requirements.txt          # Python dependencies
├── run.py                    # Application entry point
└── README.md                 # Project documentation
```

## ⚙️ Prerequisites

Before running the project, install:

- Python 3.11 or another version compatible with the selected dependencies.
- Visual Studio Code (recommended).
- Git (optional, but recommended for version control).

Check your Python installation:

```bash
python --version
```

## 🚀 Getting Started

### 1. Clone the Repository

If you have already cloned this repository, skip this step.

```bash
git clone <your-repository-url>
cd AI-College-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

### 4. Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root.

Add your API key when you are ready to integrate an OpenAI model:

```env
OPENAI_API_KEY=your_api_key_here
```

You do not need an API key to build and test the initial Flask endpoints.

**Security:** Never commit your `.env` file or expose API keys in source code or public repositories.

### 6. Run the Application

Once `run.py` and the Flask application have been implemented, start the development server:

```bash
python run.py
```

The local API will typically be available at:

```text
http://127.0.0.1:5000
```

The exact endpoints will depend on the routes implemented in the application.

## 🧠 Planned Features

### Phase 1: Flask API
- Create the Flask application.
- Implement API routes.
- Handle JSON requests and responses.
- Validate incoming requests.
- Implement error handling.

### Phase 2: AI Integration
- Integrate an LLM using LangChain.
- Build prompt templates.
- Generate answers to user questions.
- Handle model API errors and timeouts.

### Phase 3: Retrieval-Augmented