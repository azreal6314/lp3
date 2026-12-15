def fractional_knapsack(capacity, items):

    # Sort items by value/weight ratio in descending order
    items.sort(key=lambda x: x[1] / x[0], reverse=True)

    total_value = 0

    print("\nSelected Items:")

    for weight, value in items:

        if capacity == 0:
            break

        if weight <= capacity:
            # Take the complete item
            total_value += value
            capacity -= weight

            print("Weight:", weight, "Value:", value, "Taken: 100%")

        else:
            # Take fraction of the item
            fraction = capacity / weight
            total_value += value * fraction

            print("Weight:", weight, "Value:", value,
                  "Taken:", round(fraction * 100, 2), "%")

            capacity = 0

    print("\nMaximum Profit:", total_value)


# Main Program
n = int(input("Enter number of items: "))

items = []

for i in range(n):
    weight = float(input("Enter weight of item: "))
    value = float(input("Enter value of item: "))
    items.append((weight, value))

capacity = float(input("Enter knapsack capacity: "))

fractional_knapsack(capacity, items)