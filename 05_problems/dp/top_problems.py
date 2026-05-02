"""
dp/top_problems.py — Top DP Interview Problems
Includes: interval DP, string DP, grid DP, state machine DP
"""
from typing import List
from functools import lru_cache


# ── P1: Longest Palindromic Subsequence ──────────────────────
def longest_palindromic_subsequence(s: str) -> int:
    """
    O(n²) time, O(n²) space.
    dp[i][j] = LPS of s[i..j]
    If s[i]==s[j]: dp[i][j] = dp[i+1][j-1] + 2
    Else: dp[i][j] = max(dp[i+1][j], dp[i][j-1])
    """
    n = len(s)
    dp = [[0]*n for _ in range(n)]
    for i in range(n): dp[i][i] = 1
    for length in range(2, n+1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                dp[i][j] = (dp[i+1][j-1] if length > 2 else 0) + 2
            else:
                dp[i][j] = max(dp[i+1][j], dp[i][j-1])
    return dp[0][n-1]


# ── P2: Palindrome Partitioning II ───────────────────────────
def min_palindrome_cuts(s: str) -> int:
    """
    Min cuts to partition s into palindromes.
    O(n²) time, O(n²) space.
    """
    n = len(s)
    is_pal = [[False]*n for _ in range(n)]
    for i in range(n): is_pal[i][i] = True
    for length in range(2, n+1):
        for i in range(n-length+1):
            j = i+length-1
            if s[i] == s[j]:
                is_pal[i][j] = (length == 2) or is_pal[i+1][j-1]

    dp = list(range(n))   # dp[i] = min cuts for s[:i+1]
    for i in range(1, n):
        if is_pal[0][i]:
            dp[i] = 0
            continue
        for j in range(1, i+1):
            if is_pal[j][i]:
                dp[i] = min(dp[i], dp[j-1] + 1)
    return dp[n-1]


# ── P3: Burst Balloons ───────────────────────────────────────
def max_coins_burst_balloons(nums: List[int]) -> int:
    """
    O(n³) time, O(n²) space. Interval DP.
    Key insight: think of last balloon to burst in range [i,j].
    dp[i][j] = max coins from bursting all balloons in (i,j) exclusive.
    """
    nums = [1] + nums + [1]
    n = len(nums)
    dp = [[0]*n for _ in range(n)]
    for length in range(2, n):
        for left in range(n-length):
            right = left + length
            for k in range(left+1, right):
                dp[left][right] = max(
                    dp[left][right],
                    nums[left]*nums[k]*nums[right] + dp[left][k] + dp[k][right]
                )
    return dp[0][n-1]


# ── P4: Regular Expression Matching ──────────────────────────
def is_match_regex(s: str, p: str) -> bool:
    """
    O(m*n) time, O(m*n) space.
    dp[i][j] = s[:i] matches p[:j]
    """
    m, n = len(s), len(p)
    dp = [[False]*(n+1) for _ in range(m+1)]
    dp[0][0] = True
    for j in range(2, n+1):
        if p[j-1] == '*': dp[0][j] = dp[0][j-2]
    for i in range(1, m+1):
        for j in range(1, n+1):
            if p[j-1] == '*':
                dp[i][j] = dp[i][j-2]   # zero occurrences
                if p[j-2] == '.' or p[j-2] == s[i-1]:
                    dp[i][j] = dp[i][j] or dp[i-1][j]
            elif p[j-1] == '.' or p[j-1] == s[i-1]:
                dp[i][j] = dp[i-1][j-1]
    return dp[m][n]


# ── P5: Wildcard Matching ────────────────────────────────────
def is_match_wildcard(s: str, p: str) -> bool:
    """
    O(m*n) time. '*' matches any sequence (including empty).
    """
    m, n = len(s), len(p)
    dp = [[False]*(n+1) for _ in range(m+1)]
    dp[0][0] = True
    for j in range(1, n+1):
        if p[j-1] == '*': dp[0][j] = dp[0][j-1]
    for i in range(1, m+1):
        for j in range(1, n+1):
            if p[j-1] == '*':
                dp[i][j] = dp[i-1][j] or dp[i][j-1]
            elif p[j-1] == '?' or p[j-1] == s[i-1]:
                dp[i][j] = dp[i-1][j-1]
    return dp[m][n]


# ── P6: Distinct Subsequences ────────────────────────────────
def num_distinct_subsequences(s: str, t: str) -> int:
    """
    Count distinct subsequences of s equal to t.
    O(m*n) time. dp[i][j] = ways to form t[:j] from s[:i].
    """
    m, n = len(s), len(t)
    dp = [[0]*(n+1) for _ in range(m+1)]
    for i in range(m+1): dp[i][0] = 1
    for i in range(1, m+1):
        for j in range(1, n+1):
            dp[i][j] = dp[i-1][j]
            if s[i-1] == t[j-1]:
                dp[i][j] += dp[i-1][j-1]
    return dp[m][n]


# ── P7: Interleaving String ──────────────────────────────────
def is_interleave(s1: str, s2: str, s3: str) -> bool:
    """
    Check if s3 is formed by interleaving s1 and s2.
    O(m*n) time. dp[i][j] = s3[:i+j] formed from s1[:i] and s2[:j].
    """
    m, n = len(s1), len(s2)
    if m + n != len(s3): return False
    dp = [[False]*(n+1) for _ in range(m+1)]
    dp[0][0] = True
    for i in range(1, m+1): dp[i][0] = dp[i-1][0] and s1[i-1] == s3[i-1]
    for j in range(1, n+1): dp[0][j] = dp[0][j-1] and s2[j-1] == s3[j-1]
    for i in range(1, m+1):
        for j in range(1, n+1):
            dp[i][j] = (dp[i-1][j] and s1[i-1] == s3[i+j-1]) or \
                       (dp[i][j-1] and s2[j-1] == s3[i+j-1])
    return dp[m][n]


# ── P8: Best Time to Buy Stock III (at most 2 transactions) ──
def max_profit_two_transactions(prices: List[int]) -> int:
    """
    O(n) time, O(1) space. State machine DP.
    States: buy1, sell1, buy2, sell2
    """
    buy1 = buy2 = float('-inf')
    sell1 = sell2 = 0
    for price in prices:
        buy1 = max(buy1, -price)
        sell1 = max(sell1, buy1 + price)
        buy2 = max(buy2, sell1 - price)
        sell2 = max(sell2, buy2 + price)
    return sell2


# ── P9: Minimum Cost to Cut a Stick ──────────────────────────
def min_cost_cut_stick(n: int, cuts: List[int]) -> int:
    """
    O(m³) time where m = len(cuts). Interval DP.
    Cost of cut = length of current stick segment.
    """
    cuts = sorted([0] + cuts + [n])
    m = len(cuts)
    dp = [[0]*m for _ in range(m)]
    for length in range(2, m):
        for i in range(m - length):
            j = i + length
            dp[i][j] = float('inf')
            for k in range(i+1, j):
                dp[i][j] = min(dp[i][j], cuts[j]-cuts[i] + dp[i][k] + dp[k][j])
    return dp[0][m-1]


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_dp_problems():
    assert longest_palindromic_subsequence("bbbab") == 4
    assert min_palindrome_cuts("aab") == 1
    assert max_coins_burst_balloons([3,1,5,8]) == 167
    assert is_match_regex("aa", "a*") == True
    assert is_match_regex("ab", ".*") == True
    assert is_match_wildcard("adceb", "*a*b") == True
    assert num_distinct_subsequences("rabbbit", "rabbit") == 3
    assert is_interleave("aabcc", "dbbca", "aadbbcbcac") == True
    assert max_profit_two_transactions([3,3,5,0,0,3,1,4]) == 6
    assert min_cost_cut_stick(7, [1,3,4,5]) == 16

    print("✅ All DP problem tests passed!")


if __name__ == "__main__":
    test_dp_problems()
