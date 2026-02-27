class BinanceFuturesClient:
    def place_order(self, **kwargs):
        # Simulated response
        return {
            "orderId": 123456,
            "status": "FILLED",
            "executedQty": kwargs.get("quantity"),
            "avgPrice": kwargs.get("price", "60000"),
        }