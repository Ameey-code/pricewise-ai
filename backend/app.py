"""
backend/app.py
--------------
PriceWise AI — Flask REST API

Endpoints:
  GET /api/items             → List all tracked items
  GET /api/prices/<item>     → Historical price data for an item
  GET /api/predict/<item>    → ML prediction + Buy/Wait advice

Run:
  python app.py   →  http://localhost:5000/

Author: PriceWise AI Team
3MTT Pillar: Financial Inclusion
"""

import os
import sys
import csv
from flask import Flask, jsonify, abort
from flask_cors import CORS

# ── Add project root to path so we can import ml/ ────────────────────────────
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

from ml.price_predictor import predict_price, load_item_prices

# ── App Setup ─────────────────────────────────────────────────────────────────
app = Flask(__name__)

# Allow all origins in development (restrict in production!)
CORS(app)

DATA_PATH = os.path.join(PROJECT_ROOT, "data", "prices.csv")


# ── Helper ────────────────────────────────────────────────────────────────────

def get_all_items() -> list[str]:
    """Read unique item names from the CSV data file."""
    items = set()
    try:
        with open(DATA_PATH, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                items.add(row["item"].strip())
    except FileNotFoundError:
        app.logger.error(f"Data file not found: {DATA_PATH}")
    return sorted(list(items))


# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Health check / welcome route."""
    return jsonify({
        "app": "PriceWise AI",
        "version": "1.0.0",
        "status": "running",
        "description": "Nigerian market price tracker & predictor",
        "endpoints": [
            "GET /api/items",
            "GET /api/prices/<item>",
            "GET /api/predict/<item>"
        ]
    })


@app.route("/api/items", methods=["GET"])
def list_items():
    """
    Return all items currently tracked in the data file.

    Response:
        {
          "items": ["Garri (25kg)", "Onions (bag)", "Rice (50kg)", ...]
        }
    """
    items = get_all_items()
    return jsonify({"items": items})


@app.route("/api/prices/<path:item_name>", methods=["GET"])
def get_prices(item_name: str):
    """
    Return full historical price series for a specific item.

    URL example: /api/prices/Rice (50kg)

    Response:
        {
          "item": "Rice (50kg)",
          "count": 16,
          "history": [
            {"date": "2024-01-01", "price": 42000},
            ...
          ]
        }
    """
    records = load_item_prices(item_name)

    if not records:
        abort(404, description=f"No data found for item: '{item_name}'")

    return jsonify({
        "item": item_name,
        "count": len(records),
        "history": records
    })


@app.route("/api/predict/<path:item_name>", methods=["GET"])
def get_prediction(item_name: str):
    """
    Run the ML model and return prediction + Buy/Wait advice.

    URL example: /api/predict/Rice (50kg)

    Response:
        {
          "item": "Rice (50kg)",
          "current_price": 52000,
          "predicted_price": 53500,
          "prediction_date": "2024-04-29",
          "advice": {
            "advice": "BUY NOW",
            "reason": "Prices expected to rise by ~2.9% next week...",
            "confidence": "Medium",
            "change_pct": 2.9
          },
          "history": [...]
        }
    """
    result = predict_price(item_name)

    if "error" in result:
        abort(404, description=result["error"])

    return jsonify(result)


# ── Error Handlers ────────────────────────────────────────────────────────────

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": str(e)}), 404


@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "Internal server error", "details": str(e)}), 500


# ── Entry Point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 50)
    print("  PriceWise AI — Backend API")
    print("  Running at: http://localhost:5000/")
    print("  Press Ctrl+C to stop")
    print("=" * 50)
    app.run(debug=True, host="0.0.0.0", port=5000)