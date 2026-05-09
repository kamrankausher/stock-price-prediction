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
        // Update Headers
        document.getElementById('company-name').textContent = data.companyName;
        document.getElementById('company-ticker').textContent = data.ticker;
        
        // Update Metrics
        document.getElementById('current-price').textContent = `$${data.currentPrice.toFixed(2)}`;
        document.getElementById('predicted-price').textContent = `$${data.predictedPrice.toFixed(2)}`;
        
        // Trend Data
        const expectedMoveEl = document.getElementById('expected-move');
        const trendTextEl = document.getElementById('trend-text');
        const trendIconEl = document.getElementById('trend-icon');
        const trendBoxEl = document.getElementById('trend-box');
        
        const isUp = data.change > 0;
        const sign = isUp ? '+' : '';
        const trendClass = isUp ? 'up' : 'down';
        
        expectedMoveEl.textContent = `${sign}$${data.change.toFixed(2)} (${sign}${data.changePercent.toFixed(2)}%)`;
        expectedMoveEl.className = `metric-value ${trendClass}`;
        
        trendTextEl.textContent = isUp ? 'BULLISH' : 'BEARISH';
        trendTextEl.style.color = isUp ? 'var(--up-color)' : 'var(--down-color)';
        trendIconEl.textContent = isUp ? '📈' : '📉';
        
        // Update Technicals
        document.getElementById('ma10').textContent = `$${data.technicalIndicators.MA10.toFixed(2)}`;
        document.getElementById('ma50').textContent = `$${data.technicalIndicators.MA50.toFixed(2)}`;
        document.getElementById('ema20').textContent = `$${data.technicalIndicators.EMA20.toFixed(2)}`;
        document.getElementById('volatility').textContent = data.technicalIndicators.Volatility.toFixed(4);
        
        // Render Chart
        renderChart(data);
    }

    function renderChart(data) {
        const chartData = data.chartData;
        const dates = chartData.map(d => d.Date);
        const open = chartData.map(d => d.Open);
        const high = chartData.map(d => d.High);
        const low = chartData.map(d => d.Low);
        const close = chartData.map(d => d.Close);
        const ma10 = chartData.map(d => d.MA10);
        const ma50 = chartData.map(d => d.MA50);

        const candlestickTrace = {
            x: dates,
            open: open,
            high: high,
            low: low,
            close: close,
            type: 'candlestick',
            name: 'Price'
        };

        const ma10Trace = {
            x: dates,
            y: ma10,
            type: 'scatter',
            mode: 'lines',
            line: { color: '#00dbde', width: 2 },
            name: 'MA 10'
        };

        const ma50Trace = {
            x: dates,
            y: ma50,
            type: 'scatter',
            mode: 'lines',
            line: { color: '#fc00ff', width: 2 },
            name: 'MA 50'
        };

        // Add Prediction Point
        const lastDate = new Date(dates[dates.length - 1]);
        let nextDate = new Date(lastDate);
        nextDate.setDate(nextDate.getDate() + 1);
        
        // Skip weekend heuristically
        if (nextDate.getDay() === 6) nextDate.setDate(nextDate.getDate() + 2); // Saturday -> Monday
        if (nextDate.getDay() === 0) nextDate.setDate(nextDate.getDate() + 1); // Sunday -> Monday
        
        const nextDateStr = nextDate.toISOString().split('T')[0];
        
        const isUp = data.change > 0;
        const predColor = isUp ? '#00ffcc' : '#ff4b5c';

        const predictionTrace = {
            x: [dates[dates.length - 1], nextDateStr],
            y: [data.currentPrice, data.predictedPrice],
            type: 'scatter',
            mode: 'lines+markers',
            line: { color: predColor, width: 3, dash: 'dash' },
            marker: { size: 10, color: predColor },
            name: 'AI Forecast'
        };

        const layout = {
            paper_bgcolor: 'rgba(0,0,0,0)',
            plot_bgcolor: 'rgba(0,0,0,0)',
            font: { color: '#e0e0e0', family: 'Inter' },
            margin: { l: 40, r: 20, t: 20, b: 40 },
            xaxis: {
                rangeslider: { visible: false },
                gridcolor: 'rgba(255,255,255,0.05)',
                type: 'date'
            },
            yaxis: {
                gridcolor: 'rgba(255,255,255,0.05)',
                tickprefix: '$'
            },
            legend: {
                orientation: "h",
                yanchor: "bottom",
                y: 1.02,
                xanchor: "right",
                x: 1
            }
        };

        Plotly.newPlot('chart', [candlestickTrace, ma10Trace, ma50Trace, predictionTrace], layout, {responsive: true});
    }
});
