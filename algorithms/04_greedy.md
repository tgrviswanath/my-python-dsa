# 04 — Greedy Algorithms

## What is Greedy?

A greedy algorithm makes the **locally optimal choice** at each step, hoping to find a global optimum.

**When greedy works**: the problem has the **greedy choice property** (local optimal → global optimal) and **optimal substructure**.

**Proof technique**: Exchange argument — show that swapping any non-greedy choice with the greedy choice doesn't worsen the solution.

---

## Greedy vs DP

| Aspect | Greedy | DP |
|--------|--------|----|
| Choices | One irrevocable choice per step | Considers all choices |
| Subproblems | No overlap needed | Overlapping subproblems |
| Speed | Usually O(n log n) | Usually O(n²) or more |
| Correctness | Harder to prove | Easier to verify |
| When to use | "Always pick the best available" | "Find optimal among all options" |

---

## Classic Greedy Problems

### Activity Selection / Interval Scheduling
**Strategy**: Sort by end time, always pick the activity that ends earliest.
```
Intervals: [1,4],[2,3],[3,5],[4,6]
Sort by end: [2,3],[1,4],[3,5],[4,6]
Pick [2,3] → last_end=3
Skip [1,4] (starts before 3)
Pick [3,5] → last_end=5
Pick [4,6]? No (4 < 5)
Result: 2 activities
```

### Huffman Coding
Build optimal prefix-free encoding using a min-heap. Always merge two least-frequent symbols.

### Fractional Knapsack
Sort items by value/weight ratio, take greedily. (0/1 knapsack requires DP.)

---

## Dry Run: Candy Problem

```
ratings = [1, 0, 2]
Initial:  [1, 1, 1]

Left pass (if rating[i] > rating[i-1], give one more):
  i=1: 0 < 1, no change → [1, 1, 1]
  i=2: 2 > 0, candies[2] = candies[1]+1=2 → [1, 1, 2]

Right pass (if rating[i] > rating[i+1], ensure more):
  i=1: 0 < 2, no change
  i=0: 1 > 0, candies[0] = max(1, candies[1]+1) = 2 → [2, 1, 2]

Total = 5 ✅
```

---

## Common Mistakes

- Applying greedy when DP is needed (e.g., 0/1 knapsack)
- Wrong sort order (e.g., sorting by start time instead of end time for interval scheduling)
- Not handling ties correctly
- Greedy for "count ways" problems — always use DP for counting

---

## Interview Q&A

**Q: How do you prove a greedy algorithm is correct?**
A: Use the exchange argument: assume an optimal solution differs from the greedy solution. Show that you can swap the non-greedy choice with the greedy choice without worsening the solution. Repeat until the optimal solution equals the greedy solution.

**Q: Why does sorting by end time work for interval scheduling?**
A: By choosing the activity that ends earliest, we leave the maximum remaining time for future activities. Any other choice would end later, potentially blocking more future activities. This is the exchange argument: swapping any non-earliest-ending choice with the earliest-ending one can only improve or maintain the count.

**Q: What is the difference between the greedy and DP approach to the knapsack problem?**
A: Fractional knapsack (can take fractions of items) is solved greedily by value/weight ratio. 0/1 knapsack (items are whole) requires DP because taking the highest ratio item might not be globally optimal — you might leave capacity unused that could be filled with other items.

**Q: How does the gas station problem use greedy?**
A: Key insight: if total gas >= total cost, a solution always exists. The starting station is the one after the last point where the running tank went negative. This works because if we can't complete the circuit starting from any station in [0, i], the only valid start must be after i.

**Q: When would you use a heap in a greedy algorithm?**
A: When you need to repeatedly access the current minimum or maximum (e.g., task scheduler, reorganize string, merge k sorted lists). The heap maintains the greedy choice (most/least frequent, smallest/largest) in O(log n) per operation.
