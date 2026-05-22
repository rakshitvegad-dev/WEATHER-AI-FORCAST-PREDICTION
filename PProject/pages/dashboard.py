# Pages/Dashboard.py
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(layout="wide")

# ================= CRITICAL CSS VISIBILITY FIX =================
st.markdown("""
<style>
[data-testid="stAppViewContainer"] { 
    background: linear-gradient(to right, #f8fbff, #ffffff); 
}
.block-container { 
    padding-top: 2rem; 
    color: #0f172a; 
}

/* Explicit text color rules for metrics components */
[data-testid="stMetricValue"], 
[data-testid="stMetricLabel"],
[data-testid="stMetricDelta"],
[data-testid="stMetricValue"] div,
[data-testid="stMetricLabel"] div {
    color: #0f172a !important;
    -webkit-text-fill-color: #0f172a !important;
    opacity: 1 !important;
}

[data-testid="metric-container"] {
    background: rgba(255,255,255,0.8);
    border-radius: 12px;
    padding: 12px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.08);
}
h1, h2, h3, h4 { color: #0f172a; }
</style>
""", unsafe_allow_html=True)

st.title("📊 Climate Change Historical Metrics")

# Benchmark Data Arrays
years = list(range(1980, 2025))
temperature = [14.0 + (y-1980)*0.022 + ((y%4)-2)*0.04 for y in years]
co2 = [340 + (y-1980)*2.4 for y in years]
df = pd.DataFrame({"Year": years, "Temperature": temperature, "CO2": co2})

# KPI Grid Layout
col1, col2, col3, col4 = st.columns(4)
col1.metric("Mean Temp Span", f"{df['Temperature'].mean():.2f}°C")
col2.metric("Max Trapped CO2", f"{df['CO2'].iloc[-1]:.1f} ppm")
col3.metric("Total Net Temp Delta", f"{df['Temperature'].iloc[-1] - df['Temperature'].iloc[0]:.2f}°C")
risk_assessment = "High Risk Margin" if df['Temperature'].iloc[-1] > 14.8 else "Moderate Stability"
col4.metric("Structural Risk Index", risk_assessment)

st.markdown("### 🎛️ Filter Data Horizon")
year_range = st.slider("Select Dataset Window", int(df['Year'].min()), int(df['Year'].max()), (2000, 2024))
filtered_df = df[(df['Year'] >= year_range[0]) & (df['Year'] <= year_range[1])]

st.markdown("### 🌡️ Verified Temperature Baseline Trend")
fig_temp = go.Figure()
fig_temp.add_trace(go.Scatter(x=filtered_df["Year"], y=filtered_df["Temperature"], mode='lines+markers', name='Observed Metrics', line=dict(color='#0284c7')))
st.plotly_chart(fig_temp, use_container_width=True)

st.markdown("### 🌍 Carbon Dioxide Concentration Scales")
fig_co2 = go.Figure()
fig_co2.add_trace(go.Scatter(x=filtered_df["Year"], y=filtered_df["CO2"], mode='lines', name='CO2 Scaling', line=dict(color='#b91c1c')))
st.plotly_chart(fig_co2, use_container_width=True)