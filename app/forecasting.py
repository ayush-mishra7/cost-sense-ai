import pandas as pd
import numpy as np

def load_costs(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["date"])
    df = df.sort_values("date")
    return df

def aggregate_daily(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("date", as_index=False)["cost"].sum()

def simple_forecast(df: pd.DataFrame, periods: int = 7) -> pd.DataFrame:
    daily = aggregate_daily(df)
    if len(daily) == 0:
        return daily
    mean_growth = 0.02
    last_date = daily["date"].iloc[-1]
    last_cost = daily["cost"].iloc[-1]
    rows = []
    for i in range(1, periods + 1):
        next_date = last_date + pd.Timedelta(days=i)
        last_cost = last_cost * (1 + mean_growth)
        rows.append({"date": next_date, "cost": float(last_cost)})
    future = pd.DataFrame(rows)
    return future

def detect_spikes(df: pd.DataFrame, threshold: float = 1.2):
    daily = aggregate_daily(df)
    spikes = []
    for i in range(1, len(daily)):
        prev = daily.iloc[i - 1]["cost"]
        cur = daily.iloc[i]["cost"]
        if prev > 0 and cur / prev >= threshold:
            spikes.append(daily.iloc[i])
    return spikes
