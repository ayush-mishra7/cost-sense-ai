import pathlib
import streamlit as st
from app.forecasting import load_costs, simple_forecast, detect_spikes, aggregate_daily
from app.reports import build_text_summary

st.set_page_config(page_title="CostSenseAI", layout="wide")

data_path = pathlib.Path("data/costs.csv")
df = load_costs(str(data_path))
st.title("CostSenseAI Dashboard")
st.subheader("Cloud spend overview")
st.dataframe(df)

daily = aggregate_daily(df)
st.line_chart(daily.set_index("date")["cost"])

forecast = simple_forecast(df)
if not forecast.empty:
    st.subheader("Simple forecast")
    st.line_chart(forecast.set_index("date")["cost"])

spikes = detect_spikes(df)
st.subheader("Summary and insights")
summary = build_text_summary(df, forecast, spikes)
st.write(summary)
