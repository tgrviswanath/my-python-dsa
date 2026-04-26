"""
01_arrays_strings.py — Arrays & Strings: Sliding Window, Prefix Sum, Two Pointers
All approaches: Brute Force → Better → Optimal
"""
from typing import List, Optional
from collections import defaultdict


# ════════════════════════════════════════════════════════════
# PREFIX SUM
# ════════════════════════════════════════════════════════════

def build_prefix(arr: List[int]) -> List[int]:
    """
    prefix[i] = sum of arr[0..i]
    Range sum query: sum(l,r) = prefix[r] - prefix[l-1]
    O(n) build, O(1) query
    """
    prefix = [0] * (len(arr) + 1)
    for i, val in enumerate(arr):
        prefix[i + 1] = prefix[i] + val
    return prefix

def range_sum(prefix: List[int], l: int, r: int) -> int:
    """O(1) range sum using prefix array."""
    return prefix[r + 1] - prefix[l]


def subarray_sum_equals_k(nums: List[int], k: int) -> int:
    """
    Count subarrays with sum = k.
    Brute: O(n²) — check all pairs
    Optimal: O(n) — prefix sum + hash map

    Key insight: sum(i,j) = prefix[j] - prefix[i-1] = k
    → prefix[i-1] = prefix[j] - k
    """
    count = 0
    prefix = 0
    freq = defaultdict(int)
    freq[0] = 1                     # empty prefix
    for num in nums:
        prefix += num
        count += freq[prefix - k]   # how many times (prefix - k) seen
        freq[prefix] += 1
    return count


# ════════════════════════════════════════════════════════════
# SLIDING WINDOW
# ════════════════════════════════════════════════════════════

def max_sum_subarray_k(arr: List[int], k: int) -> int:
    """
    Max sum of subarray of size k.
    Brute: O(n*k) — recompute sum each window
    Optimal: O(n) — slide window, add right, remove left
    """
    if len(arr) < k:
        return -1
    window_sum = sum(arr[:k])
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]
        max_sum = max(max_sum, window_sum)
    return max_sum


def longest_substring_no_repeat(s: str) -> int:
    """
    Longest substring without repeating characters.
    O(n) time, O(min(n,alphabet)) space.
    Variable-size sliding window.
    """
    char_idx = {}
    left = max_len = 0
    for right, ch in enumerate(s):
        if ch in char_idx and char_idx[ch] >= left:
            left = char_idx[ch] + 1     # shrink window
        char_idx[ch] = right
        max_len = max(max_len, right - left + 1)
    return max_len


def min_window_substring(s: str, t: str) -> str:
    """
    Minimum window in s containing all chars of t.
    O(|s| + |t|) time, O(|t|) space.
    """
    if not t or not s:
        return ""
    need = defaultdict(int)
    for ch in t:
        need[ch] += 1
    have, required = 0, len(need)
    window = defaultdict(int)
    result = ""
    min_len = float('inf')
    left = 0

    for right, ch in enumerate(s):
        window[ch] += 1
        if ch in need and window[ch] == need[ch]:
            have += 1
        while have == required:
            if right - left + 1 < min_len:
                min_len = right - left + 1
                result = s[left:right + 1]
            window[s[left]] -= 1
            if s[left] in need and window[s[left]] < need[s[left]]:
                have -= 1
            left += 1
    return result


def longest_subarray_with_ones(nums: List[int], k: int) -> int:
    """
    Longest subarray with at most k zeros (flip k zeros to ones).
    O(n) time, O(1) space.
    """
    left = zeros = max_len = 0
    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        max_len = max(max_len, right - left + 1)
    return max_len


# ════════════════════════════════════════════════════════════
# TWO POINTERS
# ════════════════════════════════════════════════════════════

def two_sum_sorted(arr: List[int], target: int) -> List[int]:
    """
    Two sum on sorted array. O(n) time, O(1) space.
    """
    lo, hi = 0, len(arr) - 1
    while lo < hi:
        s = arr[lo] + arr[hi]
        if s == target:
            return [lo, hi]
        elif s < target:
            lo += 1
        else:
            hi -= 1
    return []


