# Binance Futures Testnet Trading Bot

Simple Python trading bot for Binance Futures Testnet.

## Features

- MARKET orders
- LIMIT orders
- BUY / SELL support
- CLI arguments
- Logging
- Error handling
- Input validation

---

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Add API Keys

Create `.env`

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_secret_key
```

---

## Run MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

## Run LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000
```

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
└── README.md

---

## Assumptions

- Uses Binance Futures Testnet
- Uses python-binance library
- LIMIT orders require price