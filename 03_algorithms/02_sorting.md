# 02 — Sorting & Searching

## Sorting Algorithm Comparison

| Algorithm | Best | Average | Worst | Space | Stable |
|-----------|------|---------|-------|-------|--------|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | ❌ |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | ✅ |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | ❌ |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | ❌ |
| Counting Sort | O(n+k) | O(n+k) | O(n+k) | O(k) | ✅ |
| Radix Sort | O(d(n+k)) | O(d(n+k)) | O(d(n+k)) | O(n+k) | ✅ |

**Python's `sorted()`**: Timsort — O(n log n) worst, O(n) best (nearly sorted), stable.

---

## Merge Sort — Divide & Conquer

```
[5,3,1,4,2]
    ↓ split
[5,3] [1,4,2]
  ↓       ↓
[5][3]  [1][4,2]
          ↓
        [4][2]
    ↓ merge
[3,5]  [1][2,4]
          ↓
       [1,2,4]
    ↓ merge
[1,2,3,4,5]
```

---

## Quick Sort — Partition

```
Pivot = last element (or random)
Lomuto partition:
  i = lo - 1
  for j in [lo, hi):
    if arr[j] <= pivot: i++, swap(arr[i], arr[j])
  swap(arr[i+1], arr[hi])
  return i+1
```

**Worst case O(n²)**: already sorted array with last-element pivot.
**Fix**: randomize pivot selection.

---

## Binary Search Variations

```python
# Standard: find exact target
lo, hi = 0, len(arr)-1
while lo <= hi:
    mid = (lo+hi)//2
    if arr[mid] == target: return mid
    elif arr[mid] < target: lo = mid+1
    else: hi = mid-1

# Find leftmost position (lower bound)
while lo < hi:
    mid = (lo+hi)//2
    if arr[mid] < target: lo = mid+1
    else: hi = mid

# Find rightmost position (upper bound)
while lo < hi:
    mid = (lo+hi+1)//2   # upper mid to avoid infinite loop
    if arr[mid] > target: hi = mid-1
    else: lo = mid
```

---

## Binary Search on Answer

When the answer space is monotonic (if X works, X+1 also works):

```python
lo, hi = min_possible, max_possible
while lo < hi:
    mid = (lo + hi) // 2
    if feasible(mid):
        hi = mid        # try smaller
    else:
        lo = mid + 1    # need larger
return lo
```

Examples: Koko eating bananas, minimum days for bouquets, capacity to ship packages.

---

## Common Mistakes

- Using `mid = (lo + hi) // 2` — safe in Python (no overflow), but use `lo + (hi-lo)//2` in Java/C++
- Infinite loop: wrong update of `lo` or `hi` — ensure loop always makes progress
- Off-by-one: `while lo <= hi` vs `while lo < hi` — depends on whether mid is a valid answer
- Quick sort worst case on sorted input — always randomize pivot
- Forgetting that merge sort needs O(n) extra space

---

## Interview Q&A

**Q: Why is merge sort preferred over quick sort for linked lists?**
A: Merge sort doesn't require random access — it splits at the middle (found via slow/fast pointers) and merges. Quick sort's partition requires random access and swapping, which is expensive for linked lists.

**Q: What makes Timsort (Python's sort) efficient in practice?**
A: Timsort detects already-sorted runs and merges them. For nearly-sorted data it's O(n). It's a hybrid of merge sort and insertion sort — uses insertion sort for small runs (< 64 elements) and merge sort for larger ones.

**Q: How do you binary search on a rotated sorted array?**
A: At each step, one half is always sorted. Check if left half is sorted (arr[lo] ≤ arr[mid]). If target is in the sorted half's range, search there; otherwise search the other half. O(log n).

**Q: What is the difference between lower_bound and upper_bound?**
A: lower_bound finds the first position where arr[i] >= target. upper_bound finds the first position where arr[i] > target. The count of target occurrences = upper_bound - lower_bound. Python's `bisect_left` = lower_bound, `bisect_right` = upper_bound.

**Q: When would you use counting sort over comparison-based sorts?**
A: When the range of values k is small relative to n. Counting sort is O(n+k) — better than O(n log n) when k = O(n). Use for: sorting ages, grades, characters in a string, small integers.
