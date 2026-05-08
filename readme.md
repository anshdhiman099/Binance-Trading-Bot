# Binance Futures Testnet Trading Bot

## Features
- MARKET Orders
- LIMIT Orders
- BUY and SELL support
- CLI based input
- Logging
- Error handling

---

## Setup

### Install dependencies

pip install -r requirements.txt

---

## Configure API Keys

Create a `.env` file:

API_KEY=your_api_key
API_SECRET=your_secret_key

---

## Run MARKET Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

---

## Run LIMIT Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 200000

---

## Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
├── cli.py
├── requirements.txt
├── .env
└── README.md