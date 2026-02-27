import logging
from bot.client import BinanceFuturesClient
from bot.validators import validate_side, validate_order_type

def execute_order(symbol, side, order_type, quantity, price=None):
    validate_side(side)
    validate_order_type(order_type, price)

    client = BinanceFuturesClient()

    order_data = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        order_data["price"] = price

    logging.info(f"Placing order: {order_data}")

    response = client.place_order(**order_data)

    logging.info(f"Response: {response}")

    return response