def max_profit(prices):
    min_price = prices[0]
    max_profit = 0
    for price in prices[1:]:
        profit = price - min_price
        max_profit = max(max_profit, profit)
        min_price = min(min_price, price)
    return max_profit

prices = list(map(int, input("Enter stock prices separated by space:\n").split()))
print("Maximum Profit:", max_profit(prices))
