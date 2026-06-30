document.addEventListener('DOMContentLoaded', () => {
    const predictBtn = document.getElementById('predict-btn');
    const tickerInput = document.getElementById('ticker');
    const periodSelect = document.getElementById('period');
    
    const loader = document.getElementById('loader');
    const errorMessage = document.getElementById('error-message');
    const resultsContainer = document.getElementById('results-container');
    
    predictBtn.addEventListener('click', async () => {
        const ticker = tickerInput.value.trim().toUpperCase();
        const period = periodSelect.value;
        
        if (!ticker) {
            showError("Please enter a valid stock symbol.");
            return;
        }

        // UI Reset
        hideError();
        resultsContainer.classList.add('hidden');
        loader.classList.remove('hidden');

        try {
            const response = await fetch(`/api/predict?ticker=${ticker}&period=${period}`);
            const data = await response.json();
            
            if (!response.ok) {
                throw new Error(data.detail || "Failed to fetch predictions.");
            }
            
            updateUI(data);
            loader.classList.add('hidden');
            resultsContainer.classList.remove('hidden');
            
        } catch (error) {
            loader.classList.add('hidden');
            showError(error.message);
        }
    });

    function showError(msg) {
        errorMessage.textContent = msg;
        errorMessage.classList.remove('hidden');
    }

    function hideError() {
        errorMessage.classList.add('hidden');
        errorMessage.textContent = "";
    }

    function updateUI(data) {
        document.getElementById('company-name').textContent = `${data.companyName} (${data.ticker})`;
        
        document.getElementById('current-price').textContent = `$${data.currentPrice.toFixed(2)}`;
        document.getElementById('predicted-price').textContent = `$${data.predictedPrice.toFixed(2)}`;
        
        const expectedMoveEl = document.getElementById('expected-move');
        
        const isUp = data.change > 0;
        const sign = isUp ? '+' : '';
        const trendClass = isUp ? 'positive' : 'negative';
        
        expectedMoveEl.textContent = `${sign}$${data.change.toFixed(2)} (${sign}${data.changePercent.toFixed(2)}%)`;
        expectedMoveEl.className = trendClass;
        
        document.getElementById('ma10').textContent = `$${data.technicalIndicators.MA10.toFixed(2)}`;
        document.getElementById('ma50').textContent = `$${data.technicalIndicators.MA50.toFixed(2)}`;
        document.getElementById('ema20').textContent = `$${data.technicalIndicators.EMA20.toFixed(2)}`;
        document.getElementById('volatility').textContent = data.technicalIndicators.Volatility.toFixed(4);
        
        renderChart(data);
    }

    function renderChart(data) {
        const chartData = data.chartData;
        const dates = chartData.map(d => d.Date);
        const open = chartData.map(d => d.Open);
        const high = chartData.map(d => d.High);
        const low = chartData.map(d => d.Low);
        const close = chartData.map(d => d.Close);

        const candlestickTrace = {
            x: dates,
            open: open,
            high: high,
            low: low,
            close: close,
            type: 'candlestick',
            name: 'Price'
        };

        // Add Prediction Point
        const lastDate = new Date(dates[dates.length - 1]);
        let nextDate = new Date(lastDate);
        nextDate.setDate(nextDate.getDate() + 1);
        
        if (nextDate.getDay() === 6) nextDate.setDate(nextDate.getDate() + 2);
        if (nextDate.getDay() === 0) nextDate.setDate(nextDate.getDate() + 1);
        
        const nextDateStr = nextDate.toISOString().split('T')[0];
        
        const isUp = data.change > 0;
        const predColor = isUp ? 'green' : 'red';

        const predictionTrace = {
            x: [dates[dates.length - 1], nextDateStr],
            y: [data.currentPrice, data.predictedPrice],
            type: 'scatter',
            mode: 'lines+markers',
            line: { color: predColor, width: 2, dash: 'dash' },
            marker: { size: 8, color: predColor },
            name: 'Prediction'
        };

        const layout = {
            margin: { l: 40, r: 20, t: 20, b: 40 },
            xaxis: {
                rangeslider: { visible: false },
            }
        };

        Plotly.newPlot('chart', [candlestickTrace, predictionTrace], layout, {responsive: true});
    }
});
