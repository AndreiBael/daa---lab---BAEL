import time

## PART 1
def find_largest(numbers):
    if not numbers:
        return None
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest

print("--- Part 1 ---")
print("Largest in [10, 40, 25, 8]:", find_largest([10, 40, 25, 8]))
print("Largest in []:", find_largest([]))


## PART 4
def find_max_v1(A):
    max_val = 0
    for x in A:
        if x > max_val:
            max_val = x
    return max_val

def find_max(A):
    if len(A) == 0:
        raise ValueError("find_max() needs at least one item")
    max_val = A[0]
    for i in range(1, len(A)):
        if A[i] > max_val:
            max_val = A[i]
    return max_val

print("\n--- Part 4 ---")
# 4.1 Testing find_max_v1
print("v1 Normal [4, 9, 2, 7]:", find_max_v1([4, 9, 2, 7]))
print("v1 Negatives [-5, -2, -9]:", find_max_v1([-5, -2, -9]))
print("v1 One item [5]:", find_max_v1([5]))
print("v1 All the same [3, 3, 3]:", find_max_v1([3, 3, 3]))
print("v1 Sorted backwards [4, 3, 2, 1]:", find_max_v1([4, 3, 2, 1]))
print("v1 Empty list []:", find_max_v1([]))

# 4.4 Retesting fixed find_max with asserts
assert find_max([4, 9, 2, 7]) == 9
assert find_max([-5, -2, -9]) == -2
assert find_max([5]) == 5
assert find_max([3, 3, 3]) == 3
assert find_max([4, 3, 2, 1]) == 4
print("All find_max assert tests passed!")

# Testing empty list ValueError safely so the rest of the file still runs
try:
    find_max([])
except ValueError as e:
    print("Empty list raised expected error:", e)


## PART 5
def linear_search(A, key):
    checks = 0
    for i in range(len(A)):
        checks += 1
        if A[i] == key:
            return i, checks
    return -1, checks

def binary_search(A, key):
    low, high = 0, len(A) - 1
    checks = 0
    while low <= high:
        mid = (low + high) // 2
        checks += 1
        if A[mid] == key:
            return mid, checks
        elif key < A[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1, checks

print("\n--- Part 5.2: Search Comparisons ---")
A_test = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print("Search 23:", linear_search(A_test, 23), binary_search(A_test, 23))
print("Search 2:", linear_search(A_test, 2), binary_search(A_test, 2))
print("Search 91:", linear_search(A_test, 91), binary_search(A_test, 91))
print("Search 40:", linear_search(A_test, 40), binary_search(A_test, 40))

print("\n--- Part 5.3: Worst-Case Check Counts ---")
for n in [10, 100, 1_000, 10_000, 100_000, 1_000_000]:
    A = list(range(n))
    _, lin = linear_search(A, n)
    _, bin_ = binary_search(A, n)
    print(f"n={n}: linear={lin}, binary={bin_}")


## PART 6
print("\n--- Part 6: Execution Timing ---")
n = 1_000_000
A = list(range(n))

start = time.perf_counter()
linear_search(A, n)
linear_time = time.perf_counter() - start

start = time.perf_counter()
binary_search(A, n)
binary_time = time.perf_counter() - start

print(f"Linear: {linear_time:.6f} s")
print(f"Binary: {binary_time:.6f} s")
print(f"Binary search was about {linear_time / binary_time:,.0f} times faster")

