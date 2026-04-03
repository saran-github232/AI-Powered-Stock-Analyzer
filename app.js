document.addEventListener('DOMContentLoaded', () => {
    const analyzeBtn = document.getElementById('analyzeBtn');
    const stockSymbolInput = document.getElementById('stockSymbol');
    const loadingDiv = document.getElementById('loading');
    const resultDiv = document.getElementById('result');
    const errorDiv = document.getElementById('error');
    const pills = document.querySelectorAll('.pill');

    // Add click listeners to quick suggestion pills
    pills.forEach(pill => {
        pill.addEventListener('click', () => {
            stockSymbolInput.value = pill.getAttribute('data-symbol');
            // Wait for manual click on analyze button as requested
        });
    });

    analyzeBtn.addEventListener('click', async () => {
        const symbol = stockSymbolInput.value.trim().toUpperCase();
        if (!symbol) {
            showError("Please enter a valid stock symbol.");
            return;
        }

        // Hide previous results
        resultDiv.classList.add('hidden');
        errorDiv.classList.add('hidden');
        loadingDiv.classList.remove('hidden');

        try {
            const response = await fetch(`http://127.0.0.1:8000/api/analyze?symbol=${symbol}`);
            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || "Failed to fetch data.");
            }

            // Populate data
            document.getElementById('resSymbol').textContent = data.symbol;
            document.getElementById('resPrice').textContent = data.current_price;
            document.getElementById('resHistory').textContent = data.historical_data;
            
            const advice = data.advice;
            const actionSpan = document.getElementById('resAction');
            actionSpan.textContent = advice.action;
            
            // Set color based on action
            actionSpan.className = '';
            if (advice.action.toUpperCase() === 'BUY') actionSpan.classList.add('action-buy');
            else if (advice.action.toUpperCase() === 'SELL') actionSpan.classList.add('action-sell');
            else if (advice.action.toUpperCase() === 'HOLD') actionSpan.classList.add('action-hold');

            document.getElementById('resTarget').textContent = advice.target_sell_price;
            document.getElementById('resTimeframe').textContent = advice.timeframe;
            document.getElementById('resReasoning').textContent = advice.reasoning;

            loadingDiv.classList.add('hidden');
            resultDiv.classList.remove('hidden');

        } catch (err) {
            loadingDiv.classList.add('hidden');
            showError(err.message);
        }
    });

    function showError(msg) {
        errorDiv.textContent = msg;
        errorDiv.classList.remove('hidden');
    }
});
