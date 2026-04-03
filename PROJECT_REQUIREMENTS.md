# Simple Internship Stock App - Requirement Documentation

## Project Overview
The "Simple Internship Stock App" is a web-based financial advisory tool designed to provide real-time stock market data and actionable, AI-driven trading recommendations. Built with a modern, lightweight tech stack, the application seamlessly integrates live market statistics with advanced machine learning capabilities to act as a personal trading assistant.

## Target Audience
- **Retail Investors:** Individuals looking for quick, data-backed guidance on popular and volatile stocks.
- **Financial Enthusiasts:** Users wanting to track real-time stock prices and understand the *reasoning* behind market predictions.

## Core Features & Functionalities

### 1. Real-Time Data Retrieval
- The application dynamically fetches live stock prices and the most recent 5-day historical market data (Close Prices and Volume) upon user request.
- **Technology Used:** `yfinance` API (Python).

### 2. ML-Driven Trade Recommendations (Stock Advisor Bot)
- The core logic utilizes an advanced Generative AI model that acts as an expert financial trading bot.
- It analyzes the retrieved 5-day historical data and current price to formulate a structured trading strategy.
- Outputs include:
  - **Actionable Advice:** Specifically categorized as **BUY**, **SELL**, or **HOLD**.
  - **Target Sell Price:** A projected, calculated target price.
  - **Timeframe:** An estimated holding period for the suggested action.
  - **Detailed Reasoning:** A concise 2-3 sentence justification explaining the model's decision-making process based on the ingested market trends and trading volume.
- **Technology Used:** Google Gemini 2.5 Flash API (`google-generativeai`).

### 3. Quick-Access Suggestion Interface
- To enhance user experience, the interface includes pre-configured "Pill" buttons for popular and highly volatile stocks.
- **Current Categories:**
  - *Mega-Cap Tech:* AAPL, TSLA, AMZN, GOOGL, AMD
  - *High-Volume / Volatile:* SOFI, PLTR, NIO, PLUG, AMC
- Clicking a suggestion automatically populates the search field, reducing friction for users who might not know specific stock ticker symbols.

### 4. Realistic Financial Dashboard UI
- Features a dark-themed, glassmorphism design with a realistic financial background image (candlesticks/charts).
- Clear, color-coded visual cues for the AI recommendations (Green for BUY, Red for SELL, Yellow for HOLD).
- **Technology Used:** HTML5, CSS3, Vanilla JavaScript.

## Technical Requirements (Architecture)

### Backend (Python / FastAPI)
- Acts as the intermediary API layer.
- Handles CORS to allow seamless communication with the frontend.
- Secures sensitive intelligence credentials using environment variables (`.env`).
- Exposes a RESTful endpoint: `GET /api/analyze?symbol={ticker}`.

### Frontend
- A Single Page Application (SPA) architecture.
- Uses the `fetch` API to asynchronously request analysis from the backend without reloading the page.
- Dynamically parses the JSON response from the backend to render the trading predictions in the DOM.

## Setup & Deployment Instructions

1. **Environment Setup:** Ensure Python 3.8+ is installed.
2. **Dependencies:** Run `pip install -r requirements.txt`.
3. **API Key:** Place a valid Gemini API key in the `.env` file (`GEMINI_API_KEY=your_key`).
4. **Run Backend:** Execute `python app.py` (Starts Uvicorn server on port 8000).
5. **Run Frontend:** Serve the directory (e.g., `python -m http.server 8080`) and open `index.html` in a web browser.
