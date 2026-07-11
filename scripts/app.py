import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

st.set_page_config(page_title="Birhan Energies: Brent Crude Analytics", layout="wide")

st.title("Birhan Energies: Brent Crude Oil Change Point Analytics")
st.markdown("Analyze historical oil prices, volatility, and major structural breaks.")

@st.cache_data
def load_data():
    try:
        # Load raw data
        data_path = os.path.join(os.path.dirname(__file__), '../data/raw/BrentOilPrices.csv')
        df = pd.read_csv(data_path)
        df['Date'] = pd.to_datetime(df['Date'], format='%d-%b-%y', errors='coerce')
        df = df.dropna().sort_values('Date')
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return pd.DataFrame()

df = load_data()

if not df.empty:
    st.subheader("Historical Prices")
    
    # Simple line chart
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df['Date'], df['Price'], color='blue', alpha=0.7)
    ax.set_title("Brent Crude Oil Price")
    ax.set_ylabel("Price (USD/Barrel)")
    st.pyplot(fig)
    
    st.subheader("Data Overview")
    st.dataframe(df.head())
    
    st.markdown("### Future Enhancements")
    st.markdown("- Interactive change point detection (PELT/PyMC)")
    st.markdown("- ARIMA/GARCH forecasting widgets")
    st.markdown("- Macroeconomic event overlays")
else:
    st.warning("Data not found. Please ensure BrentOilPrices.csv is in data/raw/")
