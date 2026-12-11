# TASK 2: Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 320,
    "AMZN": 140
}

total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")
print("Available Stocks:", ", ".join(stock_prices.keys()))

# Number of different stocks
n = int(input("Enter the number of stocks: "))

# Open a text file to save the result
file = open("portfolio.txt", "w")
file.write("Stock Portfolio Report\\n")
file.write("----------------------\\n")

for i in range(n):
    stock = input("\\nEnter stock name: ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock] * quantity
        total_investment += investment

        print(stock, "Investment = $", investment)
        file.write(f"{stock} - Quantity: {quantity}, Value: ${investment}\\n")
    else:
        print("Stock not available!")

print("\\nTotal Investment Value = $", total_investment)
file.write("----------------------\\n")
file.write(f"Total Investment Value = ${total_investment}")
file.close()

print("Portfolio saved successfully in 'portfolio.txt'")
