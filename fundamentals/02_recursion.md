# 02 — Recursion & Backtracking

## What is Recursion?

A function that calls itself to solve a smaller version of the same problem.
Every recursive solution needs:
1. **Base case** — stops the recursion
2. **Recursive case** — reduces the problem toward the base case
3. **Trust** — assume the recursive call works correctly

---

## Call Stack Visualization

```
factorial(4)
  └─ 4 * factorial(3)
         └─ 3 * factorial(2)
                └─ 2 * factorial(1)
                       └─ returns 1   ← base case
                returns 2 * 1 = 2
         returns 3 * 2 = 6
  returns 4 * 6 = 24
```

Each call adds a **stack frame** — O(n) space for depth-n recursion.

---

## Recursion vs Iteration

| Aspect | Recursion | Iteration |
|--------|-----------|-----------|
| Readability | ✅ Often cleaner | ❌ Can be verbose |
| Space | ❌ O(n) call stack | ✅ O(1) |
| Stack overflow risk | ❌ Yes (deep recursion) | ✅ No |
| Tree/graph problems | ✅ Natural fit | ❌ Needs explicit stack |

---

## Backtracking Template

```python
def backtrack(state, choices):
    if is_solution(state):        # base case: record solution
        result.append(state[:])
        return
    for choice in choices:
        if is_valid(choice, state):
            make_choice(state, choice)     # explore
            backtrack(state, next_choices) # recurse
            undo_choice(state, choice)     # ← KEY: restore state
```

The **undo step** is what makes it backtracking — we restore state after exploring each branch.

---

## Dry Run: Subsets([1,2,3])

```
backtrack(start=0, current=[])
  append [] → result = [[]]
  i=0: current=[1]
    backtrack(start=1, current=[1])
      append [1]
      i=1: current=[1,2]
        backtrack(start=2, current=[1,2])
          append [1,2]
          i=2: current=[1,2,3] → append [1,2,3], pop → [1,2]
        pop → [1]
      i=2: current=[1,3] → append [1,3], pop → [1]
    pop → []
  i=1: current=[2] → ... (similar)
  i=2: current=[3] → append [3]
```

---

## Complexity Analysis

| Problem | Time | Space |
|---------|------|-------|
| Subsets | O(2ⁿ × n) | O(2ⁿ × n) |
| Permutations | O(n! × n) | O(n! × n) |
| Combinations C(n,k) | O(C(n,k) × k) | O(k) |
| N-Queens | O(n!) | O(n²) |
| Word Search | O(m×n×4^L) | O(L) |

---

## Pruning — Key Optimization

Pruning cuts branches early when they can't lead to a valid solution:

```python
# Without pruning: O(n^k)
# With pruning: much faster in practice

# Example: combinations(n, k)
# Pruning: if remaining elements < needed, stop
for i in range(start, n - (k - len(current)) + 2):
    # n - (k - len(current)) + 2 is the last valid start
```

---

## Common Mistakes

- Forgetting the **undo step** in backtracking (state leaks between branches)
- Missing or wrong **base case** (infinite recursion → stack overflow)
- Appending reference instead of copy: `result.append(current)` vs `result.append(current[:])`
- Not handling empty input
- Redundant recursive calls (fix with memoization)

---

## Interview Q&A

**Q: What is the difference between recursion and backtracking?**
A: Recursion is a general technique where a function calls itself. Backtracking is a specific recursive strategy that explores all possibilities by making a choice, recursing, then undoing the choice to try the next option. All backtracking uses recursion, but not all recursion is backtracking.

**Q: How do you avoid stack overflow in deep recursion?**
A: Options: (1) Convert to iterative with an explicit stack. (2) Use tail recursion (Python doesn't optimize this, but other languages do). (3) Increase recursion limit with `sys.setrecursionlimit()` — use carefully. (4) Use memoization to avoid redundant calls.

**Q: When should you use backtracking vs DP?**
A: Use backtracking when you need to enumerate all solutions (subsets, permutations, combinations). Use DP when you need the optimal solution and subproblems overlap. If the problem asks "find all" → backtracking. If it asks "find best/count" → consider DP.

**Q: What is the time complexity of generating all permutations?**
A: O(n! × n) — there are n! permutations and each takes O(n) to copy into the result. The recursion tree has n! leaves and n levels deep.

**Q: How do you handle duplicate elements in backtracking (e.g., subsets with duplicates)?**
A: Sort the array first, then skip duplicates at the same recursion level: `if i > start and nums[i] == nums[i-1]: continue`. This ensures each unique combination is only generated once.
