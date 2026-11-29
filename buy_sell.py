def MaxProfit(prices):
    minPrice = min(prices)
    maxPrice = max(prices)
    maxProfit = maxPrice-minPrice
    return maxProfit

prices = [7,1,5,3,6,4,14]
max_profrit = MaxProfit(prices)
print(max_profrit)