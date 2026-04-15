import argparse
import os
import logging
from dotenv import load_dotenv

from bot.client import BinanceClient
from bot.orders import execute_order
from bot.validators import validate_order
from bot.logging_config import setup_logger

# Setup logging
setup_logger()

# Load env variables
load_dotenv()
api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")

# CLI arguments
parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
parser.add_argument("--side", required=True, help="BUY or SELL")
parser.add_argument("--type", required=True, help="MARKET or LIMIT")
parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
parser.add_argument("--price", type=float, help="Price (required for LIMIT)")

args = parser.parse_args()

try:
    # Validate input
    validate_order(args.symbol, args.side, args.type, args.quantity, args.price)

    # Log request
    logging.info(
        f"Request: symbol={args.symbol}, side={args.side}, "
        f"type={args.type}, quantity={args.quantity}, price={args.price}"
    )

    # Initialize client
    client = BinanceClient(api_key, api_secret)

    # Execute order
    result = execute_order(
        client,
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    if result["success"]:
        data = result["data"]

        # Fallbacks for LIMIT response issues
        symbol = data.get("symbol", args.symbol)
        side = data.get("side", args.side)
        order_type = data.get("type", args.type)

        print("\n========== ORDER SUMMARY ==========")
        print("✅ Order placed successfully\n")

        print(f"Symbol        : {symbol}")
        print(f"Side          : {side}")
        print(f"Order Type    : {order_type}")
        print(f"Order ID      : {data.get('orderId')}")
        print(f"Status        : {data.get('status')}")
        print(f"Executed Qty  : {data.get('executedQty')}")

        # Optional avg price
        avg_price = data.get("avgPrice")
        if avg_price and float(avg_price) > 0:
            print(f"Avg Price     : {avg_price}")

        print("===================================\n")

        logging.info(f"Response: {data}")

    else:
        print("\n❌ Order failed")
        print(result["error"])
        logging.error(result["error"])

except Exception as e:
    print("\n❌ Validation Error:", str(e))
    logging.error(str(e))