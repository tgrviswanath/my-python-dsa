"""
01_advanced_ds.py — Trie, Segment Tree, Fenwick Tree, Bit Manipulation
"""
from typing import List, Optional


# ════════════════════════════════════════════════════════════
# TRIE (PREFIX TREE)
# ════════════════════════════════════════════════════════════

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.count = 0   # words passing through this node

class Trie:
    """
    O(m) insert/search/startsWith where m = word length.
    Space: O(total characters across all words).
    """
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
            node.count += 1
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self._traverse(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        return self._traverse(prefix) is not None

    def _traverse(self, s: str) -> Optional[TrieNode]:
        node = self.root
        for ch in s:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def count_words_with_prefix(self, prefix: str) -> int:
        node = self._traverse(prefix)
        return node.count if node else 0


class WordDictionary:
    """Trie with wildcard '.' search."""
    def __init__(self):
        self.root = TrieNode()

    def add_word(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(node, i):
            if i == len(word): return node.is_end
            ch = word[i]
            if ch == '.':
                return any(dfs(child, i+1) for child in node.children.values())
            if ch not in node.children: return False
            return dfs(node.children[ch], i+1)
        return dfs(self.root, 0)


# ════════════════════════════════════════════════════════════
# SEGMENT TREE
# ════════════════════════════════════════════════════════════

class SegmentTree:
    """
    Range sum query + point update.
    O(n) build, O(log n) query/update, O(n) space.
    """
    def __init__(self, nums: List[int]):
        self.n = len(nums)
        self.tree = [0] * (4 * self.n)
        self._build(nums, 0, 0, self.n - 1)

    def _build(self, nums, node, start, end):
        if start == end:
            self.tree[node] = nums[start]
        else:
            mid = (start + end) // 2
            self._build(nums, 2*node+1, start, mid)
            self._build(nums, 2*node+2, mid+1, end)
            self.tree[node] = self.tree[2*node+1] + self.tree[2*node+2]

    def update(self, idx: int, val: int) -> None:
        self._update(0, 0, self.n-1, idx, val)

    def _update(self, node, start, end, idx, val):
        if start == end:
            self.tree[node] = val
        else:
            mid = (start + end) // 2
            if idx <= mid: self._update(2*node+1, start, mid, idx, val)
            else: self._update(2*node+2, mid+1, end, idx, val)
            self.tree[node] = self.tree[2*node+1] + self.tree[2*node+2]

    def query(self, l: int, r: int) -> int:
        return self._query(0, 0, self.n-1, l, r)

    def _query(self, node, start, end, l, r):
        if r < start or end < l: return 0
        if l <= start and end <= r: return self.tree[node]
        mid = (start + end) // 2
        return self._query(2*node+1, start, mid, l, r) + self._query(2*node+2, mid+1, end, l, r)


# ════════════════════════════════════════════════════════════
# FENWICK TREE (BINARY INDEXED TREE)
# ════════════════════════════════════════════════════════════

class FenwickTree:
    """
    Prefix sum with point updates.
    O(n) build, O(log n) update/query, O(n) space.
    Simpler than segment tree for prefix sums.
    """
    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (n + 1)

    def update(self, i: int, delta: int) -> None:
        """Add delta to index i (1-indexed)."""
        while i <= self.n:
            self.tree[i] += delta
            i += i & (-i)   # add lowest set bit

    def query(self, i: int) -> int:
        """Prefix sum [1..i]."""
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & (-i)   # remove lowest set bit
        return total

    def range_query(self, l: int, r: int) -> int:
        return self.query(r) - self.query(l - 1)


# ════════════════════════════════════════════════════════════
# BIT MANIPULATION
# ════════════════════════════════════════════════════════════

def count_bits(n: int) -> int:
    """Count set bits (Brian Kernighan's algorithm). O(k) where k=set bits."""
    count = 0
    while n:
        n &= n - 1   # remove lowest set bit
        count += 1
    return count

def is_power_of_two(n: int) -> bool:
    """O(1). Power of 2 has exactly one set bit."""
    return n > 0 and (n & (n - 1)) == 0

def single_number(nums: List[int]) -> int:
    """Find element appearing once (all others appear twice). XOR."""
    result = 0
    for num in nums: result ^= num
    return result

def single_number_iii(nums: List[int]) -> List[int]:
    """Two elements appear once, rest appear twice."""
    xor = 0
    for num in nums: xor ^= num
    # Find rightmost set bit (differentiates the two unique numbers)
    diff_bit = xor & (-xor)
    a = 0
    for num in nums:
        if num & diff_bit: a ^= num
    return [a, xor ^ a]

def reverse_bits(n: int) -> int:
    """Reverse 32-bit unsigned integer."""
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result

def missing_number(nums: List[int]) -> int:
    """Find missing number in [0..n]. XOR approach."""
    result = len(nums)
    for i, num in enumerate(nums):
        result ^= i ^ num
    return result

def sum_of_two_integers(a: int, b: int) -> int:
    """Add without + operator using bit manipulation."""
    mask = 0xFFFFFFFF
    while b & mask:
        carry = (a & b) << 1
        a = a ^ b
        b = carry
    return a if b == 0 else a & mask


# ════════════════════════════════════════════════════════════
# KMP STRING MATCHING
# ════════════════════════════════════════════════════════════

def kmp_search(text: str, pattern: str) -> List[int]:
    """
    Knuth-Morris-Pratt string matching.
    O(n + m) time, O(m) space.
    Returns all starting indices of pattern in text.
    """
    def build_lps(pattern):
        """Longest proper prefix which is also suffix."""
        lps = [0] * len(pattern)
        length = 0
        i = 1
        while i < len(pattern):
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            elif length:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
        return lps

    if not pattern: return []
    lps = build_lps(pattern)
    matches = []
    i = j = 0
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1; j += 1
        if j == len(pattern):
            matches.append(i - j)
            j = lps[j - 1]
        elif i < len(text) and text[i] != pattern[j]:
            if j: j = lps[j - 1]
            else: i += 1
    return matches


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_advanced():
    # Trie
    trie = Trie()
    for word in ["apple", "app", "application"]:
        trie.insert(word)
    assert trie.search("apple") == True
    assert trie.search("ap") == False
    assert trie.starts_with("app") == True
    assert trie.count_words_with_prefix("app") == 3

    # WordDictionary
    wd = WordDictionary()
    wd.add_word("bad"); wd.add_word("dad"); wd.add_word("mad")
    assert wd.search("pad") == False
    assert wd.search("bad") == True
    assert wd.search(".ad") == True
    assert wd.search("b..") == True

    # Segment Tree
    st = SegmentTree([1, 3, 5, 7, 9, 11])
    assert st.query(1, 3) == 15
    st.update(1, 10)
    assert st.query(1, 3) == 22

    # Fenwick Tree
    ft = FenwickTree(6)
    for i, v in enumerate([1,3,5,7,9,11], 1):
        ft.update(i, v)
    assert ft.range_query(2, 4) == 15
    ft.update(2, 7)   # add 7 to index 2
    assert ft.range_query(2, 4) == 22

    # Bit manipulation
    assert count_bits(11) == 3   # 1011
    assert is_power_of_two(16) == True
    assert is_power_of_two(18) == False
    assert single_number([2,2,1]) == 1
    assert sorted(single_number_iii([1,2,1,3,2,5])) == [3,5]
    assert missing_number([3,0,1]) == 2

    # KMP
    assert kmp_search("AABAACAADAABAABA", "AABA") == [0, 9, 12]
    assert kmp_search("hello", "ll") == [2]

    print("✅ All advanced DS tests passed!")


if __name__ == "__main__":
    test_advanced()
