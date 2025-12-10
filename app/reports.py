from typing import List
import pandas as pd

def build_text_summary(df: pd.DataFrame, forecast: pd.DataFrame, spikes: List[pd.Series]) -> str:
    total = float(df["cost"].sum()) if not df.empty else 0.0
    last = df.sort_values("date")["cost"].iloc[-1] if not df.empty else 0.0
    parts = []
    parts.append(f"Total cost in period: ${total:.2f}.")
    parts.append(f"Last day spend: ${last:.2f}.")
    if spikes:
        parts.append(f"{len(spikes)} cost spikes detected.")
    if not forecast.empty:
        fut = float(forecast["cost"].iloc[-1])
        parts.append(f"Projected cost on last forecasted day: ${fut:.2f}.")
    parts.append("Consider rightsizing underutilized instances, cleaning unused storage, and scheduling non-critical workloads.")
    return " ".join(parts)
