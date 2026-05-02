# 01 — Advanced Data Structures

## Trie (Prefix Tree)

```
Insert: "app", "apple", "application"

root
 └─ a
     └─ p
         └─ p (is_end=True: "app")
             └─ l
                 └─ e (is_end=True: "apple")
                     └─ i → c → a → t → i → o → n (is_end=True)
```

**Operations**: O(m) insert/search/prefix where m = word length.
**Space**: O(total characters) — shared prefixes save space.

**Use cases**: autocomplete, spell checker, IP routing, word games.

---

## Segment Tree

Answers range queries with point updates in O(log n).

```
Array: [1, 3, 5, 7, 9, 11]
Tree (sum):
              36
           /      \
         9          27
        / \        /  \
       4   5     16    11
      / \       /  \
     1   3     7    9
```

- Build: O(n)
- Query range [l,r]: O(log n)
- Point update: O(log n)
- Space: O(4n) array representation

**Variants**: range min/max, range sum, lazy propagation for range updates.

---

## Fenwick Tree (Binary Indexed Tree)

Simpler than segment tree for prefix sum queries.

```
Index:  1  2  3  4  5  6
BIT:   [1, 4, 5,16, 9,20]

query(4) = tree[4] + tree[0] = 16  (covers indices 1-4)
update(3, +2): update tree[3], tree[4], tree[8]...
```

**Key**: `i & (-i)` gives the lowest set bit — determines range covered.

- Build: O(n)
- Point update: O(log n)
- Prefix query: O(log n)
- Space: O(n)

---

## Bit Manipulation Tricks

| Operation | Code | Use |
|-----------|------|-----|
| Check bit i | `n & (1 << i)` | Is bit i set? |
| Set bit i | `n \| (1 << i)` | Turn on bit i |
| Clear bit i | `n & ~(1 << i)` | Turn off bit i |
| Toggle bit i | `n ^ (1 << i)` | Flip bit i |
| Remove lowest set bit | `n & (n-1)` | Count set bits |
| Get lowest set bit | `n & (-n)` | Fenwick tree |
| Check power of 2 | `n > 0 and (n & (n-1)) == 0` | |
| XOR same = 0 | `a ^ a = 0` | Find unique element |

---

## KMP String Matching

Avoids redundant comparisons using the **LPS (Longest Proper Prefix which is also Suffix)** array.

```
Pattern: "AABA"
LPS:     [0, 1, 0, 1]

LPS[i] = length of longest proper prefix of pattern[0..i]
         that is also a suffix.

"A"    → 0 (no proper prefix = suffix)
"AA"   → 1 ("A" is both prefix and suffix)
"AAB"  → 0
"AABA" → 1 ("A")
```

On mismatch at pattern[j], jump to `pattern[lps[j-1]]` instead of restarting.
O(n+m) time vs O(n×m) naive.

---

## Rabin-Karp Rolling Hash

Uses hashing to find pattern in text. O(n+m) average.

```
hash(s[i..i+m-1]) = (s[i]*p^(m-1) + s[i+1]*p^(m-2) + ... + s[i+m-1]) % MOD

Rolling: remove leftmost char, add rightmost char in O(1)
hash_new = (hash_old - s[i]*p^(m-1)) * p + s[i+m]
```

Worst case O(n×m) if many hash collisions — use double hashing to reduce.

---

## Common Mistakes

- Trie: forgetting to mark `is_end=True` on insert
- Segment tree: 0-indexed vs 1-indexed confusion
- Fenwick tree: must be 1-indexed (index 0 is unused)
- Bit manipulation: Python integers are arbitrary precision — mask with `0xFFFFFFFF` for 32-bit ops
- KMP: building LPS array incorrectly (common interview mistake)

---

## Interview Q&A

**Q: When would you use a Trie over a hash map for string storage?**
A: Trie is better for prefix-based operations (autocomplete, prefix search, longest common prefix). Hash map is O(1) for exact lookup but O(m×n) for prefix search. Trie is O(m) for both exact and prefix search.

**Q: What is the advantage of Fenwick tree over Segment tree?**
A: Fenwick tree is simpler to implement (10 lines vs 40+), uses less memory (n vs 4n), and has better cache performance. However, it only supports prefix queries and point updates. Segment tree supports arbitrary range queries and range updates (with lazy propagation).

**Q: How does KMP achieve O(n+m) time?**
A: The LPS array allows skipping redundant comparisons. When a mismatch occurs at pattern[j], instead of restarting from pattern[0], we jump to pattern[lps[j-1]] — reusing the already-matched prefix. Each character is processed at most twice total.

**Q: What is the XOR trick for finding a single unique number?**
A: XOR is commutative and associative, and `a ^ a = 0`, `a ^ 0 = a`. XORing all elements cancels out pairs, leaving only the unique element. For two unique elements: XOR all, find a differing bit, partition into two groups, XOR each group.

**Q: How does Rabin-Karp differ from KMP?**
A: Rabin-Karp uses rolling hash to compare pattern with each window in O(1) — O(n+m) average but O(n×m) worst case with collisions. KMP uses the LPS array to skip comparisons — O(n+m) guaranteed worst case. KMP is preferred when worst-case guarantee matters.
