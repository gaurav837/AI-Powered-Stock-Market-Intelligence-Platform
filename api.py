from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import yfinance as yf
import anthropic
import json
from utils.stock_data import get_stock_info, get_historical_data
from utils.sentiment import analyze_sentiment
from utils.ai_insights import get_ai_insights

app = FastAPI(title="Stock Intelligence API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class StockRequest(BaseModel):
    ticker: str
    period: str = "1mo"

@app.get("/")
def root():
    return {"message": "Stock Intelligence API is running 🚀"}

@app.get("/stock/{ticker}")
def get_stock(ticker: str, period: str = "1mo"):
    try:
        info = get_stock_info(ticker)
        history = get_historical_data(ticker, period)
        return {"info": info, "history": history}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/sentiment/{ticker}")
def get_sentiment(ticker: str):
    try:
        result = analyze_sentiment(ticker)
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/insights/{ticker}")
def get_insights(ticker: str):
    try:
        info = get_stock_info(ticker)
        sentiment = analyze_sentiment(ticker)
        insights = get_ai_insights(ticker, info, sentiment)
        return {"insights": insights}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/health")
def health():
    return {"status": "healthy"}
