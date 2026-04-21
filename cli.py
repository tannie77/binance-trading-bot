import argparse
from client import BinanceClient
from validators import validate_order
from orders import execute_order
from logging_config import setup_logging


def main():
    setup_logging()

    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    parser.add_argument("--api_key", required=True)
    parser.add_argument("--api_secret", required=True)

    args = parser.parse_args()

    try:
        validate_order(args.symbol, args.side, args.type, args.quantity, args.price)

        client = BinanceClient(args.api_key, args.api_secret)

        response = execute_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\nOrder Summary:")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.quantity}")
        if args.price:
            print(f"Price: {args.price}")

        print("\nResponse:")
        print(response)

        if "orderId" in response:
            print("\nSUCCESS: Order placed successfully")
        else:
            print("\nFAILED: Order not placed")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()