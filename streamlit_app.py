"""
AI-Driven Reservoir Production Forecasting: decision-support prototype.
Educational app using SYNTHETIC data. Not for real operating decisions.

Folder layout expected in the GitHub repository:
    streamlit_app.py
    requirements.txt
    data/reservoir_analysis_ready.csv
    data/predictions.csv
    data/model_metrics.csv
    data/per_well_mae.csv
    data/forecast_next_month.csv
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Reservoir Production Forecasting", layout="wide")

DATA_DIR = "data" if os.path.isdir("data") else "."


@st.cache_data
def load(name, **kwargs):
    return pd.read_csv(os.path.join(DATA_DIR, name), **kwargs)


history = load("reservoir_analysis_ready.csv", parse_dates=["Production_Date"])
preds = load("predictions.csv", parse_dates=["origin_date"])
metrics = load("model_metrics.csv")
per_well = load("per_well_mae.csv")
forecast = load("forecast_next_month.csv")

st.title("AI-Driven Reservoir Production Forecasting")
st.warning(
    "Educational prototype using synthetic data. Forecasts are estimates and must not be "
    "used for field operating, intervention, investment or commercial decisions."
)

wells = sorted(history["Well_ID"].unique())
well = st.sidebar.selectbox("Select a well", wells)
show = st.sidebar.multiselect(
    "Methods to show in the backtest",
    ["persistence", "arps", "linear_regression", "random_forest"],
    default=["persistence", "arps", "linear_regression"],
)

h = history[history["Well_ID"] == well]
p = preds[preds["Well_ID"] == well]
f = forecast[forecast["Well_ID"] == well].iloc[0]

# ---- next-month forecast
st.subheader(f"Next-month forecast for {well}")
c1, c2, c3 = st.columns(3)
c1.metric("Last recorded oil rate (STB/day)", f"{f['last_actual_oil_rate']:.1f}")
c2.metric(f"Forecast ({f['method_used']})", f"{f['forecast']:.1f}",
          delta=f"{f['forecast'] - f['last_actual_oil_rate']:.1f}")
c3.metric("80% range (STB/day)", f"{f['lower_80']:.1f} to {f['upper_80']:.1f}")
st.caption(f"Forecast month: {str(f['forecast_month'])[:10]}. The range comes from past backtest errors and is not a guarantee.")

# ---- history chart
st.subheader("Oil-rate history")
fig, ax = plt.subplots(figsize=(9, 3.5))
ax.plot(h["Production_Date"], h["Oil_rate_STBd"], "k-o", ms=3, label="actual")
ax.errorbar([pd.to_datetime(f["forecast_month"])], [f["forecast"]],
            yerr=[[f["forecast"] - f["lower_80"]], [f["upper_80"] - f["forecast"]]],
            fmt="rs", capsize=4, label="forecast with 80% range")
ax.set_ylabel("Oil rate (STB/day)"); ax.grid(alpha=0.25); ax.legend()
st.pyplot(fig)

# ---- backtest chart
st.subheader("Backtest: how each method did in months 13 to 24")
fig2, ax2 = plt.subplots(figsize=(9, 3.5))
ax2.plot(p["target_month_no"], p["actual"], "k-o", label="actual")
for m in show:
    ax2.plot(p["target_month_no"], p[m], "--", label=m)
ax2.set_xlabel("Month being predicted"); ax2.set_ylabel("Oil rate (STB/day)")
ax2.grid(alpha=0.25); ax2.legend()
st.pyplot(fig2)

# ---- metrics
st.subheader("Model comparison (all wells)")
st.dataframe(metrics)
st.subheader(f"Error for {well} (MAE, STB/day)")
st.dataframe(per_well[per_well["Well_ID"] == well])

with st.expander("Limitations (please read)"):
    st.markdown(
        "- Synthetic data: 12 wells, 24 months. Results show a workflow, not real-field performance.\n"
        "- Only 12 test months per well; do not generalise.\n"
        "- A decline-curve baseline may beat machine learning on smooth, small datasets.\n"
        "- Correlation and feature importance do not prove physical cause."
    )
