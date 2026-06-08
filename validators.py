def validate_order(order_type, price):

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError(
            "Order type must be MARKET or LIMIT"
        )

    if order_type == "LIMIT" and price is None:
        raise ValueError(
            "LIMIT order requires price"
        )