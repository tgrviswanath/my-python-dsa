# 07 — Hashing

## How Hash Maps Work

A hash map stores key-value pairs using a **hash function** to map keys to array indices.

```
hash("apple") → 3  → store at index 3
hash("banana") → 7 → store at index 7
hash("cherry") → 3 → COLLISION with "apple"
```

**Collision resolution**:
- **Chaining**: each bucket holds a linked list of entries (Python uses this)
- **Open addressing**: probe for next empty slot

Python's `dict` uses **open addressing with pseudo-random probing**.

---

## Complexity

| Operation | Average | Worst Case | Notes |
|-----------|---------|------------|-------|
| Get | O(1) | O(n) | Worst: all keys collide |
| Set | O(1) | O(n) | |
| Delete | O(1) | O(n) | |
| Contains | O(1) | O(n) | |
| Iteration | O(n) | O(n) | |

Python dicts maintain **insertion order** (Python 3.7+).

---

## Key Patterns

### Frequency Map
```python
freq = Counter(arr)          # count occurrences
freq = defaultdict(int)      # auto-initialize to 0
```

### Complement Lookup (Two Sum)
```python
seen = {}
for i, num in enumerate(arr):
    if target - num in seen:
        return [seen[target-num], i]
    seen[num] = i
```

### Prefix Sum + Hash Map (Subarray Sum = k)
```python
prefix_freq = {0: 1}
running = 0
for num in arr:
    running += num
    count += prefix_freq.get(running - k, 0)
    prefix_freq[running] = prefix_freq.get(running, 0) + 1
```

---

## Choosing the Right Hash Key

| Problem | Key |
|---------|-----|
| Anagram grouping | `tuple(sorted(s))` or `tuple(Counter(s).items())` |
| Isomorphic strings | `tuple(s)` mapped to canonical form |
| Coordinate compression | `(x, y)` tuple |
| Interval overlap | Sort + sweep |

---

## Common Mistakes

- Using mutable objects as keys (lists, dicts) — use tuples instead
- Forgetting `defaultdict` initialization — causes KeyError
- Modifying dict while iterating — use `list(dict.items())`
- Using `dict.get(key, default)` vs `dict[key]` — the former is safer
- Hash collisions in competitive programming — use custom hash or sorted keys

---

## Interview Q&A

**Q: What is the time complexity of Python dict operations?**
A: O(1) average for get, set, delete, and contains. O(n) worst case when all keys hash to the same bucket (extremely rare with Python's hash function). Iteration is O(n).

**Q: How do you use a hash map to solve the two-sum problem in O(n)?**
A: For each element, check if its complement (target - element) exists in the hash map. If yes, return the pair. If no, add the element to the map. Single pass, O(n) time, O(n) space.

**Q: What is the "subarray sum equals k" trick?**
A: Maintain a running prefix sum and a frequency map of prefix sums seen so far. For each position, check how many times (running_sum - k) has appeared — each occurrence represents a valid subarray ending here. Initialize freq[0] = 1 for subarrays starting from index 0.

**Q: How do you handle hash collisions in a custom hash map?**
A: Two main approaches: (1) Chaining — each bucket is a linked list, O(1) average, O(n) worst. (2) Open addressing — probe for next empty slot (linear, quadratic, or double hashing), O(1) average with good load factor (< 0.7).

**Q: When would you use a hash set vs a hash map?**
A: Hash set when you only need to track existence (no associated value) — e.g., visited nodes in BFS, duplicate detection. Hash map when you need key-value association — e.g., frequency counting, memoization, index lookup.
