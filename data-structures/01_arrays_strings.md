# 01 — Arrays & Strings

## Arrays in Python

Python lists are **dynamic arrays** — backed by a contiguous memory block that doubles when full.

| Operation | Time | Notes |
|-----------|------|-------|
| Access by index | O(1) | Direct memory offset |
| Append | O(1) amortized | Occasional O(n) resize |
| Insert at index | O(n) | Shifts all elements right |
| Delete at index | O(n) | Shifts all elements left |
| Search (unsorted) | O(n) | Linear scan |
| Search (sorted) | O(log n) | Binary search |

---

## Prefix Sum

Build once in O(n), answer range sum queries in O(1).

```
arr     = [1, 2, 3, 4, 5]
prefix  = [0, 1, 3, 6, 10, 15]   ← prefix[i] = sum of arr[0..i-1]

sum(l, r) = prefix[r+1] - prefix[l]
sum(1, 3) = prefix[4] - prefix[1] = 10 - 1 = 9  ✅
```

**Key insight**: `subarray_sum(i,j) = prefix[j] - prefix[i-1]`
For "subarray sum = k": `prefix[j] - prefix[i] = k` → `prefix[i] = prefix[j] - k`

---

## Sliding Window

Two types:
- **Fixed window**: size k stays constant — slide by adding right, removing left
- **Variable window**: expand right freely, shrink left when constraint violated

```
Fixed:    [1,2,3] → [2,3,4] → [3,4,5]   (k=3)
Variable: expand until invalid, shrink until valid again
```

**When to use**: contiguous subarray/substring problems with a constraint.

---

## Two Pointers

Use when array is sorted or when you need pairs/triplets.

```
lo=0, hi=n-1
while lo < hi:
    if condition: return [lo, hi]
    elif too_small: lo++
    else: hi--
```

**When to use**: sorted array, palindrome check, removing duplicates.

---

## Complexity Analysis

| Technique | Time | Space | Use Case |
|-----------|------|-------|----------|
| Prefix Sum | O(n) build, O(1) query | O(n) | Range sum queries |
| Fixed Sliding Window | O(n) | O(1) | Max/min of k-size window |
| Variable Sliding Window | O(n) | O(k) | Longest/shortest with constraint |
| Two Pointers | O(n) | O(1) | Pairs in sorted array |
| Hash Map | O(n) | O(n) | Frequency, complement lookup |

---

## Edge Cases

- Empty array/string → return 0 or ""
- Single element → often trivially true
- All same elements → duplicates handling
- Negative numbers → affects prefix sum logic
- Unicode strings → use `len()` carefully (CHAR_LENGTH vs byte length)

---

## Common Mistakes

- Off-by-one in sliding window: `right - left + 1` vs `right - left`
- Forgetting to reset window state when shrinking
- Using `LIKE '%pattern'` thinking — leading wildcard kills index (same concept: can't skip prefix)
- Modifying array while iterating
- Not handling the case where window never becomes valid

---

## Interview Q&A

**Q: What is the difference between a fixed and variable sliding window?**
A: Fixed window maintains a constant size k — you add the new right element and remove the leftmost element each step. Variable window expands the right pointer freely and shrinks the left pointer when a constraint is violated (e.g., more than k distinct characters).

**Q: How does prefix sum enable O(1) range queries?**
A: prefix[i] stores the cumulative sum from index 0 to i-1. The sum of any subarray [l,r] = prefix[r+1] - prefix[l]. Since both values are precomputed, the query is O(1). Building the prefix array is O(n) done once.

**Q: When would you use a hash map instead of two pointers?**
A: Two pointers require a sorted array and work for finding pairs. Hash maps work on unsorted arrays and are better for complement lookups (Two Sum), frequency counting, and anagram detection. Hash maps use O(n) extra space; two pointers use O(1).

**Q: What is the "subarray sum equals k" trick?**
A: Use a running prefix sum and a hash map. For each position j, we want prefix[j] - prefix[i] = k, i.e., prefix[i] = prefix[j] - k. We check how many times (prefix[j] - k) has appeared before in the hash map. This gives O(n) time vs O(n²) brute force.

**Q: How do you find the longest substring with at most k distinct characters?**
A: Variable sliding window. Expand right, add character to frequency map. When distinct count > k, shrink from left until distinct count ≤ k. Track max window size throughout. O(n) time.
