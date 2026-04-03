# AI-Powered Stock Analyzer Bot 📈🤖

An immersive, real-time AI-driven stock analysis application designed for instantaneous, quantitative financial insights. This project utilizes the **Google Gemini Pro API** alongside **Yahoo Finance (`yfinance`)** to deliver rich technical analysis and actionable advice (BUY / SELL / HOLD).

## ✨ Features
1. **Real-time Quantitative Analysis**: Leverages robust historical stock data (1-Month trends, 10-day SMA, daily return percentages) utilizing `pandas`.
2. **AI Actionable Advice**: Operates via a heavily prompted instance of Google Gemini acting as a seasoned quantitative analyst.
3. **Premium Cinematic UI/UX**: Boasts a custom frontend crafted with "glassmorphism", neon glows, sleek CSS animations, and a dynamic loading system. Features 15 one-click Quick Select Stock Pills.

---

## 🛠️ Tech Stack
- **Backend Setup**: Python, FastAPI, Uvicorn 
- **Financial Data Layer**: `yfinance`, `pandas`
- **AI Brain Engine Layer**: `google-generativeai` (Gemini)
- **Frontend Assets**: Pure HTML5, JavaScript (ES6), CSS3

---

## 🚀 Installation & Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/your-username/AI-powered-stock-analyzer-bot.git
   cd AI-powered-stock-analyzer-bot
   ```

2. **Install Required Extensions (Dependencies)**
   ```bash
   pip install -r requirements.txt
   ```

3. **Provide API Identification File (`.env`)**
   Create a `.env` file in the root directory and add your Google Gemini API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

4. **Launch the Engine Components**
   You require two server instances for seamless operation:
   
   **Terminal 1 (Backend - FastAPI)**
   ```bash
   python app.py
   ```
   *The logic API is served universally via `http://127.0.0.1:8000`.*

   **Terminal 2 (Frontend Interface - Python HTTP Server)**
   ```bash
   python -m http.server 5500
   ```
   *The interactive UI serves universally via `http://127.0.0.1:5500`.*

5. **Engage with the Application**
   Navigate to `http://127.0.0.1:5500` inside your preferred web browser.

---

## 📝 Usage
Click any quick-select pill or submit manually to generate:
- **Immediate Quote**: Extract current active valuation.
- **AI Assessment**: Rapid generation of `[BUY]`, `[SELL]`, or `[HOLD]`.
- **Reasoning Matrix**: Complete paragraph decoding current logic and future forecasting metrics.

📝 **Note:** This project is provided purely for educational purposes under internship project criteria and should not be constituted as explicit financial advice.
