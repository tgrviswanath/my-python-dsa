"""
problems/strings/top_problems.py
Difficulty-labeled string interview problems
"""
from typing import List
from collections import defaultdict, Counter


# ── EASY ──────────────────────────────────────────────────────

# E1: Valid Palindrome
def is_palindrome(s: str) -> bool:
    """O(n) time, O(1) space."""
    s = ''.join(c.lower() for c in s if c.isalnum())
    return s == s[::-1]

# E2: Reverse String
def reverse_string(s: List[str]) -> None:
    """O(n) time, O(1) space. In-place two pointers."""
    lo, hi = 0, len(s)-1
    while lo < hi: s[lo], s[hi] = s[hi], s[lo]; lo += 1; hi -= 1

# E3: Valid Anagram
def is_anagram(s: str, t: str) -> bool:
    """O(n) time, O(1) space (26 chars)."""
    return Counter(s) == Counter(t)

# E4: First Unique Character
def first_uniq_char(s: str) -> int:
    """O(n) time."""
    freq = Counter(s)
    for i, c in enumerate(s):
        if freq[c] == 1: return i
    return -1

# E5: Roman to Integer
def roman_to_int(s: str) -> int:
    """O(n) time."""
    vals = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    result = 0
    for i in range(len(s)):
        if i+1 < len(s) and vals[s[i]] < vals[s[i+1]]:
            result -= vals[s[i]]
        else:
            result += vals[s[i]]
    return result


# ── MEDIUM ────────────────────────────────────────────────────

# M1: Longest Substring Without Repeating Characters
def length_of_longest_substring(s: str) -> int:
    """O(n) time. Sliding window."""
    char_idx = {}; left = max_len = 0
    for right, ch in enumerate(s):
        if ch in char_idx and char_idx[ch] >= left:
            left = char_idx[ch]+1
        char_idx[ch] = right
        max_len = max(max_len, right-left+1)
    return max_len

# M2: Group Anagrams
def group_anagrams(strs: List[str]) -> List[List[str]]:
    """O(n*k log k) time."""
    groups = defaultdict(list)
    for s in strs: groups[tuple(sorted(s))].append(s)
    return list(groups.values())

# M3: Longest Palindromic Substring
def longest_palindrome(s: str) -> str:
    """O(n²) time. Expand around center."""
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]: l -= 1; r += 1
        return s[l+1:r]
    result = ""
    for i in range(len(s)):
        result = max(result, expand(i,i), expand(i,i+1), key=len)
    return result

# M4: String to Integer (atoi)
def my_atoi(s: str) -> int:
    """O(n) time. Handle whitespace, sign, overflow."""
    s = s.lstrip()
    if not s: return 0
    sign = -1 if s[0] == '-' else 1
    s = s[1:] if s[0] in '+-' else s
    result = 0
    for c in s:
        if not c.isdigit(): break
        result = result*10 + int(c)
    result *= sign
    INT_MIN, INT_MAX = -(1<<31), (1<<31)-1
    return max(INT_MIN, min(INT_MAX, result))

# M5: Count and Say
def count_and_say(n: int) -> str:
    """O(2^n) time."""
    result = "1"
    for _ in range(n-1):
        new = ""
        i = 0
        while i < len(result):
            count = 1
            while i+count < len(result) and result[i+count] == result[i]: count += 1
            new += str(count) + result[i]; i += count
        result = new
    return result

# M6: Decode String
def decode_string(s: str) -> str:
    """O(n) time. Stack-based."""
    stack = []; cur_str = ""; cur_num = 0
    for c in s:
        if c.isdigit():
            cur_num = cur_num*10 + int(c)
        elif c == '[':
            stack.append((cur_str, cur_num)); cur_str = ""; cur_num = 0
        elif c == ']':
            prev_str, num = stack.pop(); cur_str = prev_str + num*cur_str
        else:
            cur_str += c
    return cur_str

# M7: Minimum Window Substring
def min_window(s: str, t: str) -> str:
    """O(|s|+|t|) time."""
    if not t or not s: return ""
    need = Counter(t); have = 0; required = len(need)
    window = defaultdict(int); result = ""; min_len = float('inf'); left = 0
    for right, ch in enumerate(s):
        window[ch] += 1
        if ch in need and window[ch] == need[ch]: have += 1
        while have == required:
            if right-left+1 < min_len:
                min_len = right-left+1; result = s[left:right+1]
            window[s[left]] -= 1
            if s[left] in need and window[s[left]] < need[s[left]]: have -= 1
            left += 1
    return result


# ── HARD ──────────────────────────────────────────────────────

# H1: Regular Expression Matching
def is_match(s: str, p: str) -> bool:
    """O(m*n) time DP."""
    m, n = len(s), len(p)
    dp = [[False]*(n+1) for _ in range(m+1)]
    dp[0][0] = True
    for j in range(2, n+1):
        if p[j-1] == '*': dp[0][j] = dp[0][j-2]
    for i in range(1, m+1):
        for j in range(1, n+1):
            if p[j-1] == '*':
                dp[i][j] = dp[i][j-2]
                if p[j-2] in {'.', s[i-1]}: dp[i][j] = dp[i][j] or dp[i-1][j]
            elif p[j-1] in {'.', s[i-1]}:
                dp[i][j] = dp[i-1][j-1]
    return dp[m][n]

# H2: Palindrome Partitioning
def partition(s: str) -> List[List[str]]:
    """O(n * 2^n) time. Backtracking."""
    result = []
    def is_pal(sub): return sub == sub[::-1]
    def backtrack(start, path):
        if start == len(s): result.append(path[:]); return
        for end in range(start+1, len(s)+1):
            if is_pal(s[start:end]):
                path.append(s[start:end]); backtrack(end, path); path.pop()
    backtrack(0, [])
    return result

# H3: Shortest Palindrome (KMP-based)
def shortest_palindrome(s: str) -> str:
    """O(n) time. Find longest palindromic prefix using KMP."""
    rev = s[::-1]
    combined = s + '#' + rev
    lps = [0] * len(combined)
    for i in range(1, len(combined)):
        j = lps[i-1]
        while j > 0 and combined[i] != combined[j]: j = lps[j-1]
        if combined[i] == combined[j]: j += 1
        lps[i] = j
    return rev[:len(s)-lps[-1]] + s


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_string_problems():
    assert is_palindrome("A man, a plan, a canal: Panama") == True
    assert is_anagram("anagram", "nagaram") == True
    assert first_uniq_char("leetcode") == 0
    assert roman_to_int("MCMXCIV") == 1994
    assert length_of_longest_substring("abcabcbb") == 3
    assert len(group_anagrams(["eat","tea","tan","ate","nat","bat"])) == 3
    assert longest_palindrome("babad") in ["bab","aba"]
    assert my_atoi("   -42") == -42
    assert my_atoi("4193 with words") == 4193
    assert decode_string("3[a]2[bc]") == "aaabcbc"
    assert decode_string("3[a2[c]]") == "accaccacc"
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert is_match("aa", "a*") == True
    assert is_match("ab", ".*") == True
    assert shortest_palindrome("aacecaaa") == "aaacecaa"

    print("✅ All string problem tests passed!")


if __name__ == "__main__":
    test_string_problems()
