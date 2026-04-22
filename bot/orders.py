from bot.client import get_client
import logging

client = get_client()

def place_market_order(symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logging.info(f"Market Order Success: {order}")
        return order
    except Exception as e:
        logging.error(f"Market Order Failed: {e}")
        raise


def place_limit_order(symbol, side, quantity, price):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=price
        )
        logging.info(f"Limit Order Success: {order}")
        return order
    except Exception as e:
        logging.error(f"Limit Order Failed: {e}")
        raise