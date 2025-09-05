def findMaxProfit(prices):
    profit = 0
    for i in range(len(prices)-1):
        currentPrice = prices[i]
        nextPrice = prices[i+1]

        if currentPrice < nextPrice:
            profit = profit + (nextPrice - currentPrice)
            print(currentPrice,nextPrice,nextPrice-currentPrice)     
    print(profit)
prices = [7,1,5,3,6,4]
findMaxProfit(prices)
