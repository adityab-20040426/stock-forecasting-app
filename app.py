# app.py
import yfinance as yf
import pandas as pd
from prophet import Prophet
import streamlit as st
from prophet.plot import plot_plotly
import plotly.graph_objs as go

# ---------------------------
# Streamlit app setup
# ---------------------------
st.set_page_config(page_title="Stock Forecasting App", layout="wide")
st.title("📈 Stock Price Forecasting App")

# User input
ticker = st.text_input("Enter Stock Ticker (e.g., AAPL)", "AAPL")
period = st.selectbox("Select Data Period", ["1y", "2y", "5y"])

if st.button("Fetch & Forecast"):
    try:
        # Fetch data
        data = yf.download(ticker, period=period)
        
        if data.empty:
            st.error("❌ No data found. Check ticker symbol or period.")
        else:
            st.success("✅ Data fetched successfully!")
            st.subheader("Raw Data (Last 5 rows)")
            st.write(data.tail())
            
            # Prepare data for Prophet - Fixed approach
            df = data.reset_index()
            
            # Handle different column structures
            if 'Close' in df.columns:
                close_col = 'Close'
            elif ('Close', ticker) in df.columns:
                close_col = ('Close', ticker)
            else:
                # Find any column that contains 'Close'
                close_cols = [col for col in df.columns if 'Close' in str(col)]
                if close_cols:
                    close_col = close_cols[0]
                else:
                    st.error("❌ No 'Close' column found in the data.")
                    st.write("Available columns:", df.columns.tolist())
                    st.stop()
            
            # Create Prophet dataframe with proper flattening
            prophet_df = pd.DataFrame()
            prophet_df['ds'] = df['Date']
            
            # Extract and flatten the close price data
            close_data = df[close_col]
            if isinstance(close_data.iloc[0], (list, tuple, pd.Series)) or close_data.ndim > 1:
                # If it's multi-dimensional, flatten it
                prophet_df['y'] = close_data.values.flatten()
            else:
                # If it's already 1D, use as is
                prophet_df['y'] = close_data.values
            
            # Clean the data
            prophet_df = prophet_df.dropna()
            
            # Ensure 'y' column contains numeric values and is 1D
            prophet_df['y'] = pd.to_numeric(prophet_df['y'].astype(str), errors='coerce')
            prophet_df = prophet_df.dropna(subset=['y'])
            
            # Final check to ensure y is 1-dimensional
            if prophet_df['y'].ndim > 1:
                prophet_df['y'] = prophet_df['y'].iloc[:, 0]
            
            if prophet_df.empty or len(prophet_df) < 10:
                st.error("❌ Insufficient valid data for forecasting.")
            else:
                # Train Prophet model
                model = Prophet()
                model.fit(prophet_df)
                
                # Forecast next 30 days
                future = model.make_future_dataframe(periods=30)
                forecast = model.predict(future)
                
                # Show forecast table
                st.subheader("Forecast (Last 5 rows)")
                st.write(forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail())
                
                # Plot forecast
                st.subheader("Forecast Plot")
                fig1 = plot_plotly(model, forecast)
                st.plotly_chart(fig1, use_container_width=True)
                
                # Plot components
                st.subheader("Forecast Components")
                fig2 = model.plot_components(forecast)
                st.pyplot(fig2)
                
    except Exception as e:
        st.error(f"❌ An error occurred: {str(e)}")
        st.write("Please try again with a different ticker or period.")