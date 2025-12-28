import requests
import os
import csv

URL = "https://api.coingecko.com/api/v3/coins/markets"
API_KEY = os.getenv("COINGECKO_API_KEY")
if not API_KEY:
    raise RuntimeError("Missing COINGECKO_API_KEY")
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
OUTPUT_PATH = os.path.join(BASE_DIR, "data")
OUTPUT_FILE = "crypto_market.csv"
FIELDNAMES = ["symbol", "name", "price", "change_24h", "market_cap"]

def is_valid_coin(coin):
    if coin["symbol"] is None or coin["symbol"] == "":
        return False
    if coin["name"] is None or coin["name"] == "":
        return False
    if coin["current_price"] is None or coin["current_price"] <= 0:
        return False
    if coin["price_change_percentage_24h"] is None:
        return False
    if coin["market_cap"] is None or coin["market_cap"] <= 0:
        return False
    return True

def fetch_market_data(per_page: int = 5, page: int = 1) -> list[dict]:
    response = requests.get(
        url=URL,
        params={
            "vs_currency": "usd",
            "per_page": per_page,
            "page": page,
            "order": "market_cap_desc",
            "price_change_percentage": "24h"
        },
        headers={
            "x-cg-demo-api-key": API_KEY
        },
        timeout=20
    )
    response.raise_for_status()
    return [
        {
            "symbol": c["symbol"],
            "name": c["name"],
            "price": c["current_price"],
            "change_24h": c["price_change_percentage_24h"],
            "market_cap": c["market_cap"]
        }
        for c in response.json()
        if is_valid_coin(c)
    ]

def save_data(coins: list[dict]):
    os.makedirs(OUTPUT_PATH, exist_ok=True)
    path = os.path.join(OUTPUT_PATH, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(coins)