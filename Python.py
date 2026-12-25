
print("===== STOCK TRADING CALCULATOR =====")

stock_name = input("Enter Stock Name: ")

buy_price = float(input("Enter Buy Price: ₹"))
sell_price = float(input("Enter Sell Price: ₹"))

quantity = int(input("Enter Quantity: "))

charges = float(input("Enter Total Trading Charges: ₹"))

investment = buy_price * quantity
selling_value = sell_price * quantity

gross_pnl = selling_value - investment
net_pnl = gross_pnl - charges

return_percentage = (net_pnl / investment) * 100

print("\n===== TRADING REPORT =====")
print("Stock:", stock_name)
print("Investment: ₹", round(investment, 2))
print("Selling Value: ₹", round(selling_value, 2))
print("Gross P&L: ₹", round(gross_pnl, 2))
print("Trading Charges: ₹", round(charges, 2))
print("Net P&L: ₹", round(net_pnl, 2))
print("Return:", round(return_percentage, 2), "%")

if net_pnl > 0:
    print("Result: PROFIT")
elif net_pnl < 0:
    print("Result: LOSS")
else:
    print("Result: NO PROFIT NO LOSS")
