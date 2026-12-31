from bot.logging_config import logger


def place_order(symbol, side, order_type, quantity, price=None):

    try:

        logger.info(
            f"Order Request => {symbol} {side} {order_type}"
        )

        params = {
            "symbol": symbol.upper(),
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        from bot.client import get_client
        response = get_client().futures_create_order(**params)

        logger.info("Testnet response received")

        return response

    except Exception as e:

        logger.error("Testnet error %s", type(e).__name__)

        raise