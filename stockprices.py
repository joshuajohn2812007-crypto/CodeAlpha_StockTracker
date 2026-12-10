STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 125,
}


def main():
    print("=== STOCK PORTFOLIO TRACKER ===")
    print("Available stocks and prices:")
    for name, price in STOCK_PRICES.items():
        print(f"  {name}: ${price}")
    print("Type 'done' when you have finished adding stocks.\n")

    portfolio = []  # list of (name, quantity, value)
    total = 0

    while True:
        name = input("Stock name: ").strip().upper()
        if name == "DONE":
            break
        if name not in STOCK_PRICES:
            print("Stock not found, try again.\n")
            continue

        try:
            qty = int(input("Quantity: "))
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("Enter a whole number greater than 0.\n")
            continue

        value = STOCK_PRICES[name] * qty
        portfolio.append((name, qty, value))
        total += value
        print(f"Added {qty} x {name} = ${value}\n")

    if not portfolio:
        print("No stocks entered.")
        return

    print("\n--- Portfolio Summary ---")
    for name, qty, value in portfolio:
        print(f"{name:<8} x {qty:<5} = ${value}")
    print(f"Total investment: ${total}")

    if input("\nSave to file? (y/n): ").strip().lower() == "y":
        with open("portfolio.txt", "w") as f:
            for name, qty, value in portfolio:
                f.write(f"{name},{qty},{value}\n")
            f.write(f"TOTAL,,{total}\n")
        print("Saved to portfolio.txt")


if __name__ == "__main__":
    main()
