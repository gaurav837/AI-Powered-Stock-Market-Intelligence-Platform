import streamlit as st
import requests
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import json
import os
from utils.stock_data import get_stock_info, get_historical_data, get_moving_averages
from utils.sentiment import analyze_sentiment
from utils.ai_insights import get_ai_insights

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="StockIQ — AI Market Intelligence",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Inter:wght@300;400;600;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        background-color: #0a0a0f;
        color: #e0e0e0;
    }
    .stApp { background-color: #0a0a0f; }
    .metric-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        border: 1px solid #0f3460;
        border-radius: 12px;
        padding: 20px;
        margin: 8px 0;
    }
    .metric-card h3 { color: #4ecca3; font-size: 0.85rem; letter-spacing: 2px; text-transform: uppercase; margin: 0; }
    .metric-card h1 { color: #ffffff; font-size: 1.8rem; font-weight: 800; margin: 5px 0 0; }
    .sentiment-badge {
        display: inline-block;
        padding: 6px 18px;
        border-radius: 50px;
        font-weight: 700;
        font-size: 0.9rem;
        letter-spacing: 1px;
        text-transform: uppercase;
    }
    .positive { background: #0d2b1e; color: #00e676; border: 1px solid #00e676; }
    .negative { background: #2b0d0d; color: #ff5252; border: 1px solid #ff5252; }
    .neutral  { background: #1e1e0d; color: #ffeb3b; border: 1px solid #ffeb3b; }
    .ai-box {
        background: linear-gradient(135deg, #0f3460 0%, #1a1a2e 100%);
        border: 1px solid #4ecca3;
        border-radius: 16px;
        padding: 24px;
        white-space: pre-wrap;
        font-family: 'Inter', sans-serif;
        line-height: 1.7;
        color: #cce8df;
    }
    .headline-item {
        background: #12121f;
        border-left: 3px solid #0f3460;
        border-radius: 6px;
        padding: 10px 14px;
        margin: 6px 0;
        font-size: 0.88rem;
    }
    .stButton > button {
        background: linear-gradient(90deg, #4ecca3, #0f3460);
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 700;
        letter-spacing: 1px;
        padding: 10px 32px;
        width: 100%;
    }
    h1, h2, h3 { font-family: 'Inter', sans-serif; }
    .title-text { font-family: 'Space Mono', monospace; color: #4ecca3; font-size: 2.4rem; font-weight: 700; }
    .sub-text { color: #888; font-size: 1rem; }
</style>
""", unsafe_allow_html=True)


# ─── Sidebar ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<p class="title-text">📈 StockIQ</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-text">AI-Powered Market Intelligence</p>', unsafe_allow_html=True)
    st.divider()

    ticker = st.text_input("🔍 Enter Stock Ticker", value="AAPL", placeholder="e.g. TSLA, MSFT, NVDA").upper().strip()
    period = st.selectbox("📅 Time Period", ["1mo", "3mo", "6mo", "1y", "2y"], index=1)
    st.divider()

    st.markdown("### 📌 Popular Stocks")
    cols = st.columns(2)
    popular = ["AAPL", "TSLA", "NVDA", "MSFT", "AMZN", "GOOGL"]
    for i, stock in enumerate(popular):
        if cols[i % 2].button(stock):
            ticker = stock

    st.divider()
    analyze_btn = st.button("🚀 Analyze Stock")

# ─── Main Content ────────────────────────────────────────────────────────────
st.markdown(f'<h1 style="color:#fff;">Analyzing <span style="color:#4ecca3">{ticker}</span></h1>', unsafe_allow_html=True)

if analyze_btn or ticker:
    with st.spinner(f"🔄 Fetching data for **{ticker}**..."):
        try:
            info = get_stock_info(ticker)
            history = get_historical_data(ticker, period)
            sentiment = analyze_sentiment(ticker)
            df = pd.DataFrame(history)
        except Exception as e:
            st.error(f"❌ Error: {str(e)}. Check ticker symbol and try again.")
            st.stop()

    # ── Company Header ──────────────────────────────────────────────────────
    st.markdown(f"### 🏢 {info.get('name', ticker)}")
    st.markdown(f"**{info.get('sector', '')}** · {info.get('industry', '')}")

    # ── Key Metrics ─────────────────────────────────────────────────────────
    c1, c2, c3, c4 = st.columns(4)
    price = info.get('current_price', 0)
    c1.markdown(f'<div class="metric-card"><h3>Current Price</h3><h1>${price:,.2f}</h1></div>', unsafe_allow_html=True)
    c2.markdown(f'<div class="metric-card"><h3>P/E Ratio</h3><h1>{info.get("pe_ratio", "N/A")}</h1></div>', unsafe_allow_html=True)
    c3.markdown(f'<div class="metric-card"><h3>52W High</h3><h1>${info.get("52w_high", 0):,.2f}</h1></div>', unsafe_allow_html=True)
    c4.markdown(f'<div class="metric-card"><h3>52W Low</h3><h1>${info.get("52w_low", 0):,.2f}</h1></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Chart + Sentiment ────────────────────────────────────────────────────
    col_chart, col_sent = st.columns([2, 1])

    with col_chart:
        st.markdown("#### 📊 Price Chart (Candlestick)")
        fig = go.Figure(data=[go.Candlestick(
            x=df["Date"],
            open=df["Open"], high=df["High"],
            low=df["Low"], close=df["Close"],
            increasing_line_color="#4ecca3",
            decreasing_line_color="#ff5252",
        )])
        fig.update_layout(
            paper_bgcolor="#0a0a0f",
            plot_bgcolor="#0a0a0f",
            font_color="#e0e0e0",
            xaxis_rangeslider_visible=False,
            height=400,
            margin=dict(l=0, r=0, t=10, b=0),
        )
        fig.update_xaxes(gridcolor="#1a1a2e")
        fig.update_yaxes(gridcolor="#1a1a2e")
        st.plotly_chart(fig, use_container_width=True)

    with col_sent:
        st.markdown("#### 🧠 News Sentiment")
        overall = sentiment.get("overall", "neutral")
        score = sentiment.get("score", 0)

        st.markdown(f'<span class="sentiment-badge {overall}">{overall.upper()}</span>', unsafe_allow_html=True)
        st.markdown(f"**Net Score:** `{score}`")
        st.markdown("<br>", unsafe_allow_html=True)

        # Donut chart
        sent_fig = go.Figure(data=[go.Pie(
            labels=["Positive", "Negative", "Neutral"],
            values=[
                sentiment.get("positive", 0),
                sentiment.get("negative", 0),
                sentiment.get("neutral", 0),
            ],
            hole=0.55,
            marker_colors=["#4ecca3", "#ff5252", "#ffeb3b"],
        )])
        sent_fig.update_layout(
            paper_bgcolor="#0a0a0f",
            font_color="#e0e0e0",
            showlegend=True,
            height=260,
            margin=dict(l=0, r=0, t=10, b=0),
        )
        st.plotly_chart(sent_fig, use_container_width=True)

    # ── Volume Chart ─────────────────────────────────────────────────────────
    st.markdown("#### 📦 Volume")
    vol_fig = px.bar(df, x="Date", y="Volume", color_discrete_sequence=["#0f3460"])
    vol_fig.update_layout(
        paper_bgcolor="#0a0a0f", plot_bgcolor="#0a0a0f",
        font_color="#e0e0e0", height=200,
        margin=dict(l=0, r=0, t=10, b=0),
    )
    vol_fig.update_xaxes(gridcolor="#1a1a2e")
    vol_fig.update_yaxes(gridcolor="#1a1a2e")
    st.plotly_chart(vol_fig, use_container_width=True)

    # ── News Headlines ────────────────────────────────────────────────────────
    st.markdown("#### 📰 Latest News Headlines")
    headlines = sentiment.get("headlines", [])
    if headlines:
        for item in headlines[:6]:
            color = {"positive": "#4ecca3", "negative": "#ff5252", "neutral": "#ffeb3b"}.get(item["sentiment"], "#888")
            st.markdown(
                f'<div class="headline-item"><span style="color:{color}">●</span> {item["headline"]} '
                f'<span style="color:#666;float:right">{item["sentiment"]} ({item["confidence"]})</span></div>',
                unsafe_allow_html=True,
            )
    else:
        st.info("No recent news found for this ticker.")

    # ── AI Insights ───────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("#### 🤖 AI Analyst Insights (Claude)")

    if st.button("🔮 Generate AI Insights"):
        with st.spinner("Claude is analyzing the data..."):
            try:
                insights = get_ai_insights(ticker, info, sentiment)
                st.markdown(f'<div class="ai-box">{insights}</div>', unsafe_allow_html=True)
            except Exception as e:
                st.error(f"AI insights unavailable: {str(e)}\nSet ANTHROPIC_API_KEY in your environment.")

    # ── Company Description ───────────────────────────────────────────────────
    st.markdown("---")
    with st.expander("📋 About the Company"):
        st.write(info.get("description", "No description available."))

    # ── Additional Metrics ────────────────────────────────────────────────────
    with st.expander("📊 More Financials"):
        col_a, col_b = st.columns(2)
        col_a.metric("EPS", f"${info.get('eps', 0):.2f}")
        col_a.metric("Profit Margin", f"{(info.get('profit_margin', 0)*100):.1f}%")
        col_b.metric("Market Cap", f"${info.get('market_cap', 0)/1e9:.1f}B")
        col_b.metric("Analyst Rec.", info.get("recommendation", "N/A").upper())

else:
    st.info("👈 Enter a stock ticker in the sidebar and click **Analyze Stock**.")
