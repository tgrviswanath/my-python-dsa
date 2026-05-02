# 06 — Heaps & Priority Queues

## Heap Property

**Min-Heap**: parent ≤ children (root = minimum)
**Max-Heap**: parent ≥ children (root = maximum)

```
Min-Heap:        Max-Heap:
     1                9
    / \              / \
   3   2            7   8
  / \ / \          / \ / \
 7  4 5  6        2  4 3  1
```

Stored as array: `parent(i) = (i-1)//2`, `left(i) = 2i+1`, `right(i) = 2i+2`

---

## Python heapq (Min-Heap)

```python
import heapq
heap = []
heapq.heappush(heap, 3)    # O(log n)
heapq.heappop(heap)        # O(log n) — removes min
heapq.heapify(list)        # O(n) — build heap in-place
heapq.nlargest(k, list)    # O(n log k)
heapq.nsmallest(k, list)   # O(n log k)

# Max-heap: negate values
heapq.heappush(heap, -val)
max_val = -heapq.heappop(heap)
```

---

## Key Operations Complexity

| Operation | Time | Notes |
|-----------|------|-------|
| Push | O(log n) | Sift up |
| Pop (min/max) | O(log n) | Sift down |
| Peek | O(1) | heap[0] |
| Build heap | O(n) | heapify |
| Search | O(n) | No ordering guarantee except root |

---

## Two-Heap Pattern (Median Stream)

```
Lower half: max-heap  [1, 2, 3] → top=3
Upper half: min-heap  [4, 5, 6] → top=4

Invariant: len(lower) == len(upper) OR len(lower) == len(upper)+1
Median: lower.top() if odd, else (lower.top() + upper.top()) / 2
```

---

## Top-K Pattern

```
# K largest elements: maintain min-heap of size k
for num in nums:
    heappush(heap, num)
    if len(heap) > k:
        heappop(heap)   # removes smallest
# heap[0] = kth largest
```

---

## Common Mistakes

- Using `list.sort()` when you only need the top-k — O(n log n) vs O(n log k)
- Forgetting to negate for max-heap in Python
- Comparing tuples in heap: `(priority, item)` — if priorities equal, Python compares items (must be comparable)
- Using `heapq.heappop` on empty heap — always check `if heap:`
- Confusing `heapreplace` (pop then push, faster) vs `heappushpop` (push then pop)

---

## Interview Q&A

**Q: What is the time complexity of building a heap from an array?**
A: O(n) — not O(n log n) as you might expect. The heapify operation works bottom-up: nodes at lower levels do less work. The mathematical sum converges to O(n).

**Q: When would you use a heap over sorting?**
A: When you only need the top-k elements (O(n log k) vs O(n log n)), when elements arrive as a stream (can't sort upfront), or when you need repeated min/max extraction with interleaved insertions.

**Q: How does the two-heap approach find the median in O(log n)?**
A: Maintain a max-heap for the lower half and min-heap for the upper half. Keep them balanced (size difference ≤ 1). Each insertion is O(log n). The median is either the top of the larger heap or the average of both tops. No sorting needed.

**Q: What is the difference between heappush + heappop vs heapreplace?**
A: `heapreplace(heap, item)` pops the smallest element and pushes the new item in one operation — faster than separate push+pop because it does one sift-down instead of two operations. Use it when you want to maintain a fixed-size heap.

**Q: How do you merge k sorted arrays efficiently?**
A: Use a min-heap of size k. Initialize with the first element of each array. Repeatedly pop the minimum, add to result, and push the next element from the same array. O(n log k) time where n = total elements.
