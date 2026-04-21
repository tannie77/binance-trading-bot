# Binance Futures Trading Bot

## Setup
1. Install dependencies:
pip install -r requirements.txt

2. Add your Binance Testnet API keys

## Run

MARKET:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01 --api_key YOUR_KEY --api_secret YOUR_SECRET

LIMIT:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 30000 --api_key YOUR_KEY --api_secret YOUR_SECRET

## Notes
- Uses Binance Futures Testnet
- Supports MARKET & LIMIT orders