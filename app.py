import os
from dotenv import load_dotenv
import yfinance as yf
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import google.generativeai as genai
import json
import re

# Load environment variables from .env file
load_dotenv()

app = FastAPI()

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api_key = os.environ.get("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

@app.get("/api/analyze")
def analyze_stock(symbol: str):
    if not os.environ.get("GEMINI_API_KEY"):
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY is not set in Vercel Environment Variables. Please add it in your Vercel Project Settings.")
        
    symbol = symbol.upper()
    try:
        # 1. Fetch real-time data and historical data using yfinance
        stock = yf.Ticker(symbol)
        info = stock.info
        
        current_price = info.get("currentPrice", info.get("regularMarketPrice", "N/A"))
        company_name = info.get("shortName", symbol)
        
        # Fetch last 1 month of data for realistic ML model feeding
        hist = stock.history(period="1mo")
        if hist.empty and current_price == "N/A":
            raise HTTPException(status_code=404, detail="Stock data not found.")
            
        if not hist.empty:
            # Calculate 10-day Simple Moving Average (SMA)
            hist['SMA_10'] = hist['Close'].rolling(window=10).mean()
            # Calculate daily returns
            hist['Daily_Return_%'] = hist['Close'].pct_change() * 100
            
            # Use the last 5 days of data including technical indicators for the summary to keep the prompt size reasonable
            historical_summary = hist[['Close', 'Volume', 'SMA_10', 'Daily_Return_%']].tail(5).to_string()
        else:
            historical_summary = "No recent history."

        # 2. Use Gemini API for ML-driven insights with real data
        model = genai.GenerativeModel('gemini-2.5-flash')
        prompt = f"""
        Act as an expert Quantitative Analyst and financial ML trading bot.
        I am analyzing {company_name} ({symbol}). Current price: ${current_price}.
        Here is the recent 5-day historical data (including 10-day Simple Moving Average and Daily Returns) drawn from a broader 1-month trend analysis:
        
        {historical_summary}
        
        Based on these technical indicators (price compared to SMA, daily return volatility, volume surges) and current market conditions, provide highly calculated and specific actionable advice. You MUST respond in valid JSON format ONLY with the following keys, no markdown:
        {{
            "action": "BUY" or "HOLD" or "SELL",
            "target_sell_price": "Exact target price to sell at (e.g., $150.00)",
            "timeframe": "Estimated holding period (e.g., 2 weeks)",
            "reasoning": "3-4 sentences of deep technical reasoning explaining why this is the best move based on the provided data."
        }}
        """
        response = model.generate_content(prompt)
        
        raw_text = response.text.strip()
        if raw_text.startswith("```"):
            raw_text = re.sub(r"^```(?:json)?\n", "", raw_text)
            raw_text = re.sub(r"\n```$", "", raw_text)

        try:
            advice_data = json.loads(raw_text.strip())
        except Exception:
            advice_data = {
                "action": "UNKNOWN",
                "target_sell_price": "N/A",
                "timeframe": "N/A",
                "reasoning": raw_text
            }

        return {
            "symbol": symbol,
            "company_name": company_name,
            "current_price": current_price,
            "advice": advice_data,
            "historical_data": historical_summary
        }

    except HTTPException as he:
        raise he
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Make sure to run the frontend separately or use Live Server extension
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
