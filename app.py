import os
import csv
from fastapi import FastAPI
from typing import List
from schemas import Coin
from services.coingecko_service import fetch_market_data, save_data

BASE_DIR = os.path.dirname(__file__)
DATA_PATH = os.path.join(BASE_DIR, "data")
DATA_FILE = "crypto_market.csv"

def import_coins(file):
    path = os.path.join(DATA_PATH, file)
    try:
        with open(path, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            return [coin for coin in reader]
    except FileNotFoundError:
        return []


app = FastAPI()

@app.post("/update")
def update_data():
    coins = fetch_market_data()
    save_data(coins)
    return {
        "status": "updated",
        "count": len(coins)
    }

@app.get("/crypto", response_model=List[Coin])
def get_crypto():
    coins = import_coins(DATA_FILE)
    return coins
