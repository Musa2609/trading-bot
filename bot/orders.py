def execute_order(client, symbol, side, order_type, quantity, price=None):
    try:
        response = client.place_order(symbol, side, order_type, quantity, price)

        # 🔥 Handle Binance API errors properly
        if isinstance(response, dict) and "code" in response:
            # Binance returns negative codes for errors
            if response["code"] < 0:
                return {
                    "success": False,
                    "error": response.get("msg", "Unknown API error")
                }

        # 🔥 Validate actual success response
        if "orderId" not in response:
            return {
                "success": False,
                "error": "Invalid response from API"
            }

        return {
            "success": True,
            "data": response
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }