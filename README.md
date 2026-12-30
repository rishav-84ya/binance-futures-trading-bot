<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:000000,100:087F35&height=220&section=header&text=Binance%20Futures%20Testnet%20Bot&fontSize=38&fontColor=FFFFFF&animation=fadeIn" alt="Binance Futures Testnet Bot"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=19&pause=1000&color=39FF88&center=true&vCenter=true&width=650&lines=Python;CLI;Testnet" alt="Python | CLI | Testnet"/>

| **Python** | **CLI** | **Testnet** |
| :---: | :---: | :---: |
| ![Project](https://img.shields.io/badge/PROJECT-000000?style=for-the-badge&labelColor=087F35) | ![Code](https://img.shields.io/badge/SOURCE-000000?style=for-the-badge&logo=github) | ![Lab](https://img.shields.io/badge/RISHAV-LAB-087F35?style=for-the-badge) |

</div>

---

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