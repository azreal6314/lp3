def knapsack(capacity, weights, values, n):

    # Create DP table
    dp = [[0 for x in range(capacity + 1)]
          for x in range(n + 1)]

    # Build DP table
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):

            if weights[i - 1] <= w:

                dp[i][w] = max(
                    values[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )

            else:
                dp[i][w] = dp[i - 1][w]

    # Display selected items
    print("\nSelected Items:")

    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            print("Item", i, "- Weight:", weights[i - 1],
                  "Value:", values[i - 1])
            w -= weights[i - 1]

    print("\nMaximum Profit:", dp[n][capacity])


# Main Program
n = int(input("Enter number of items: "))

weights = []
values = []

for i in range(n):
    weight = int(input("Enter weight of item: "))
    value = int(input("Enter value of item: "))

    weights.append(weight)
    values.append(value)

capacity = int(input("Enter knapsack capacity: "))

knapsack(capacity, weights, values, n)