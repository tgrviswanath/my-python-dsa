# 01 — Dynamic Programming

## What is DP?

DP solves problems by breaking them into **overlapping subproblems** and storing results to avoid recomputation.

Two conditions for DP:
1. **Optimal substructure**: optimal solution built from optimal sub-solutions
2. **Overlapping subproblems**: same subproblems solved multiple times

---

## Approaches

### Top-Down (Memoization)
```python
memo = {}
def dp(state):
    if state in memo: return memo[state]
    if base_case: return base_value
    memo[state] = combine(dp(sub1), dp(sub2))
    return memo[state]
```
- Natural recursive thinking
- Only computes needed states
- O(n) stack space

### Bottom-Up (Tabulation)
```python
dp = [0] * (n + 1)
dp[0] = base_case
for i in range(1, n + 1):
    dp[i] = combine(dp[i-1], dp[i-2], ...)
```
- No recursion overhead
- Better cache performance
- O(1) space possible with rolling array

---

## State Transition Examples

### Fibonacci
```
dp[i] = dp[i-1] + dp[i-2]
dp[0]=0, dp[1]=1
```

### Coin Change
```
dp[i] = min(dp[i - coin] + 1) for each coin ≤ i
dp[0]=0, dp[i]=∞ initially
```

### LCS
```
if s1[i] == s2[j]: dp[i][j] = dp[i-1][j-1] + 1
else:              dp[i][j] = max(dp[i-1][j], dp[i][j-1])
```

---

## DP Patterns

| Pattern | Example Problems |
|---------|-----------------|
| Linear DP | Climbing stairs, house robber, decode ways |
| Knapsack | 0/1 knapsack, partition equal subset, coin change |
| Sequence | LIS, LCS, edit distance |
| Grid DP | Unique paths, min path sum, maximal square |
| Interval DP | Burst balloons, palindrome partition, matrix chain |
| State machine | Stock buy/sell with cooldown/fee |
| Tree DP | Max path sum, house robber III |

---

## Space Optimization

Many 2D DP tables can be reduced to 1D:

```python
# 2D LCS: O(m*n) space
dp = [[0]*(n+1) for _ in range(m+1)]

# 1D optimization: O(n) space
dp = [0] * (n + 1)
for i in range(1, m+1):
    prev = 0
    for j in range(1, n+1):
        temp = dp[j]
        dp[j] = dp[j-1] + 1 if s1[i-1]==s2[j-1] else max(dp[j], dp[j-1])
        prev = temp
```

---

## Common Mistakes

- Wrong base case initialization (0 vs -∞ vs +∞)
- Off-by-one in array indexing (dp[i] represents first i elements vs index i)
- Forgetting to handle empty string/array base case
- Knapsack: iterating forward (unbounded) vs backward (0/1)
- Not recognizing that a greedy problem is actually DP

---

## Interview Q&A

**Q: How do you identify if a problem needs DP?**
A: Look for: "minimum/maximum", "number of ways", "can you achieve X", overlapping subproblems, optimal substructure. If brute force is exponential and subproblems repeat → DP.

**Q: What is the difference between 0/1 knapsack and unbounded knapsack?**
A: 0/1 knapsack: each item used at most once — iterate capacity in reverse to prevent reuse. Unbounded knapsack: items can be reused — iterate capacity forward. Coin change (unlimited coins) is unbounded; partition equal subset (each number once) is 0/1.

**Q: How do you optimize a 2D DP to 1D?**
A: When dp[i][j] only depends on dp[i-1][...] (previous row), you can use a single 1D array and update it carefully. For 0/1 knapsack, iterate the capacity dimension in reverse to avoid using the same item twice.

**Q: What is the state transition for the stock buy/sell with cooldown problem?**
A: Three states: hold (holding stock), sold (just sold, in cooldown), rest (not holding, not in cooldown). hold = max(hold, rest - price); sold = hold + price; rest = max(rest, sold). Answer = max(sold, rest).

**Q: What is interval DP and when is it used?**
A: Interval DP solves problems on subarrays/substrings by considering all intervals of increasing length. dp[i][j] = answer for the interval [i,j]. Used for: burst balloons, palindrome partitioning, matrix chain multiplication, optimal BST.
