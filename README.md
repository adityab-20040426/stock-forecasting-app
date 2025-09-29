# stock-forecasting-app
Stock price prediction app using Prophet
# Stock Price Forecasting App

A web application that predicts stock prices using Prophet forecasting model and real-time data from Yahoo Finance.

## Features
- Fetch real-time stock data for any ticker symbol
- Generate 30-day price forecasts using Facebook Prophet
- Interactive charts and data visualizations
- Support for multiple time periods (1y, 2y, 5y)
- Clean, user-friendly web interface

## Technologies Used
- **Python** - Core programming language
- **Streamlit** - Web app framework
- **Prophet** - Time series forecasting
- **yfinance** - Stock data retrieval
- **Plotly** - Interactive charts
- **Pandas** - Data manipulation

## How to Run Locally
1. Clone this repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `streamlit run app.py`
4. Open browser to `http://localhost:8501`

## Usage
1. Enter a stock ticker symbol (e.g., AAPL, GOOGL, TSLA)
2. Select data period (1 year, 2 years, or 5 years)
3. Click "Fetch & Forecast" to generate predictions
4. View historical data, forecasts, and trend components

## Sample Tickers to Try
- AAPL (Apple)
- GOOGL (Google)
- MSFT (Microsoft)
- TSLA (Tesla)
- SPY (S&P 500 ETF)
