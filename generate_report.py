import os
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

document = Document()

def add_heading(text):
    p = document.add_paragraph()
    runner = p.add_run(text)
    runner.bold = True
    runner.font.size = Pt(14)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT

def add_text(text):
    document.add_paragraph(text)

# Abstract
add_heading('Abstract')
abstract_text = """The rapid evolution of financial markets demands swift and data-driven decision-making, an area where traditional retail investors often find themselves at a disadvantage compared to institutional entities equipped with sophisticated algorithms. This project, the "Simple Internship Stock App," aims to bridge this gap by developing a lightweight, accessible, yet highly intelligent financial advisory bot. By leveraging cutting-edge web technologies and advanced Generative Artificial Intelligence (AI), the application provides users with real-time stock market data and actionable trading recommendations. The core architecture integrates Python's FastAPI backend framework with the `yfinance` library to retrieve real-time and historical (5-day) market data, capturing critical indicators such as closing prices and trading volumes. This data is then securely passed to the Google Gemini 2.5 Flash Large Language Model (LLM), which acts as an expert financial trading analyst. 

Unlike conventional applications that merely display numerical data or lagging indicators, this stock advisor bot digests the short-term historical context to formulate a structured JSON response. It generates explicit, color-coded recommendations—BUY, SELL, or HOLD—alongside calculated target prices, estimated timeframes, and a concise logical reasoning paragraph. This synthesis of immediate data retrieval and real-time AI reasoning fundamentally transforms how retail investors can interact with the stock market. 

On the frontend, the application utilizes a Single Page Application (SPA) design constructed with HTML5, CSS3, and Vanilla JavaScript. The user interface features a glassmorphism aesthetic over a realistic financial backdrop, creating an immersive and premium dashboard experience. To reduce user friction, the application implements pre-configured, clickable "pill" suggestions for both globally recognized mega-cap technology stocks (e.g., Apple, Tesla, Nvidia) and highly volatile, lower-cap equities (e.g., SoFi, Palantir). This ensures the application is not only a utilitarian tool for seasoned traders but also an educational platform for beginners attempting to understand the correlations between short-term market data and predictive AI modeling. Ultimately, the project demonstrates the successful integration of real-time financial APIs with state-of-the-art Generative AI to produce a responsive, robust, and highly functional advisory system."""
add_text(abstract_text)

document.add_page_break()

# Introduction
add_heading('Introduction')
intro_text = """In recent years, the intersection of finance and artificial intelligence has revolutionized algorithmic trading, risk management, and retail investing. The democratization of financial data, coupled with the wide availability of powerful Machine Learning (ML) APIs, has paved the way for innovative applications that can digest, analyze, and predict market trends in a matter of seconds. However, building an intuitive platform that efficiently bridges the complexity of raw financial data with user-friendly, actionable insights remains a significant challenge. The motivation behind this internship project was to construct a full-stack web application that tackles this challenge head-on—creating an automated "Stock Advisor Bot."

The primary objective of this project is to develop a functional web-based advisor that simulates the analytical prowess of a human financial expert using modern technological frameworks. Traditional stock trackers provide raw data—such as open, high, low, close prices, and volume statistics—but leave the interpretive heavy lifting to the user. This application diverges from that paradigm. By ingesting the past five days of closing prices and volume data via the `yfinance` library, the backend establishes a foundational understanding of a stock's immediate short-term trajectory. 

This data is then securely transmitted to Google's Gemini Large Language Model, specifically utilizing context-aware prompt engineering to enforce a structured JSON response. The implementation of strict JSON parsing ensures the frontend can flawlessly extract and interpret the AI's "Buy", "Hold", or "Sell" signals, mitigating the historical unreliability of unstructured LLM text generation. 

From a technical standpoint, the project emphasizes a decoupled architecture. The backend is powered by FastAPI, renowned for its asynchronous capabilities and speed, making it an ideal candidate for handling concurrent API requests for live stock rendering. The frontend eschews heavy frameworks in favor of Vanilla JavaScript and modern CSS features, prioritizing rapid load times and responsive design. This project serves as a comprehensive exploration of full-stack development, third-party API integration, secure environment variable management (using python-dotenv), and prompt engineering. The subsequent sections of this report will detail the problem statement, highlight the entire source code execution across both the client and server sides, display the visual output of the rendered application, and conclude with the realized outcomes of the internship endeavor."""
add_text(intro_text)

document.add_page_break()

# Problem statement
add_heading('Problem Statement')
prob_text = """Retail investors frequently face "analysis paralysis" when navigating the stock market due to an overwhelming influx of raw data that lacks immediate context or actionable strategy. While numerous platforms exist to display real-time stock charts, very few readily offer autonomous, data-driven analytical insights in plain language. The problem this project addresses is the necessity for a simplified, low-latency web application that not only aggregates live and historical market statistics (pricing and volume) but also processes this data through an advanced Machine Learning engine to output clear, immediate trading directives (Action, Target Price, Timeframe, and Reasoning) in a highly accessible user interface."""
add_text(prob_text)

# Code execution
add_heading('Code Execution')
add_text("The following sections contain the complete source code for the Simple Internship Stock App, encompassing the frontend markup, styling, client-side logic, and the Python FastAPI backend.")

files_to_read = ['index.html', 'style.css', 'app.js', 'app.py']
for f in files_to_read:
    document.add_paragraph(f"--- {f} ---").bold = True
    if os.path.exists(f):
        with open(f, 'r', encoding='utf-8') as file:
            code = file.read()
        p = document.add_paragraph(code)
        p.style.font.name = 'Courier New'
        p.style.font.size = Pt(8)
    else:
        document.add_paragraph(f"File {f} not found.")

