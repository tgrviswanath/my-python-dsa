"""
07_hashing.py — Hash Maps, Hash Sets, Collision Handling
Covers: frequency maps, two-sum variants, anagrams, custom hash
"""
from typing import List, Optional
from collections import defaultdict, Counter


# ════════════════════════════════════════════════════════════
# HASH MAP FUNDAMENTALS
# ════════════════════════════════════════════════════════════
# Python dict: O(1) avg get/set/delete, O(n) worst (rare)
# Python set:  O(1) avg add/remove/contains
# Collision resolution: Python uses open addressing

def two_sum(nums: List[int], target: int) -> List[int]:
    """O(n) time, O(n) space. Classic hash map complement lookup."""
    seen = {}
    for i, num in enumerate(nums):
        if target - num in seen:
            return [seen[target - num], i]
        seen[num] = i
    return []


def contains_duplicate(nums: List[int]) -> bool:
    """O(n) time, O(n) space."""
    return len(nums) != len(set(nums))


def is_anagram(s: str, t: str) -> bool:
    """O(n) time, O(1) space (26 letters max)."""
    if len(s) != len(t): return False
    return Counter(s) == Counter(t)


def word_frequency(words: List[str]) -> dict:
    """Count word frequencies. O(n) time."""
    freq = defaultdict(int)
    for word in words:
        freq[word] += 1
    return dict(freq)


# ════════════════════════════════════════════════════════════
# FREQUENCY MAP PATTERNS
# ════════════════════════════════════════════════════════════

def first_unique_char(s: str) -> int:
    """First non-repeating character index. O(n) time."""
    freq = Counter(s)
    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i
    return -1


def intersection_of_arrays(nums1: List[int], nums2: List[int]) -> List[int]:
    """O(n+m) time. Elements appearing in both arrays."""
    return list(set(nums1) & set(nums2))


def majority_element(nums: List[int]) -> int:
    """
    Element appearing > n/2 times.
    Boyer-Moore Voting: O(n) time, O(1) space.
    """
    candidate, count = None, 0
    for num in nums:
        if count == 0:
            candidate = num
        count += (1 if num == candidate else -1)
    return candidate


def subarray_sum_equals_k(nums: List[int], k: int) -> int:
    """
    Count subarrays with sum = k. O(n) time, O(n) space.
    prefix[j] - prefix[i] = k → prefix[i] = prefix[j] - k
    """
    count = 0
    prefix = 0
    freq = defaultdict(int)
    freq[0] = 1
    for num in nums:
        prefix += num
        count += freq[prefix - k]
        freq[prefix] += 1
    return count


def longest_consecutive_sequence(nums: List[int]) -> int:
    """O(n) time. Only start counting from sequence beginning."""
    num_set = set(nums)
    max_len = 0
    for num in num_set:
        if num - 1 not in num_set:
            length = 1
            while num + length in num_set:
                length += 1
            max_len = max(max_len, length)
    return max_len


# ════════════════════════════════════════════════════════════
# ADVANCED HASHING PATTERNS
# ════════════════════════════════════════════════════════════

def four_sum_count(nums1: List[int], nums2: List[int],
                   nums3: List[int], nums4: List[int]) -> int:
    """
    Count tuples (i,j,k,l) where nums1[i]+nums2[j]+nums3[k]+nums4[l]=0.
    O(n²) time, O(n²) space. Split into two pairs.
    """
    pair_sums = defaultdict(int)
    for a in nums1:
        for b in nums2:
            pair_sums[a + b] += 1
    count = 0
    for c in nums3:
        for d in nums4:
            count += pair_sums[-(c + d)]
    return count


def group_anagrams(strs: List[str]) -> List[List[str]]:
    """O(n * k log k) time. Group by sorted character key."""
    groups = defaultdict(list)
    for s in strs:
        groups[tuple(sorted(s))].append(s)
    return list(groups.values())


def top_k_frequent_words(words: List[str], k: int) -> List[str]:
    """
    O(n log k) time. Sort by frequency desc, then alphabetically asc.
    """
    freq = Counter(words)
    return sorted(freq.keys(), key=lambda w: (-freq[w], w))[:k]


def isomorphic_strings(s: str, t: str) -> bool:
    """
    O(n) time. Each char in s maps to exactly one char in t and vice versa.
    """
    s_to_t, t_to_s = {}, {}
    for cs, ct in zip(s, t):
        if s_to_t.get(cs, ct) != ct or t_to_s.get(ct, cs) != cs:
            return False
        s_to_t[cs] = ct
        t_to_s[ct] = cs
    return True


def word_pattern(pattern: str, s: str) -> bool:
    """O(n) time. Pattern bijection with words."""
    words = s.split()
    if len(pattern) != len(words): return False
    p_to_w, w_to_p = {}, {}
    for p, w in zip(pattern, words):
        if p_to_w.get(p, w) != w or w_to_p.get(w, p) != p:
            return False
        p_to_w[p] = w
        w_to_p[w] = p
    return True


def random_pick_with_blacklist(n: int, blacklist: List[int]):
    """
    O(b) setup, O(1) pick. Map blacklisted indices in [0, n-b) to safe ones.
    """
    import random
    b = len(blacklist)
    size = n - b
    black_set = set(blacklist)
    remap = {}
    j = size
    for bl in blacklist:
        if bl < size:
            while j in black_set:
                j += 1
            remap[bl] = j
            j += 1

    def pick():
        r = random.randrange(size)
        return remap.get(r, r)

    return pick


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_hashing():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert contains_duplicate([1, 2, 3, 1]) == True
    assert contains_duplicate([1, 2, 3, 4]) == False
    assert is_anagram("anagram", "nagaram") == True
    assert is_anagram("rat", "car") == False
    assert first_unique_char("leetcode") == 0
    assert first_unique_char("aabb") == -1
    assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2
    assert subarray_sum_equals_k([1, 1, 1], 2) == 2
    assert longest_consecutive_sequence([100, 4, 200, 1, 3, 2]) == 4
    assert four_sum_count([1,2],[-2,-1],[-1,2],[0,2]) == 2
    assert len(group_anagrams(["eat","tea","tan","ate","nat","bat"])) == 3
    assert top_k_frequent_words(["i","love","leetcode","i","love","coding"], 2) == ["i","love"]
    assert isomorphic_strings("egg", "add") == True
    assert isomorphic_strings("foo", "bar") == False
    assert word_pattern("abba", "dog cat cat dog") == True
    assert word_pattern("abba", "dog cat cat fish") == False

    print("✅ All hashing tests passed!")


if __name__ == "__main__":
    test_hashing()
