# 📊 Financial AI Assistant

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Cohere](https://img.shields.io/badge/Cohere-00C58B?style=for-the-badge&logo=cohere&logoColor=white)](https://cohere.com/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

An intelligent, production-ready conversational assistant designed to perform accurate, grounded financial analysis on corporate 10-K filings. Powered by **FastAPI** on the backend and **Cohere's Command R+** LLM, the system implements Retrieval-Augmented Generation (RAG) directly on verified tabular financial data, strictly avoiding hallucinations.

---

## 🛠️ Architecture & RAG Pipeline

The application leverages a strict RAG context-grounding flow. Instead of relying on parametric knowledge, the assistant uses a prompt template that limits its responses to verified 10-K data.

```mermaid
graph TD
    User([User Client]) -->|1. Chat Message| API[FastAPI Backend /chat]
    API -->|2. Read CSV Data| CSV[(data/raw/filling 10-k.csv)]
    CSV -->|3. Financial Metrics| API
    API -->|4. Build System Prompt + Context| LLM[Cohere API Command R+]
    LLM -->|5. Token Stream| API
    API -->|6. Chunked Stream Response| User
```

### Key Highlights
- **Strict Grounding:** The assistant will not invent numbers, companies, or years. If the question lacks corresponding context in the source data, it gracefully flags the limitation.
- **Real-time Streaming:** Implements FastAPI's `StreamingResponse` for sub-second, token-by-token output delivery to enhance UX.
- **Robust Schema Validation:** Powered by Pydantic models with input bounds to protect against prompt injection or oversized payloads.

---

## 📂 Project Structure

```text
Financial-AI-Assistant/
├── data/
│   ├── raw/                       # Source financial CSV files
│   │   └── filling 10-k.csv       # Verified company metrics (MSFT, AAPL, TSLA)
│   └── processed/                 # Cleaned and generated data
├── notebooks/                     # Exploratory analysis notebooks
│   └── BCG_GenAI_Task1_...        # Jupyter Notebook for exploratory financial data
├── backend/
│   ├── app/
│   │   ├── api/                   # (Future) Nested router hooks
│   │   ├── PROMPT/
│   │   │   └── prompt.py          # System instructions limiting hallucinations
│   │   ├── models/
│   │   │   └── models.py          # Pydantic schemas for request validation
│   │   ├── routes/
│   │   │   └── chat.py            # Streaming /chat endpoint
│   │   ├── services/
│   │   │   └── cohere_services.py # Cohere API stream handler
│   │   └── main.py                # FastAPI main entrypoint & CORS setup
│   ├── tests/                     # Test suite skeleton
│   └── requirements.txt           # Backend python dependencies
├── frontend/                      # Web App Interface (Next.js framework)
│   ├── app/                       # App Router layouts and page files
│   ├── components/                # Modular React elements
│   ├── lib/                       # API request and formatting helper functions
│   └── public/                    # Static vector icons & logo assets
└── README.md                      # Production Documentation
```

---

## 💾 Dataset Overview

The assistant's knowledge base is anchored in the verified financial database [filling 10-k.csv](file:///c:/Users/bhati/Financial-AI-Assistant/data/raw/filling%2010-k.csv):

| Company | Year | Revenue ($M) | Net Income ($M) | Total Assets ($M) | Liabilities ($M) | Cash Flow ($M) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Microsoft** | 2023 | 211,915 | 72,361 | 411,976 | 205,753 | 87,582 |
| **Microsoft** | 2024 | 245,122 | 88,889 | 512,163 | 243,686 | 118,548 |
| **Microsoft** | 2025 | 281,724 | 104,075 | 619,003 | 275,524 | 13,616 |
| **Apple** | 2023 | 383,285 | 96,995 | 352,583 | 290,437 | 110,543 |
| **Apple** | 2024 | 383,285 | 93,736 | 364,980 | 308,030 | 118,254 |
| **Apple** | 2025 | 391,035 | 98,000 | 378,000 | 320,000 | 125,000 |
| **Tesla** | 2023 | 405,000 | 14,974 | 106,618 | 43,009 | 13,256 |
| **Tesla** | 2024 | 97,690 | 7,153 | 122,070 | 48,400 | 14,920 |
| **Tesla** | 2025 | 94,827 | 3,855 | 130,000 | 52,000 | 13,500 |

---

## ⚡ Setup & Installation

### 1. Prerequisites
Ensure you have **Python 3.10+** and a **Cohere API Key**.

### 2. Backend Installation
Navigate to the `backend` folder and initialize a virtual environment:

```bash
# Go to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Environment Variables
Create a `.env` file in the root of the `/backend` directory and add your Cohere API key:

```env
COHERE_API_KEY=your_cohere_api_key_here
```

---

## 🚀 Running the Application

Start the FastAPI application server locally using `uvicorn`:

```bash
# Make sure you are in the /backend directory with virtual environment active
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

- **Interactive API Documentation:** Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) in your browser to inspect and interact with the Swagger UI.
- **Health Check Endpoint:** [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

---

## 📡 API Reference

### 1. Health Status
Verify backend server status.
* **Method:** `GET`
* **Path:** `/health`
* **Response:**
  ```json
  {
    "Description": "Financial AI Assistant",
    "Version": "1.0.0"
  }
  ```

### 2. Ask Assistant (Streaming)
Sends a financial query and streams back plain-text markdown segments.
* **Method:** `POST`
* **Path:** `/api/v1/chat`
* **Headers:** `Content-Type: application/json`
* **Payload:**
  ```json
  {
    "message": "Compare Microsoft's net income between 2023 and 2025."
  }
  ```

#### Example using `curl`:
```bash
curl -X POST "http://127.0.0.1:8000/api/v1/chat" \
     -H "Content-Type: application/json" \
     -d "{\"message\": \"What is the cash flow of Tesla in 2024?\"}"
```

---

## 🧑‍💻 Exploratory Data Analysis (Jupyter Notebooks)

For an exploratory deep-dive containing visual trends, formulaic definitions, and financial ratios of Apple, Tesla, and Microsoft, run the included Jupyter Notebook:

```bash
cd notebooks
pip install jupyter pandas matplotlib seaborn
jupyter notebook BCG_GenAI_Task1_Financial_Analysis.ipynb
```

---

## 🛡️ License

Distributed under the MIT License. See `LICENSE` for more information.
