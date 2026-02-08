# 💰 Financial Insight Engine

An enterprise-grade **Retrieval-Augmented Generation (RAG)** application designed to analyze complex financial documents (10-Js, Earnings Reports) and provide AI-powered insights with precise **source citations**.

![Python](https://img.shields.io/badge/Python-3.11-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green) ![Streamlit](https://img.shields.io/badge/Streamlit-1.31-red) ![Docker](https://img.shields.io/badge/Docker-Compose-blue)

## 🚀 Key Features

- **Document Analysis**: Upload multi-page PDF reports and instantly extract knowledge.
- **Source Citations**: Every answer includes exact page references (e.g., `report.pdf (Page 12)`).
- **Local AI Privacy**: Runs entirely offline using **Ollama (Llama 3)**, ensuring sensitive financial data never leaves your infrastructure.
- **Real-time Metrics**: Tracks and displays analysis time for performance monitoring.
- **Microservices Architecture**: Fully containerized setup with separate API, Vector DB, and UI services.

## 🏗️ Architecture

```mermaid
graph LR
    User[User] -->|Uploads PDF / Asks Q| UI[Streamlit Frontend]
    UI -->|REST API| API[FastAPI Backend]
    API -->|Embeddings| DB[(ChromaDB)]
    API -->|Inference| LLM[Ollama (Llama 3)]
    
    subgraph Docker Network
        UI
        API
        DB
    end
    
    LLM -.->|Host Machine| API
```

## 🛠️ Technology Stack

- **Frontend**: Streamlit (Chat UI, File Uploads)
- **Backend**: FastAPI (Rest Endpoints, PDF Processing)
- **Database**: ChromaDB (Vector Store for Embeddings)
- **AI Model**: Ollama (Llama 3)
- **DevOps**: Docker, Docker Compose, Makefile

## 🏁 Getting Started

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [Ollama](https://ollama.com/) (Must be installed and running on host)
  - run `ollama pull llama3`

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/financial-insight-engine.git
    cd financial-insight-engine
    ```

2.  **Start the Application**:
    ```bash
    make up
    # Or: docker-compose up -d --build
    ```

3.  **Access the UI**:
    Open [http://localhost:8501](http://localhost:8501) in your browser.

## 🧪 Testing

The project includes a comprehensive test suite using `pytest`.

```bash
make test
# Runs unit and integration tests inside the container
```

## 📂 Project Structure

```
├── frontend/           # Streamlit UI
├── rag-api/            # FastAPI Backend
│   ├── main.py         # API Endpoints
│   ├── db_utils.py     # Database Logic
│   └── tests/          # Pytest Suite
├── docker-compose.yml  # Container Orchestration
└── Makefile            # Command Shortcuts
```
