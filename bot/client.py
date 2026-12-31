from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("BINANCE_API_KEY")
api_secret = os.getenv("BINANCE_API_SECRET")

def get_client():
    if not api_key or not api_secret:
        raise ValueError("Set the Binance Futures Testnet credentials in .env")
    return Client(api_key, api_secret, testnet=True, ping=False)
