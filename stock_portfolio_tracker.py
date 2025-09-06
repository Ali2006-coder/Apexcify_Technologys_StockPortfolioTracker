stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 310
}

while True:
    stock_name = input("Enter stock symbol (AAPL, TSLA, GOOG, MSFT) or 'exit' to quit: ").upper()

    if stock_name == "EXIT":
        print("Exiting program...")
        break

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))
        price = stock_prices[stock_name]
        total = price * quantity
        print(f"Summary: {stock_name}, Quantity: {quantity}, Total: ${total}")
        print(f"You invested ${total} in {stock_name}.\n")
    else:
        print("Stock not found in list.\n")