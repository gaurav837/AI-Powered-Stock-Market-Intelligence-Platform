# 📈 StockIQ — AI-Powered Stock Market Intelligence Platform

> **Real-time stock analysis powered by FinBERT sentiment + Claude AI insights + Candlestick charts**

[![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-blue)](https://github.com)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED)](https://hub.docker.com)
[![Python](https://img.shields.io/badge/Python-3.11-yellow)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35-FF4B4B)](https://streamlit.io)

---

## 🚀 Features

- 📊 **Live Candlestick Charts** — Real-time OHLCV data via Yahoo Finance
- 🧠 **FinBERT Sentiment Analysis** — Finance-specific NLP model on latest news
- 🤖 **Claude AI Insights** — BUY/SELL/HOLD recommendations with reasoning
- ⚡ **FastAPI Backend** — RESTful API endpoints for all data
- 🐳 **Docker Ready** — One command deployment
- 🔁 **CI/CD Pipeline** — Auto-deploy on every push to main

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Streamlit Frontend                    │
│         (Charts · Sentiment · AI Insights)               │
└──────────────────────┬──────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────┐
│                    FastAPI Backend                       │
│      /stock  /sentiment  /insights  /health              │
└──────┬────────────────┬───────────────────┬─────────────┘
       │                │                   │
  Yahoo Finance     FinBERT NLP         Claude API
  (Price Data)    (Sentiment)           (AI Insights)
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit + Plotly |
| Backend API | FastAPI + Uvicorn |
| ML Model | FinBERT (ProsusAI) |
| AI Insights | Anthropic Claude |
| Data Source | Yahoo Finance (yfinance) |
| Deployment | Docker + AWS EC2 |
| CI/CD | GitHub Actions |

---

## ⚡ Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/stock-intelligence.git
cd stock-intelligence
```

### 2. Set up environment
```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run locally
```bash
# Terminal 1 — FastAPI backend
uvicorn api:app --reload --port 8000

# Terminal 2 — Streamlit frontend
streamlit run streamlit_app.py
```

Open: http://localhost:8501

---

## 🐳 Docker Deployment

```bash
# Build and run with Docker Compose
ANTHROPIC_API_KEY=your_key docker-compose up --build

# Access:
# Streamlit  → http://localhost:8501
# FastAPI    → http://localhost:8000/docs
```

---

## 🔁 CI/CD Setup (GitHub Actions)

Add these secrets to your GitHub repository (`Settings → Secrets`):

| Secret | Description |
|---|---|
| `ANTHROPIC_API_KEY` | Your Claude API key |
| `DOCKER_USERNAME` | Docker Hub username |
| `DOCKER_PASSWORD` | Docker Hub password |
| `EC2_HOST` | AWS EC2 public IP |
| `EC2_SSH_KEY` | Private SSH key for EC2 |

**Pipeline Flow:**
```
Push to main → Run Tests → Build Docker Image → Deploy to EC2
```

---

## 📡 API Endpoints

```
GET /stock/{ticker}?period=3mo    → OHLCV + fundamentals
GET /sentiment/{ticker}           → FinBERT news sentiment
GET /insights/{ticker}            → Claude AI analysis
GET /health                       → Health check
```

Swagger docs: `http://localhost:8000/docs`

---

## 📁 Project Structure

```
stock-intelligence/
├── streamlit_app.py          # Main Streamlit UI
├── api.py                    # FastAPI backend
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── utils/
│   ├── stock_data.py         # Yahoo Finance integration
│   ├── sentiment.py          # FinBERT sentiment analysis
│   └── ai_insights.py        # Claude API integration
└── .github/
    └── workflows/
        └── ci_cd.yml         # GitHub Actions pipeline
```

---

## 🤝 Author

Built as a portfolio project demonstrating:
- Full-stack ML application development
- GenAI (LLM) integration
- NLP with transformer models
- Production deployment with Docker & CI/CD

---

## 📄 License

MIT License
