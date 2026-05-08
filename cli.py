import argparse

from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_input
from bot.logging_config import setup_logger


setup_logger()

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

symbol = args.symbol.upper()
side = args.side.upper()
order_type = args.type.upper()
quantity = args.quantity
price = args.price

try:

    validate_input(side, order_type, quantity, price)

    client = get_client()

    response = place_order(
        client,
        symbol,
        side,
        order_type,
        quantity,
        price
    )

    print("\n===== ORDER SUCCESS =====")
    print(f"Order ID: {response['orderId']}")
    print(f"Status: {response['status']}")
    print(f"Executed Quantity: {response['executedQty']}")

except Exception as e:

    print(f"\nError: {e}")