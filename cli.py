import argparse

from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)

parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

parser.add_argument("--symbol", required=True, help="Trading pair (e.g. BTCUSDT)")
parser.add_argument("--side", required=True, help="BUY or SELL")
parser.add_argument("--type", required=True, help="MARKET or LIMIT")
parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)")

args = parser.parse_args()

try:
    validate_side(args.side)
    validate_order_type(args.type)
    validate_quantity(args.quantity)
    validate_price(args.type, args.price)

    print("\n========== ORDER REQUEST ==========")
    print(f"Symbol    : {args.symbol}")
    print(f"Side      : {args.side}")
    print(f"Type      : {args.type}")
    print(f"Quantity  : {args.quantity}")

    if args.type.upper() == "LIMIT":
        print(f"Price     : {args.price}")

    response = place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price,
    )

    print("\n========== ORDER RESPONSE ==========")
    print("Order ID      :", response.get("orderId"))
    print("Status        :", response.get("status"))
    print("Executed Qty  :", response.get("executedQty"))
    print("Average Price :", response.get("avgPrice", "N/A"))

    print("\n✅ Order placed successfully!")

except Exception as e:
    print("\n❌ Order Failed!")
    print("Reason:", e)