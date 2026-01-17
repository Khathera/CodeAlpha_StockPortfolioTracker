# simple stock portfolio tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330
}

print("Welcome to Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))

stock_name = input("Enter stock name (example: AAPL): ").upper()
qty = int(input("Enter quantity: "))

print("You entered:", stock_name, "Quantity:", qty)

# check if stock exists and calculate total value
if stock_name in stock_prices:
    price = stock_prices[stock_name]
    total_value = price * qty

    print("\nStock:", stock_name)
    print("Price per share:", price)
    print("Quantity:", qty)
    print("Total investment value:", total_value)
else:
    print("Sorry, this stock is not available.")


# save the result to a text file
save = input("\nDo you want to save this result? (yes/no): ").lower()

if save == "yes" and stock_name in stock_prices:
    with open("portfolio.txt", "a") as file:
        file.write(f"Stock: {stock_name}\n")
        file.write(f"Quantity: {qty}\n")
        file.write(f"Total Value: {total_value}\n")
        file.write("----------------------\n")

    print("Data saved to portfolio.txt")
