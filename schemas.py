from pydantic import BaseModel

class Coin(BaseModel):
    symbol: str
    name: str
    price: float
    change_24h: float
    market_cap: float