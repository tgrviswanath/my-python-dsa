# 01 — Big-O Notation & Complexity Analysis

## Why Complexity Analysis?

Before writing code, we need to predict how it scales with input size.
Two questions matter:
- **Time complexity**: How does runtime grow as input grows?
- **Space complexity**: How does memory usage grow?

---

## Asymptotic Notations

| Notation | Meaning | Use |
|----------|---------|-----|
| **O (Big-O)** | Upper bound (worst case) | Most common in interviews |
| **Ω (Big-Omega)** | Lower bound (best case) | Rarely used |
| **Θ (Big-Theta)** | Tight bound (average case) | Academic |

In interviews, **Big-O** is always assumed to mean worst-case.

---

## Complexity Classes (Best → Worst)

```
O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ) < O(n!)
```

| Complexity | Name | Example |
|------------|------|---------|
| O(1) | Constant | Array index access |
| O(log n) | Logarithmic | Binary search |
| O(n) | Linear | Linear scan |
| O(n log n) | Linearithmic | Merge sort |
| O(n²) | Quadratic | Bubble sort |
| O(2ⁿ) | Exponential | Fibonacci (naive) |
| O(n!) | Factorial | Permutations |

---

## Rules for Calculating Big-O

### Rule 1: Drop Constants
```python
# O(2n) → O(n)
for i in range(n):   # O(n)
    print(i)
for i in range(n):   # O(n)
    print(i)
# Total: O(2n) = O(n)
```

### Rule 2: Drop Non-Dominant Terms
```python
# O(n² + n) → O(n²)
for i in range(n):       # O(n²)
    for j in range(n):
        print(i, j)
for i in range(n):       # O(n)
    print(i)
# Total: O(n² + n) = O(n²)
```

### Rule 3: Different Inputs → Different Variables
```python
# O(a + b), NOT O(n)
for i in range(len(arr_a)):   # O(a)
    print(i)
for j in range(len(arr_b)):   # O(b)
    print(j)
```

### Rule 4: Nested Loops → Multiply
```python
# O(n * m)
for i in range(n):
    for j in range(m):
        print(i, j)
```

---

## Space Complexity

Includes: variables, data structures, call stack (recursion).

```python
def sum_list(arr):          # O(1) space — no extra storage
    total = 0
    for x in arr:
        total += x
    return total

def copy_list(arr):         # O(n) space — new list
    return [x for x in arr]

def fibonacci(n):           # O(n) space — call stack depth
    if n <= 1: return n
    return fibonacci(n-1) + fibonacci(n-2)
```

---

## Amortized Analysis

Some operations are occasionally expensive but cheap on average.

**Dynamic Array (Python list append)**:
- Most appends: O(1)
- Occasional resize: O(n)
- Amortized: O(1) per append

---

## Common Patterns & Their Complexities

| Pattern | Time | Space |
|---------|------|-------|
| Single loop | O(n) | O(1) |
| Nested loops (same array) | O(n²) | O(1) |
| Divide & conquer (halving) | O(log n) | O(log n) stack |
| Merge sort | O(n log n) | O(n) |
| Hash map lookup | O(1) avg | O(n) |
| BFS/DFS on graph | O(V+E) | O(V) |
| Binary search | O(log n) | O(1) |

---

## Interview Q&A

**Q: What is the time complexity of accessing an element in a Python dict?**
A: O(1) average case due to hashing. O(n) worst case if all keys hash to the same bucket (rare with good hash functions).

**Q: What is the space complexity of a recursive function with depth n?**
A: O(n) due to the call stack. Each recursive call adds a frame to the stack.

**Q: Why do we drop constants in Big-O?**
A: Big-O describes growth rate as n → ∞. Constants become insignificant at large scale. O(100n) and O(n) both grow linearly — the constant doesn't change the fundamental behavior.

**Q: What is the difference between O(n) and O(log n)?**
A: O(n) grows linearly — doubling input doubles time. O(log n) grows logarithmically — doubling input adds only one step. For n=1,000,000: O(n) = 1M steps, O(log n) ≈ 20 steps.

**Q: What is amortized O(1) for Python list append?**
A: Python lists double in capacity when full. Most appends are O(1). Occasional resizes are O(n) but spread across n operations, making the average O(1) per operation.
