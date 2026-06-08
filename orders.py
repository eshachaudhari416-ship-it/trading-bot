import logging

def place_order(
    client,
    symbol,
    side,
    order_type,
    quantity,
    price=None
):

    response = {
        "orderId": "123456",
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
        "status": "FILLED"
    }

    logging.info(response)

    return response