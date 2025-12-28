# Crypto Market Service

A lightweight backend service that fetches cryptocurrency market data from a public API, stores snapshots locally, and exposes a clean API for client applications.

The service is designed to decouple frontend clients from third-party APIs by acting as a controlled data layer.

## Features

- Fetches real-time cryptocurrency market data from an external API
- Validates and normalizes incoming data
- Stores market snapshots in CSV format
- Exposes a REST API for accessing stored data
- Simple architecture, easy to extend with a database or async processing

## Data Source

Market data is retrieved from a public cryptocurrency API CoinGecko.

Each record includes:

- Symbol
- Name
- Current price
- 24h price change
- Market capitalization

API credentials should be provided via environment variables and are not stored in the repository.

## API Endpoints

`POST /update`

Fetches the latest market data from the external API and stores it locally.

**Purpose:**

- Keeps a local snapshot of market data
- Shields clients from rate limits and external API downtime

`GET /crypto`

Returns the most recently stored market data.

**Purpose:**

- Provides fast, predictable access for frontend or other services
- Does not call the external API directly

## Project Structure
```
crypto_market_service/
├── app.py
├── services/
│   └── coingecko-service.py
├── data/
│   └── crypto_market.csv
├── schemas.py
├── requirements.txt
└── README.md
```

## How to Run

1. Install dependencies:
```
pip install -r requirements.txt
```
2. Start the API server:
```
uvicorn app:app --reload
```
3. Open API documentation:
```
http://127.0.0.1:8000/docs
```

## Use Cases

- Frontend dashboards displaying crypto market data
- Scheduled background jobs for market snapshots
- Lightweight data aggregation services
- Prototyping and MVP backends

## Notes

- Data is stored locally in CSV format for simplicity.
- The service can be extended to use SQLite or PostgreSQL.
- External API calls are isolated for easy replacement or mocking.