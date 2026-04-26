"""
01_dynamic_programming.py — DP: Memoization, Tabulation, All Classic Patterns
Covers: 1D DP, 2D DP, knapsack, LIS, LCS, edit distance, coin change
"""
from typing import List
from functools import lru_cache


# ════════════════════════════════════════════════════════════
# 1D DP PROBLEMS
# ════════════════════════════════════════════════════════════

def climbing_stairs(n: int) -> int:
    """
    Ways to climb n stairs (1 or 2 steps at a time).
    dp[i] = dp[i-1] + dp[i-2]  (Fibonacci pattern)
    O(n) time, O(1) space.
    """
    if n <= 2: return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b


def house_robber(nums: List[int]) -> int:
    """
    Max money without robbing adjacent houses.
    dp[i] = max(dp[i-1], dp[i-2] + nums[i])
    O(n) time, O(1) space.
    """
    prev2 = prev1 = 0
    for num in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + num)
    return prev1


def house_robber_circular(nums: List[int]) -> int:
    """Houses in a circle: first and last are adjacent."""
    def rob_linear(arr):
        prev2 = prev1 = 0
        for num in arr:
            prev2, prev1 = prev1, max(prev1, prev2 + num)
        return prev1
    if len(nums) == 1: return nums[0]
    return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))


def coin_change(coins: List[int], amount: int) -> int:
    """
    Minimum coins to make amount.
    dp[i] = min coins to make amount i
    O(amount * coins) time, O(amount) space.
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1


def coin_change_ways(coins: List[int], amount: int) -> int:
    """Number of ways to make amount (unbounded knapsack)."""
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] += dp[i - coin]
    return dp[amount]


def word_break(s: str, word_dict: List[str]) -> bool:
    """
    Can s be segmented into words from dict?
    dp[i] = True if s[:i] can be segmented.
    O(n² * m) time where m = avg word length.
    """
    word_set = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    return dp[len(s)]


def decode_ways(s: str) -> int:
    """
    Number of ways to decode digit string (A=1..Z=26).
    O(n) time, O(1) space.
    """
    if not s or s[0] == '0': return 0
    n = len(s)
    prev2, prev1 = 1, 1
    for i in range(1, n):
        cur = 0
        if s[i] != '0':
            cur += prev1
        two_digit = int(s[i-1:i+1])
        if 10 <= two_digit <= 26:
            cur += prev2
        prev2, prev1 = prev1, cur
    return prev1


# ════════════════════════════════════════════════════════════
# SEQUENCE DP
# ════════════════════════════════════════════════════════════

def longest_increasing_subsequence(nums: List[int]) -> int:
    """
    LIS length.
    Approach 1: O(n²) DP — dp[i] = LIS ending at i
    Approach 2: O(n log n) — patience sorting with binary search
    """
    # O(n log n) approach using tails array
    import bisect
    tails = []
    for num in nums:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)


def longest_common_subsequence(text1: str, text2: str) -> int:
    """
    LCS length.
    dp[i][j] = LCS of text1[:i] and text2[:j]
    O(m*n) time, O(m*n) space.
    """
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]


def edit_distance(word1: str, word2: str) -> int:
    """
    Min operations (insert/delete/replace) to convert word1 to word2.
    dp[i][j] = edit distance between word1[:i] and word2[:j]
    O(m*n) time, O(m*n) space.
    """
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1): dp[i][0] = i
    for j in range(n + 1): dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]


# ════════════════════════════════════════════════════════════
# KNAPSACK PATTERNS
# ════════════════════════════════════════════════════════════

def knapsack_01(weights: List[int], values: List[int], capacity: int) -> int:
    """
    0/1 Knapsack: each item used at most once.
    dp[i][w] = max value using first i items with capacity w
    O(n*W) time, O(W) space (optimized).
    """
    n = len(weights)
    dp = [0] * (capacity + 1)
    for i in range(n):
        for w in range(capacity, weights[i] - 1, -1):   # reverse to avoid reuse
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    return dp[capacity]


def partition_equal_subset(nums: List[int]) -> bool:
    """
    Can array be partitioned into two equal-sum subsets?
    Reduces to: can we find subset with sum = total/2?
    O(n * sum) time.
    """
    total = sum(nums)
    if total % 2 != 0: return False
    target = total // 2
    dp = {0}
    for num in nums:
        dp = {s + num for s in dp} | dp
        if target in dp: return True
    return False


# ════════════════════════════════════════════════════════════
# 2D DP
# ════════════════════════════════════════════════════════════

def unique_paths(m: int, n: int) -> int:
    """
    Unique paths in m×n grid (only right/down moves).
    dp[i][j] = paths to reach (i,j)
    O(m*n) time, O(n) space.
    """
    dp = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j - 1]
    return dp[n - 1]


def min_path_sum(grid: List[List[int]]) -> int:
    """
    Min path sum from top-left to bottom-right.
    O(m*n) time, O(1) space (modify in place).
    """
    m, n = len(grid), len(grid[0])
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0: continue
            elif i == 0: grid[i][j] += grid[i][j-1]
            elif j == 0: grid[i][j] += grid[i-1][j]
            else: grid[i][j] += min(grid[i-1][j], grid[i][j-1])
    return grid[m-1][n-1]


def maximal_square(matrix: List[List[str]]) -> int:
    """
    Largest square of 1s.
    dp[i][j] = side length of largest square ending at (i,j)
    O(m*n) time, O(m*n) space.
    """
    if not matrix: return 0
    m, n = len(matrix), len(matrix[0])
    dp = [[0] * n for _ in range(m)]
    max_side = 0
    for i in range(m):
        for j in range(n):
            if matrix[i][j] == '1':
                if i == 0 or j == 0:
                    dp[i][j] = 1
                else:
                    dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                max_side = max(max_side, dp[i][j])
    return max_side * max_side


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_dp():
    assert climbing_stairs(5) == 8
    assert house_robber([2,7,9,3,1]) == 12
    assert house_robber_circular([2,3,2]) == 3
    assert coin_change([1,5,11], 15) == 3
    assert coin_change([2], 3) == -1
    assert coin_change_ways([1,2,5], 5) == 4
    assert word_break("leetcode", ["leet","code"]) == True
    assert word_break("catsandog", ["cats","dog","sand","and","cat"]) == False
    assert decode_ways("12") == 2
    assert decode_ways("226") == 3
    assert decode_ways("06") == 0
    assert longest_increasing_subsequence([10,9,2,5,3,7,101,18]) == 4
    assert longest_common_subsequence("abcde", "ace") == 3
    assert edit_distance("horse", "ros") == 3
    assert knapsack_01([1,3,4,5],[1,4,5,7], 7) == 9
    assert partition_equal_subset([1,5,11,5]) == True
    assert partition_equal_subset([1,2,3,5]) == False
    assert unique_paths(3, 7) == 28
    assert maximal_square([["1","0","1","0"],["1","0","1","1"],["1","1","1","1"],["1","0","0","1"]]) == 4

    print("✅ All DP tests passed!")


if __name__ == "__main__":
    test_dp()
