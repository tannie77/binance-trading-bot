import logging

def execute_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Placing order: {symbol}, {side}, {order_type}, qty={quantity}, price={price}")

        response = client.place_order(symbol, side, order_type, quantity, price)

        logging.info(f"Response: {response}")

        return response

    except Exception as e:
        logging.error(f"Error placing order: {e}")
        return {"error": str(e)}