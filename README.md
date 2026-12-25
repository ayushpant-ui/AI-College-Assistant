<h1 align="center">AI College Assistant 🎓</h1>

<p align="center">
  An AI-powered college assistant built with Python, FastAPI, LangChain, and RAG.
</p>

<p align="center">
  <img alt="Status" src="https://img.shields.io/badge/status-in%20development-orange" />
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white" />
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white" />
  <img alt="LangChain" src="https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white" />
  <img alt="OpenAI" src="https://img.shields.io/badge/OpenAI-412991?logo=openai&logoColor=white" />
  <img alt="FAISS" src="https://img.shields.io/badge/FAISS-0467DF?logo=meta&logoColor=white" />
  <img alt="Pytest" src="https://img.shields.io/badge/Pytest-0A9EDC?logo=pytest&logoColor=white" />
</p>

---

<!-- Uncomment and update path once you have a demo image or screenshot
<p align="center">
  <img src="./docs/images/AI-College-Assistant-Demo.png" alt="AI College Assistant demo" width="100%" />
</p>

---
-->

## Overview

This application is an intelligent chatbot designed to answer college-related questions by retrieving context from official college documents using Retrieval-Augmented Generation (RAG). Developed as a practical learning project in **Applied AI Engineering and Backend Development**, it explores REST API design, LLM orchestration, vector similarity search, and integration between Python AI services and NestJS backends.

## Features and Status

✅ Done &nbsp;·&nbsp; 🚧 In progress &nbsp;·&nbsp; 📋 Planned

| Feature | Status |
| --- | :---: |
| FastAPI application setup and API routes | 🚧 |
| JSON request validation and error handling | 🚧 |
| LLM integration with LangChain and OpenAI | 📋 |
| Prompt templates and response generation | 📋 |
| PDF document loading and text processing (PyPDF) | 📋 |
| Embeddings and vector similarity search (FAISS) | 📋 |
| Retrieval-Augmented Generation (RAG) pipeline | 📋 |
| Automated testing with Pytest | 📋 |
| Integration with NestJS backend services | 📋 |

## Tech Stack

| Layer | Technology | Purpose |
| --- | --- | --- |
| **Backend & API** | Python | Main programming language |
| | FastAPI | High-performance REST API framework |
| | Requests | HTTP communication with other services |
| **AI & RAG** | LangChain | LLM application framework and orchestration |
| | LangChain OpenAI | Integration with OpenAI models |
| | PyPDF | PDF document processing for RAG |
| | FAISS | Vector similarity search for document retrieval |
| **Configuration** | python-dotenv | Environment variable management |
| **Testing** | Pytest | Automated API and unit testing |
| **Tools** | Git and GitHub | Version control |
| | Visual Studio Code | Development environment |

*Some technologies will be introduced as the project progresses.*

## Architecture

The application follows a modular AI service architecture powered by RAG.

```mermaid
flowchart LR
    Client["Client / NestJS Backend"] -- "REST (JSON query)" --> API

    subgraph Service["AI College Assistant (FastAPI)"]
        API["API Routes"] --> AIService["AI Service (LangChain)"]
        AIService --> Retriever["FAISS Vector Store"]
    end

    Docs[("College PDFs\n(documents/)")] -- "PyPDF & Embeddings" --> Retriever
    AIService <-- "Prompt + Context" --> LLM["OpenAI LLM"]
```

1. **API Layer:** FastAPI handles incoming JSON requests, validation, error handling, and responses.
2. **AI Service:** LangChain manages prompt templates, LLM calls, and orchestration logic.
3. **Document Processing:** PyPDF extracts text from college documents stored in `documents/`.
4. **Vector Store:** FAISS stores text embeddings and retrieves the most relevant context for user queries.
5. **LLM:** OpenAI models generate accurate, context-aware answers grounded in college documents.

## Getting Started

### Prerequisites

- Python 3.11 or later
- Visual Studio Code (recommended)
- Git (recommended)

Check your Python installation:

```bash
python --version
```

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd AI-College-Assistant
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key_here
```

*You do not need an API key to build and test the initial API endpoints.*

> **Security:** Never commit your `.env` file or expose API keys in source code or public repositories.

### 5. Run the application

Start the development server:

```bash
python run.py
```

The local API will typically be available at:

```text
http://127.0.0.1:5000
```

## Project Structure

```text
AI-College-Assistant/
├── .venv/                    # Python virtual environment
├── .vscode/                  # VS Code workspace settings
├── app/                      # Main application package
│   ├── __init__.py           # Application initialization
│   ├── routes.py             # API endpoints
│   └── services/
│       ├── __init__.py
│       └── ai_service.py     # AI and RAG business logic
├── documents/                # College documents (PDFs) for RAG
├── tests/                    # Automated tests
│   └── test_routes.py
├── .env                      # Local environment variables
├── .env.example              # Example environment configuration
├── .gitignore                # Files excluded from Git
├── requirements.txt          # Python dependencies
├── run.py                    # Application entry point
└── README.md                 # Project documentation
```

## Future Improvements

- **Phase 1 — Core API:** Finalize FastAPI routes, request validation, and structured error handling.
- **Phase 2 — AI Integration:** Build reusable prompt templates and handle model API errors/timeouts.
- **Phase 3 — Retrieval-Augmented Generation:** Complete PDF ingestion, chunking, embeddings, and FAISS retrieval.
- **Phase 4 — Ecosystem Integration:** Connect the Python AI service with a NestJS backend.
- Conversation memory for multi-turn Q&A
- Source citations linking answers back to specific PDF pages

## Author

**Ayush Pant**

## License

This project is developed for educational purposes and practical learning in applied AI engineering and backend development.