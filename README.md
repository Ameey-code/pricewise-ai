# PriceWise AI 🛒

**Financial Inclusion Tool for Students & Low-Income Urban Nigerians**

PriceWise AI helps everyday Nigerians track market prices for essential goods,
predict upcoming price trends, and get simple Buy/Wait advice — all in a fast,
mobile-friendly interface.

> Built under the **3MTT Programme** | Pillar: **Financial Inclusion**

---

## Features

- 📈 Price trend charts for common market items (rice, tomatoes, cooking oil, etc.)
- 🤖 ML-powered Buy/Wait recommendation
- 📊 Historical price data from local CSV
- 🔔 Simple, plain-English advice cards
- 📱 Mobile-first responsive UI

---

## Project Structure

```
pricewise-ai/
├── backend/
│   ├── app.py               # Flask REST API
│   └── requirements.txt
├── frontend/
│   ├── public/
│   │   └── index.html
│   └── src/
│       ├── App.js
│       ├── App.css
│       ├── index.js
│       ├── components/
│       │   ├── Header.js
│       │   ├── ItemSelector.js
│       │   ├── PriceTrend.js
│       │   └── AdviceCard.js
│       └── services/
│           └── api.js
├── ml/
│   └── price_predictor.py   # ML stub (replace with real model)
├── data/
│   └── prices.csv           # Sample price data
└── README.md
```

---

## Run Instructions

### 1. Backend Setup
```bash
# Python 3.9+ required
cd backend/
python -m venv venv          # optional but recommended
source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
# → API available at http://localhost:5000/
```

### 2. Frontend Setup
```bash
cd frontend/
npm install
npm start
# → App available at http://localhost:3000/
```

### 3. Connecting Frontend & Backend
- Frontend calls `http://localhost:5000/` by default
- To change the API URL, edit `frontend/src/services/api.js` → update `BASE_URL`

### 4. ML Integration
- Open `ml/price_predictor.py`
- Replace the `predict_price()` stub with a real model:
  - Linear Regression (scikit-learn)
  - Facebook Prophet (good for seasonal food prices)
  - ARIMA / SARIMA (statsmodels)
- The Flask backend calls this module directly

### 5. Adding New Items
1. Add rows to `data/prices.csv`
2. Add the item name to the dropdown in `frontend/src/components/ItemSelector.js`
3. Update `ml/price_predictor.py` if item-specific logic is needed

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/items` | List all tracked items |
| GET | `/api/prices/<item>` | Historical prices for an item |
| GET | `/api/predict/<item>` | ML price prediction + Buy/Wait advice |

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18, Recharts, Axios |
| Backend | Python 3.9+, Flask, Flask-CORS |
| ML | scikit-learn (stub), Prophet-ready |
| Data | CSV (upgradeable to SQLite/Postgres) |

---

## 3MTT Alignment

- **Pillar**: Financial Inclusion
- **SDG**: SDG 1 (No Poverty), SDG 10 (Reduced Inequalities)
- **Target Users**: Students, market traders, low-income urban households
- **Key Value**: Data-driven price awareness to prevent overpaying for essentials

---

## License
MIT — Free for educational and non-commercial use.
