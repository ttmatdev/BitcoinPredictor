# ₿ BitcoinPredictor

**Machine Learning Bitcoin Price Forecasting — Desktop Application**

> 🎓 *This project was built as my **final year project**

A data science and machine learning desktop application that predicts Bitcoin closing prices using a Gradient Boosting Regressor trained on ~2,500 days of historical data. Features an intuitive Tkinter GUI and MySQL database for persisting predictions.

---

## 📊 Model Performance

All models were trained and evaluated in the included [Jupyter Notebook](notebooks/OmegaV3.ipynb):

| Model | MAE (USD) | R² Score |
|-------|-----------|----------|
| Linear Regression | $1,345 | 0.9917 |
| Random Forest Regressor | $1,255 | 0.9914 |
| **Gradient Boosting Regressor** ✅ | **$1,266** | **0.9916** |

The Gradient Boosting Regressor was selected as the final model for its balance of accuracy and generalization.

---

## 🔬 Data Collection — Built from Scratch

I **did not use pre-packaged datasets**. Instead, I built a custom data collection pipeline using web crawlers and public APIs to gather data from:

- **[Yahoo Finance](https://finance.yahoo.com/)** — Historical Bitcoin prices (Open, Close, High, Low, Volume, Market Cap)
- **[Google Trends](https://trends.google.com/)** — "Buy Bitcoin" and "Sell Bitcoin" search interest (0–100)
- **[CoinGecko](https://www.coingecko.com/)** — Market capitalization data
- **[CryptoWaves](https://www.cryptowaves.app/)** — RSI (Relative Strength Index) values
- **Fear & Greed Index** — Crypto market sentiment (one-hot encoded)

> All data sources are **publicly available** and were accessed in compliance with their terms of service.

The raw CSVs were cleaned, merged by date, and feature-engineered (sentiment = buy − sell, 7-day moving average) before training — all documented in the [Jupyter Notebook](notebooks/OmegaV3.ipynb).

---

## 🚀 Key Features

- **Custom ML Pipeline** — End-to-end: data collection → cleaning → feature engineering → model comparison → deployment
- **Interactive Desktop GUI** — Tkinter-based interface with Bitcoin-themed dark mode design
- **7-Day Moving Average Calculator** — Built-in tool for computing the 7MA from closing prices
- **Input Validation** — Comprehensive checks for numeric ranges, sentiment consistency, and boundary conditions
- **MySQL Integration** — Stores every prediction with timestamp for historical tracking
- **MVC Architecture** — Clean separation of concerns (Model → Service → Controller → View)

---

## 🛠️ Technologies

| Category | Technology |
|----------|------------|
| Language | Python 3.x |
| ML & Data | Scikit-Learn, Pandas, NumPy, Joblib |
| GUI | Tkinter |
| Database | MySQL, `mysql-connector-python` |
| Research | Jupyter Notebook (Google Colab) |

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ttmatdev/BitcoinPredictor.git
cd BitcoinPredictor
```

### 2. Create a Virtual Environment

```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

1. Start a MySQL server (e.g., XAMPP, MAMP, or standalone MySQL).
2. Create a new database and run the script in `sql/createscript.sql`.
3. Configure your connection:
   ```bash
   cp src/config/config.example.ini src/config/config.ini
   ```
   Edit `src/config/config.ini` with your MySQL credentials:
   ```ini
   [database]
   host = localhost
   user = root
   password = your_password
   database = your_database_name
   ```

> **Note:** The app works without a database connection — predictions still run, they just won't be saved.

### 5. Run the Application

```bash
python src/main.py
```

---

## 📂 Project Structure

```
BitcoinPredictor/
├── notebooks/
│   └── OmegaV3.ipynb          # ML research: data analysis, model training & evaluation
├── src/
│   ├── config/                 # Configuration handling (config.ini, template)
│   ├── controllers/            # Business logic — input validation, prediction flow
│   ├── database/               # MySQL connection & persistence layer
│   ├── model/                  # Trained GBR model (gbr_model.pkl) + loader
│   ├── services/               # Prediction service — bridges model ↔ database
│   ├── utils/                  # Logging utilities
│   ├── views/                  # Tkinter UI components (main view, help, links, 7MA calc)
│   └── main.py                # Application entry point
├── sql/                        # Database creation scripts
├── doc/                        # Project documentation (PDF)
├── requirements.txt
└── LICENSE
```

---

## 📓 Jupyter Notebook

The [**OmegaV3.ipynb**](notebooks/OmegaV3.ipynb) notebook is the heart of the ML research process. It documents:

1. **Data loading** from self-collected CSV files
2. **Data cleaning & merging** across 5 different data sources
3. **Feature engineering** (sentiment calculation, rolling averages)
4. **Model comparison**: Linear Regression vs. Random Forest vs. Gradient Boosting
5. **Evaluation metrics**: MAE, MSE, and R² for each model

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
