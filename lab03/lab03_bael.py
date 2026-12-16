#Part 1
def factorial(n):
    if n == 0:                 # base case
        return 1
    return n * factorial(n - 1) # recursive case

def sum_list(A, n):
    if n == 0:                 # base case
        return 0
    return A[n - 1] + sum_list(A, n - 1)

print(factorial(5))            # should print 120
print(sum_list([3, 1, 4, 1, 5], 5)) # should print 14

import sys
print(sys.getrecursionlimit())
factorial(5000)

#Part 2
calls = 0

def factorial_count(n):
    global calls
    calls += 1
    if n == 0:
        return 1
    return n * factorial_count(n - 1)

for n in [10, 100, 500] :
    calls = 0                  # reset before each run
    factorial_count(n)
    print(n, calls)

#Part 3
def bin_search(A, key, low, high, counter):
    counter[0] += 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if A[mid] == key:
        return mid
    elif key < A[mid]:
        return bin_search(A, key, low, mid - 1, counter)
    else:
        return bin_search(A, key, mid + 1, high, counter)

for n in [16, 1024, 1_048_576]:
    A = list(range(n))
    counter = [0]
    bin_search(A, n, 0, n - 1, counter)    # key = n is not in the list
    print(n, counter[0])

#Part 4
def top_heavy(n, work):        # T(n) = T(n/2) + n
    if n <= 1:
        return
    for _ in range(n):
        work[0] += 1
    top_heavy(n // 2, work)

def balanced(n, work):         # T(n) = 2T(n/2) + n
    if n <= 1:
        return
    for _ in range(n):
        work[0] += 1
    balanced(n // 2, work)
    balanced(n // 2, work)

def bottom_heavy(n, work):     # T(n) = 4T(n/2) + n
    if n <= 1:
        return
    for _ in range(n):
        work[0] += 1
    for _ in range(4):
        bottom_heavy(n // 2, work)

for n in [256, 512, 1024, 2048]: 
    row = []
    for f in [top_heavy, balanced, bottom_heavy]:
        work = [0]
        f(n, work)
        row.append(work[0])
    print(n, row)

#Part 5
def fib(n, counter):
    counter[0] += 1
    if n <= 1:
        return n
    return fib(n - 1, counter) + fib(n - 2, counter)

def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

for n in [10, 20 , 25, 30]:
    counter = [0]
    value = fib(n, counter)
    print(n, value, fib_loop(n), counter[0])

#Part 6
def power_brute(a, n, m, counter):
    result = 1
    for _ in range(n):
        result = (result * a) % m
        counter[0] += 1
    return result

def power_fast(a, n, m, counter):
    if n == 0:
        return 1
    half = power_fast(a, n // 2, m, counter)
    result = (half * half) % m
    counter[0] += 1
    if n % 2 == 1:
        result = (result * a) % m
        counter[0] += 1
    return result

M = 1_000_000_007
for n in [10, 100, 1000, 1_000_000]:
    c1, c2 = [0], [0]
    r1 = power_brute(3, n, M, c1)
    r2 = power_fast(3, n, M, c2)
    print(n, r1 == r2, c1[0], c2[0])

#Part 7
#Original
def total(A):
    if not A:
        return 0
    return A[0] + total(A[1:])

print(total([3, 1, 4]))          # 8
print(total(list(range(2000))))  # what happens?

#Fixed
def total_rec(A, i=0):
    if i == len(A):
        return 0
    return A[i] + total_rec(A, i + 1)

def total_loop(A):
    result = 0
    for x in A:
        result += x
    return result

# Tests
print(total_rec([3, 1, 4]))               # 8
print(total_loop([3, 1, 4]))              # 8
print(total_loop(list(range(2000))))      # 1999000

