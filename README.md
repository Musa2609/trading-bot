# Binance Futures Trading Bot (Demo)

## Overview
This is a CLI-based Python application that places MARKET and LIMIT orders on Binance Futures Demo (Testnet).  
It demonstrates backend API integration, input validation, error handling, and structured logging.

---

## Project Structure

trading_bot/

- bot/
  - client.py           # Binance API client (REST)
  - orders.py           # Order execution logic
  - validators.py       # Input validation
  - logging_config.py   # Logging setup
- cli.py                # CLI entry point
- requirements.txt
- README.md

---

## Setup

1. Go to Binance Demo Trading:
   https://demo.binance.com

2. Generate API keys

3. Create a `.env` file in the root directory:

API_KEY=your_api_key  
API_SECRET=your_api_secret  

---

## Installation

Install dependencies:

pip install -r requirements.txt

---

## Usage

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 80000

---

## Features

- CLI-based order execution
- Binance Futures Demo API integration
- Input validation (symbol, side, type, quantity, price)
- Proper error handling for API failures
- Structured logging of requests and responses

---

## Logging

Logs are stored in `trading.log` and include:
- API requests
- API responses
- Errors (if any)

---

## Notes

- This project uses Binance Futures Demo environment (no real money involved)
- API keys are stored securely using `.env`
- `.env` is excluded from version control