document.add_page_break()

# Output
add_heading('Output')
add_text("The following screenshots demonstrate the application's user interface, including the search functionality, pre-configured stock suggestions, and the final structured AI-driven market analysis.")

photos_dir = "photos"
if os.path.exists(photos_dir):
    # Get image files and try to sort them numerically
    valid_exts = ['.png', '.jpg', '.jpeg']
    files = [f for f in os.listdir(photos_dir) if os.path.splitext(f)[1].lower() in valid_exts]
    
    def sort_key(x):
        name = os.path.splitext(x)[0]
        try:
            return int(name)
        except:
            return name
            
    files.sort(key=sort_key)
    
    if files:
        for img in files:
            img_path = os.path.join(photos_dir, img)
            try:
                document.add_picture(img_path, width=Inches(6.0))
                document.add_paragraph(f"Figure: {img}")
            except Exception as e:
                document.add_paragraph(f"[Could not load image {img}: {e}]")
    else:
        document.add_paragraph("[No images found in the 'photos' directory. Please place images numbered 1, 2, 3, etc. into the 'photos' folder and run this script again.]")
else:
    document.add_paragraph("[The 'photos' directory does not currently exist. Once images are placed inside a 'photos' folder within the project directory, this section will automatically embed them when the script is run.]")
    os.makedirs(photos_dir, exist_ok=True)

document.add_page_break()

# Code Review
add_heading('Code Review')
review_text = """The codebase for the Simple Internship Stock App is thoughtfully structured, prioritizing clarity, modularity, and rapid performance. 

1. Backend (app.py): The FastAPI implementation is clean and adheres to RESTful principles. Environment variables are securely managed via python-dotenv, preventing the exposure of sensitive API keys. However, the application currently relies on a single endpoint containing both data retrieval and the LLM execution pipeline. Separating these concerns into distinct utility functions could improve testability.
2. Frontend (app.js, index.html, style.css): The Vanilla JavaScript approach ensures minimal overhead, utilizing modern ES6+ features such as async/await and the Fetch API to prevent browser blocking. The DOM updates are performed efficiently, and the integration of CSS variables and flexbox layouts provides a highly responsive UI across varying desktop dimensions. 
3. Error Handling: Both the client and server include fundamental error handling, catching missing API keys or invalid stock ticker inputs gracefully and returning human-readable error messages to the UI. However, robust logging could be implemented in future iterations to track usage patterns or recurring API disruptions."""
add_text(review_text)

# Advantages and Disadvantages
add_heading('Advantages and Disadvantages')
adv_text = """Advantages:
- Real-Time Actionability: Unlike standard dashboards that only show charts, this application provides immediate, interpreted trading instructions using live data.
- User-Friendly Design: The pre-configured stock pill suggestions remove friction for novice users, making the app highly accessible.
- Decoupled Architecture: Using FastAPI for the backend and a lightweight SPA for the frontend ensures speed and easy scalability if the project expands.
- Intelligence Layer: Integrating Google Gemini provides qualitative analysis that goes beyond simple moving averages, offering logical reasoning for its recommendations.

Disadvantages:
- Dependency Constraints: The application heavily relies on the availability and latency of third-party services (`yfinance` and the Gemini API).
- Analytical Limitation: A 5-day historical window provides a very short-term view of a stock's trajectory, which may miss critical macroeconomic trends or long-term formations.
- Execution Gap: The platform is strictly advisory and lacks integration with a live brokerage to autonomously execute the suggested "Buy" or "Sell" signals."""
add_text(adv_text)

# Future Implements
add_heading('Future Implements')
future_text = """There are several key features planned for future iterations of this application:
1. Extended Analytical Windows: Implementing user-selectable timeframes (e.g., 1-month, 6-month, 1-year analysis) to provide both short-term swing trading advice and long-term investment strategies.
2. User Accounts and Portfolios: Adding an authentication layer (e.g., Supabase or Auth0) allowing users to save their favorite stocks, track the success rate of past AI recommendations, and monitor a simulated portfolio.
3. Expanded Data Ingestion: Feeding the AI model with additional market context, such as recent news headlines or broader index performance (e.g., S&P 500 trends), to improve the accuracy of the reasoning.
4. Alerts System: Implementing a background worker (like Celery) to proactively monitor specific stocks and email the user when the AI changes its recommendation from "Hold" to "Buy" or "Sell"."""
add_text(future_text)

document.add_page_break()

# Conclusion
add_heading('Conclusion')
conc_text = """The "Simple Internship Stock App" successfully demonstrates the profound capabilities of combining modern web development frameworks with powerful third-party APIs and Large Language Models. Over the course of this project, a fully functional, end-to-end application was engineered from the ground up. The backend FastAPI service efficiently routes client requests to Yahoo Finance for historical data extraction and formats strict prompting structures for the Google Gemini ML engine. This ensures the delivery of highly structured, JSON-formatted analytical advice rather than ambiguous conversational text.

On the frontend, the seamless integration of CSS glassmorphism, precise DOM manipulation, and asynchronous JavaScript fetching creates an intuitive and visually engaging data dashboard for the user. The project addressed its core problem statement by proving that complex financial indicators can be rapidly synthesized by AI and translated into highly accessible, color-coded trading directives. Future iterations of this project could incorporate automated user authentication, portfolio tracking features, or integrations with brokerage APIs to execute the suggested trades directly from the UI. Ultimately, this internship project served as an invaluable, practical application of full-stack engineering, API architecture, and artificial intelligence integration."""
add_text(conc_text)

document.save('Internship_Project_Report.docx')
print("Document 'Internship_Project_Report.docx' generated successfully!")
