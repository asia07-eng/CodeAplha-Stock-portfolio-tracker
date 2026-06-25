def track_portfolio():
    # Hardcoded dictionary for stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOG": 175,
        "AMZN": 185,
        "MSFT": 420
    }

    user_portfolio = {}
    
    print("=== Stock Portfolio Tracker ===")
    print("Available stocks in market:", list(stock_prices.keys()))
    print("Type 'done' when you are finished adding stocks.\n")

    while True:
        symbol = input("Enter Stock Symbol (e.g., AAPL): ").upper().strip()
        if symbol == "DONE":
            break
            
        if symbol not in stock_prices:
            print("Stock symbol not found in market data. Please try again.")
            continue

        try:
            quantity = int(input(f"Enter quantity for {symbol}: "))
            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue
            
            # Update quantity if stock already exists in portfolio
            user_portfolio[symbol] = user_portfolio.get(symbol, 0) + quantity
        except ValueError:
            print("Invalid input. Please enter a valid number for quantity.")

    # Calculate and Display Results
    print("\n" + "="*30)
    print("      PORTFOLIO SUMMARY      ")
    print("="*30)
    
    total_value = 0
    report_lines = ["=== Stock Portfolio Report ===\n"]

    for stock, qty in user_portfolio.items():
        price = stock_prices[stock]
        stock_value = qty * price
        total_value += stock_value
        line = f"{stock}: {qty} shares @ ${price} = ${stock_value}"
        print(line)
        report_lines.append(line + "\n")

    summary_text = f"\nTotal Investment Value: ${total_value}"
    print("="*30)
    print(summary_text)
    report_lines.append(summary_text + "\n")

    # Save to file
    if user_portfolio:
        with open("portfolio_report.txt", "w") as file:
            file.writelines(report_lines)
        print("\n📄 Report successfully saved to 'portfolio_report.txt'")
    else:
        print("\nPortfolio is empty. No report saved.")

if __name__ == "__main__":
    track_portfolio()