def findMaxProfitByBruteForce(prices):
    """
    Brute Force Approach:
    - For each day, assume it as a buying day
    - For each later day, assume it as a selling day
    - Calculate profit = prices[sell] - prices[buy]
    - Take the maximum profit possible

    Time Complexity: O(n^2)  -> nested loops
    Space Complexity: O(1)   -> no extra data structures
    """
    profit = 0
    for buy in range(len(prices)):
        for sell in range(buy+1,len(prices)):
            if prices[sell] < prices[buy]:
                continue
            profit = max(prices[sell]-prices[buy],profit)
    print(profit)

def findMaxProfitByOptimalWay(prices):
    """
    Optimal Approach:
    - Keep track of the lowest price seen so far (min buy value)
    - For each price, check if selling today gives a better profit
    - Update max profit accordingly

    Time Complexity: O(n)  -> single pass
    Space Complexity: O(1) -> only two variables used
    """
    profit = 0
    lowest_value = prices[0]

    for price in prices[1:]:
        if price < lowest_value:
            lowest_value = price 
        else:
            profit = max(price - lowest_value, profit)
    print(profit)

prices = [7,2,1,5,6,4,8]
findMaxProfitByBruteForce(prices)
findMaxProfitByOptimalWay(prices)


