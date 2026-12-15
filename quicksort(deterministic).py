import random
import time

# Deterministic Quick Sort
def deterministic_quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]  # Last element as pivot

    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]

    return (deterministic_quick_sort(left) +
            [pivot] +
            deterministic_quick_sort(right))


# Randomized Quick Sort
def randomized_quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot_index = random.randint(0, len(arr) - 1)
    pivot = arr[pivot_index]

    remaining = arr[:pivot_index] + arr[pivot_index + 1:]

    left = [x for x in remaining if x <= pivot]
    right = [x for x in remaining if x > pivot]

    return (randomized_quick_sort(left) +
            [pivot] +
            randomized_quick_sort(right))


# Main Program
n = int(input("Enter number of elements: "))

arr = []
for i in range(n):
    arr.append(int(input("Enter element: ")))

# Deterministic Quick Sort
start = time.time()
sorted1 = deterministic_quick_sort(arr.copy())
end = time.time()

print("\nDeterministic Quick Sort:")
print("Sorted Array:", sorted1)
print("Execution Time:", end - start, "seconds")

# Randomized Quick Sort
start = time.time()
sorted2 = randomized_quick_sort(arr.copy())
end = time.time()

print("\nRandomized Quick Sort:")
print("Sorted Array:", sorted2)
print("Execution Time:", end - start, "seconds")