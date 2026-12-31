![Animated illustration of Futures CLI](docs/project-motion.svg)

# Binance Futures Testnet CLI

Submit a single simulated market or limit order from a terminal. The [CLI](cli.py) validates the side, order type, quantity and price before the [order adapter](bot/orders.py) creates a testnet client. There is no automatic strategy.

## Start without submitting an order

```sh
python -m pip install -r requirements.txt
python cli.py --help
```

Create a local `.env` with BINANCE_API_KEY and BINANCE_API_SECRET from your testnet account. Keep live keys and logs out of Git.

## Testnet examples

These commands submit test orders. Use a positive finite quantity. A LIMIT order also needs a positive price. Exchange filters still apply.

```sh
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000
```

Check the order ID, status and executed quantity separately. Acceptance does not guarantee a fill. A validation error exits with a nonzero status.

---

<p align="center">
  <a href="https://github.com/rishav-84ya"><img src="https://raw.githubusercontent.com/rishav-84ya/rishav-84ya/main/art/rishav.png" width="54" height="54" alt="Rishav Chaurasiya pixel portrait"></a><br>
  <strong>Rishav Chaurasiya</strong><br>
  <a href="https://github.com/rishav-84ya">GitHub profile · @rishav-84ya</a> &nbsp; · &nbsp; <a href="https://github.com/rishav-84ya/binance-futures-trading-bot">Repository</a> &nbsp; · &nbsp; <a href="https://github.com/rishav-84ya?tab=repositories">All projects</a>
</p>