def three_sum(nums: List[int]) -> List[List[int]]:
    """
    Find all unique triplets summing to 0.
    O(n²) time, O(1) extra space.
    """
    nums.sort()
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue                        # skip duplicates
        lo, hi = i + 1, len(nums) - 1
        while lo < hi:
            s = nums[i] + nums[lo] + nums[hi]
            if s == 0:
                result.append([nums[i], nums[lo], nums[hi]])
                while lo < hi and nums[lo] == nums[lo + 1]: lo += 1
                while lo < hi and nums[hi] == nums[hi - 1]: hi -= 1
                lo += 1; hi -= 1
            elif s < 0:
                lo += 1
            else:
                hi -= 1
    return result


def container_with_most_water(height: List[int]) -> int:
    """
    Max water between two lines. O(n) time, O(1) space.
    Key insight: always move the shorter line inward.
    """
    lo, hi = 0, len(height) - 1
    max_water = 0
    while lo < hi:
        water = min(height[lo], height[hi]) * (hi - lo)
        max_water = max(max_water, water)
        if height[lo] < height[hi]:
            lo += 1
        else:
            hi -= 1
    return max_water


def trapping_rain_water(height: List[int]) -> int:
    """
    Total water trapped between bars.
    Brute: O(n²) — for each bar, find max left/right
    Better: O(n) time, O(n) space — precompute max arrays
    Optimal: O(n) time, O(1) space — two pointers

    Key insight: water at i = min(max_left, max_right) - height[i]
    """
    lo, hi = 0, len(height) - 1
    max_left = max_right = total = 0
    while lo <= hi:
        if max_left <= max_right:
            if height[lo] >= max_left:
                max_left = height[lo]
            else:
                total += max_left - height[lo]
            lo += 1
        else:
            if height[hi] >= max_right:
                max_right = height[hi]
            else:
                total += max_right - height[hi]
            hi -= 1
    return total


# ════════════════════════════════════════════════════════════
# STRING TECHNIQUES
# ════════════════════════════════════════════════════════════

def is_palindrome(s: str) -> bool:
    """O(n) time, O(1) space — two pointers."""
    s = ''.join(c.lower() for c in s if c.isalnum())
    lo, hi = 0, len(s) - 1
    while lo < hi:
        if s[lo] != s[hi]:
            return False
        lo += 1; hi -= 1
    return True


def group_anagrams(strs: List[str]) -> List[List[str]]:
    """
    Group strings that are anagrams of each other.
    O(n * k log k) time where k = max string length.
    """
    groups = defaultdict(list)
    for s in strs:
        key = tuple(sorted(s))
        groups[key].append(s)
    return list(groups.values())


def longest_palindromic_substring(s: str) -> str:
    """
    Expand around center. O(n²) time, O(1) space.
    """
    def expand(l: int, r: int) -> str:
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l + 1:r]

    result = ""
    for i in range(len(s)):
        odd = expand(i, i)
        even = expand(i, i + 1)
        result = max(result, odd, even, key=len)
    return result


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_all():
    # Prefix sum
    p = build_prefix([1, 2, 3, 4, 5])
    assert range_sum(p, 1, 3) == 9
    assert subarray_sum_equals_k([1, 1, 1], 2) == 2
    assert subarray_sum_equals_k([1, 2, 3], 3) == 2

    # Sliding window
    assert max_sum_subarray_k([2, 1, 5, 1, 3, 2], 3) == 9
    assert longest_substring_no_repeat("abcabcbb") == 3
    assert longest_substring_no_repeat("bbbbb") == 1
    assert min_window_substring("ADOBECODEBANC", "ABC") == "BANC"
    assert longest_subarray_with_ones([1,1,1,0,0,0,1,1,1,1,0], 2) == 6

    # Two pointers
    assert two_sum_sorted([2, 7, 11, 15], 9) == [0, 1]
    assert sorted([sorted(t) for t in three_sum([-1,0,1,2,-1,-4])]) == [[-1,-1,2],[-1,0,1]]
    assert container_with_most_water([1,8,6,2,5,4,8,3,7]) == 49
    assert trapping_rain_water([0,1,0,2,1,0,1,3,2,1,2,1]) == 6

    # Strings
    assert is_palindrome("A man, a plan, a canal: Panama") == True
    assert is_palindrome("race a car") == False
    assert len(group_anagrams(["eat","tea","tan","ate","nat","bat"])) == 3
    assert longest_palindromic_substring("babad") in ["bab", "aba"]

    print("✅ All array & string tests passed!")


if __name__ == "__main__":
    test_all()
