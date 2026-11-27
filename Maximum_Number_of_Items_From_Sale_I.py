from collections import defaultdict


def maximumSaleItems(items, budget):
    # Number of available items
    n = len(items)

    # bonus[i] stores how many other items have a factor
    # that divides items[i][0]
    bonus = defaultdict(int)

    for i in range(n):
        for j in range(n):
            if i != j and items[j][0] % items[i][0] == 0:
                bonus[i] += 1

    # dp[i][j] stores the maximum number of sale items
    # using items up to index i with budget j
    dp = [[0] * (budget + 1) for _ in range(n)]

    # Initialize the first item for every budget
    # where at least one unit can be purchased
    for j in range(items[0][1], budget + 1):
        dp[0][j] = j // items[0][1] + bonus[0]

    # Process the remaining items
    for i in range(1, n):
        factor, price = items[i]

        for j in range(budget + 1):
            # Option 1: skip the current item
            dp[i][j] = dp[i - 1][j]

            # Cannot buy the current item if its price exceeds the budget
            if price > j:
                continue

            # Option 2: buy the current item once after previous items
            # Option 3: buy another unit of the current item
            dp[i][j] = max(
                dp[i][j],
                dp[i - 1][j - price] + bonus[i] + 1,
                dp[i][j - price] + 1
            )

    # Maximum sale items achievable with the full budget
    return dp[-1][-1]


# Input inside the code
items = [[2, 3], [3, 4], [4, 5]]
budget = 10

print(maximumSaleItems(items, budget))