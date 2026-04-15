import time
import hmac
import hashlib
import requests


class BinanceClient:
    BASE_URL = "https://demo-fapi.binance.com"

    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret

    def _sign(self, params):
        query_string = "&".join([f"{k}={v}" for k, v in params.items()])
        return hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()

    def place_order(self, symbol, side, order_type, quantity, price=None):
        endpoint = "/fapi/v1/order"

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": str(quantity),  # 🔥 IMPORTANT
            "timestamp": int(time.time() * 1000),
        }

        # LIMIT order specific fields
        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")

            params["price"] = str(price)        # 🔥 IMPORTANT
            params["timeInForce"] = "GTC"

        # Sign request
        params["signature"] = self._sign(params)

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        response = requests.post(
            self.BASE_URL + endpoint,
            headers=headers,
            params=params
        )

        # 🔍 Debug (IMPORTANT — remove later if needed)
        print("\n🔍 RAW RESPONSE:")
        print(response.text)

        return response.json()