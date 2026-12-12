# Part 1
import time
 
def time_it(func, *args, repeats=5):
  """Run func(*args) several times and return the fastest time in seconds."""
  best = float("inf")
  for _ in range(repeats):
      start = time.perf_counter()
      func(*args)
      best = min(best, time.perf_counter() - start)
  return best
 
# Quick test
print(time_it(sum, list(range(1_000_000))))
 
## Time = 0.007671300000311021 / 0.007629400000041642
 
# Part 2
import random
 
def make_inputs(n, seed=42):
    random.seed(seed)
    rand = random.sample(range(n * 10), n) # n different numbers
    return {
        "random": rand,
        "sorted": sorted(rand),
        "reversed": sorted(rand, reverse=True),
    }
 
data = make_inputs(10)
for name, A in data.items():
  print(name, A)
 
# Part 3
def constant_ops(A):                # Pattern: no loop
    count = 0
    x = A[0]
    count += 1
    return count
 
def log_ops(A):                     # Pattern 4: halving loop
    count = 0
    i = len(A)
    while i > 1:
        i = i // 2
        count += 1
    return count
 
def linear_ops(A):                  # Pattern 1: single loop
    count = 0
    for x in A:
        count += 1
    return count
 
def nlogn_ops(A):                   # Loop with a doubling loop inside
    count = 0
    n = len(A)
    for i in range(n):
        j = 1
        while j < n:
            j = j * 2
            count += 1
    return count
 
def quadratic_ops(A):               # Pattern 2: nested loops (pairs)
    count = 0
    n = len(A)
    for i in range(n):
        for j in range(i + 1, n):
            count += 1
    return count
 
funcs = [constant_ops, log_ops, linear_ops, nlogn_ops, quadratic_ops]
for n in [1000, 2000, 4000, 8000]:
    A = make_inputs(n)["random"]
    print(n, [f(A) for f in funcs])
 
# Part 4
previous = None
for n in [1000, 2000, 4000, 8000]:
    A = make_inputs(n)["random"]
    times = [time_it(f, A) for f in funcs]
    if previous:
        ratios = [round(t / p, 2) for t, p in zip(times, previous)]
        print(n, ratios)
    previous = times
A_16k = make_inputs(16000)["random"]
print("n=16000 quadratic_ops time:", time_it(quadratic_ops, A_16k))

# Part 5
import matplotlib.pyplot as plt

sizes = [1000, 2000, 4000, 8000]
for f in funcs:
    counts = [f(make_inputs(n)["random"]) for n in sizes]
    plt.plot(sizes, counts, marker="o", label=f.__name__)

plt.xscale("log")
plt.yscale("log")
plt.xlabel("Input size n")
plt.ylabel("Basic operations (log scale)")
plt.title("Growth rates: lab02")
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig("growth.png", dpi=150)
plt.show()

# Part 6
def all_unique(A):                  # Version 1: nested loops
    n = len(A)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if A[i] == A[j]:
                return False
    return True

def all_unique_ai(A):               # Version 2: AI-written, hidden loop
    for i in range(len(A)):
        if A[i] in A[i+1:]:
            return False
    return True

def all_unique_set(A):              # Version 3: uses a set
    seen = set()
    for x in A:
        if x in seen:
            return False
        seen.add(x)
    return True

#Part 7
import random

def linear_search_count(A, key):
    checks = 0
    for i in range(len(A)):
        checks += 1
        if A[i] == key:
            return checks
    return checks

n = 1000
A = list(range(n))

random.seed(1)
best = linear_search_count(A, 0)     # key is first
worst = linear_search_count(A, -1)   # key is missing
trials = [linear_search_count(A, random.randrange(n)) for _ in range(1000)]
average = sum(trials) / len(trials)

print(best, worst, average)
