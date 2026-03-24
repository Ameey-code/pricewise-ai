"""
ml/price_predictor.py
---------------------
PriceWise AI — ML Stub for Price Prediction

CURRENT STATE: Uses simple linear regression on recent data points.
TO UPGRADE: Replace predict_price() with Prophet, ARIMA, or a trained model.

Author: PriceWise AI Team
3MTT Pillar: Financial Inclusion
"""

import os
import csv
from datetime import datetime, timedelta

# ── Optional imports (uncomment when you add the real model) ──────────────────
# from sklearn.linear_model import LinearRegression
# import numpy as np
# from prophet import Prophet
# import pandas as pd
# ─────────────────────────────────────────────────────────────────────────────

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "prices.csv")


def load_item_prices(item_name: str) -> list[dict]:
    """
    Load historical price records for a given item from the CSV file.

    Args:
        item_name: Name of the item (must match 'item' column in CSV)

    Returns:
        List of dicts: [{"date": "2024-01-01", "price": 42000}, ...]
    """
    records = []
    try:
        with open(DATA_PATH, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["item"].strip().lower() == item_name.strip().lower():
                    records.append({
                        "date": row["date"].strip(),
                        "price": float(row["price_naira"])
                    })
    except FileNotFoundError:
        print(f"[ERROR] Data file not found: {DATA_PATH}")
    return sorted(records, key=lambda x: x["date"])


def simple_linear_trend(prices: list[float]) -> float:
    """
    Fit a basic linear trend to recent prices and project the next value.

    This is the STUB implementation. Replace with a proper ML model.

    Args:
        prices: Ordered list of recent prices (oldest → newest)

    Returns:
        Predicted next price (float)
    """
    if len(prices) < 2:
        # Not enough data — return last known price
        return prices[-1] if prices else 0.0

    n = len(prices)
    # Simple slope from first to last point
    slope = (prices[-1] - prices[0]) / (n - 1)
    predicted = prices[-1] + slope
    return round(predicted, 2)

    # ── UPGRADE OPTION A: scikit-learn LinearRegression ──────────────────────
    # import numpy as np
    # from sklearn.linear_model import LinearRegression
    # X = np.arange(n).reshape(-1, 1)
    # y = np.array(prices)
    # model = LinearRegression().fit(X, y)
    # return round(float(model.predict([[n]])[0]), 2)
    # ─────────────────────────────────────────────────────────────────────────

    # ── UPGRADE OPTION B: Facebook Prophet ───────────────────────────────────
    # import pandas as pd
    # from prophet import Prophet
    # df = pd.DataFrame({"ds": pd.date_range(end=pd.Timestamp.today(), periods=n, freq="W"),
    #                    "y": prices})
    # m = Prophet(weekly_seasonality=True)
    # m.fit(df)
    # future = m.make_future_dataframe(periods=1, freq="W")
    # forecast = m.predict(future)
    # return round(float(forecast["yhat"].iloc[-1]), 2)
    # ─────────────────────────────────────────────────────────────────────────


def generate_advice(current_price: float, predicted_price: float) -> dict:
    """
    Generate Buy/Wait advice based on predicted price direction.

    Logic:
    - If predicted price is MORE than 3% higher → BUY NOW (price rising)
    - If predicted price is MORE than 3% lower  → WAIT  (price falling)
    - Otherwise                                 → NEUTRAL

    Args:
        current_price:   Most recent recorded price
        predicted_price: ML-predicted next price

    Returns:
        dict with keys: advice, reason, confidence, change_pct
    """
    if current_price == 0:
        return {
            "advice": "UNKNOWN",
            "reason": "Insufficient data to make a recommendation.",
            "confidence": "Low",
            "change_pct": 0
        }

    change_pct = ((predicted_price - current_price) / current_price) * 100
    change_pct = round(change_pct, 1)

    if change_pct > 3:
        return {
            "advice": "BUY NOW",
            "reason": (
                f"Our model predicts prices will rise by about {change_pct}% next week. "
                "Buying now could save you money."
            ),
            "confidence": "Medium" if abs(change_pct) < 10 else "High",
            "change_pct": change_pct
        }
    elif change_pct < -3:
        return {
            "advice": "WAIT",
            "reason": (
                f"Prices may drop by about {abs(change_pct)}% next week. "
                "Consider waiting a few days before buying."
            ),
            "confidence": "Medium" if abs(change_pct) < 10 else "High",
            "change_pct": change_pct
        }
    else:
        return {
            "advice": "NEUTRAL",
            "reason": (
                "Prices are expected to stay roughly the same. "
                "Buy based on your current needs."
            ),
            "confidence": "Medium",
            "change_pct": change_pct
        }


def predict_price(item_name: str) -> dict:
    """
    Main prediction entry point called by the Flask API.

    Args:
        item_name: Name of the market item

    Returns:
        dict with full prediction result including history, prediction, and advice
    """
    records = load_item_prices(item_name)

    if not records:
        return {
            "item": item_name,
            "error": f"No price data found for '{item_name}'",
            "history": [],
            "predicted_price": None,
            "advice": None
        }

    # Use last 8 weeks of data for trend (or all if fewer)
    recent = records[-8:]
    prices = [r["price"] for r in recent]
    current_price = prices[-1]

    predicted_price = simple_linear_trend(prices)
    advice = generate_advice(current_price, predicted_price)

    # Build next-week date label
    last_date = datetime.strptime(records[-1]["date"], "%Y-%m-%d")
    next_date = (last_date + timedelta(weeks=1)).strftime("%Y-%m-%d")

    return {
        "item": item_name,
        "current_price": current_price,
        "predicted_price": predicted_price,
        "prediction_date": next_date,
        "advice": advice,
        "history": records  # Full history for the chart
    }


# ── Quick test ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import json
    result = predict_price("Rice (50kg)")
    print(json.dumps(result, indent=2))
