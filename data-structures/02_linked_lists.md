# 02 — Linked Lists

## Structure

```
Singly:   [1] → [2] → [3] → None
Doubly:   None ← [1] ↔ [2] ↔ [3] → None
Circular: [1] → [2] → [3] → [1] (cycle)
```

Each node stores: `val` + `next` (+ `prev` for doubly).

---

## Operations Complexity

| Operation | Singly LL | Array |
|-----------|-----------|-------|
| Access by index | O(n) | O(1) |
| Insert at head | O(1) | O(n) |
| Insert at tail | O(n) / O(1) with tail ptr | O(1) amortized |
| Insert at middle | O(n) find + O(1) insert | O(n) shift |
| Delete head | O(1) | O(n) |
| Search | O(n) | O(n) |

---

## Dummy Node Pattern

Always use a dummy head to simplify edge cases (empty list, single node):

```python
dummy = ListNode(0)
dummy.next = head
cur = dummy
# ... manipulate ...
return dummy.next   # new head
```

---

## Two Pointer Techniques

### Find Middle (Fast & Slow)
```
slow moves 1 step, fast moves 2 steps
When fast reaches end, slow is at middle

[1→2→3→4→5]
 s f
   s   f
     s       f(None)
slow=3 ← middle ✅
```

### Nth from End
```
Move fast n+1 steps ahead, then move both until fast=None
slow.next is the node to remove
```

### Cycle Detection (Floyd's)
```
If cycle exists: fast and slow will meet inside cycle
To find cycle start: reset slow to head, move both 1 step → meet at start
```

---

## Reversal Dry Run

```
Input:  1 → 2 → 3 → None
prev=None, cur=1

Step 1: nxt=2, 1→None, prev=1, cur=2
Step 2: nxt=3, 2→1, prev=2, cur=3
Step 3: nxt=None, 3→2, prev=3, cur=None

Output: 3 → 2 → 1 → None  ✅
```

---

## LRU Cache Design

Combines **hash map** (O(1) lookup) + **doubly linked list** (O(1) insert/delete):

```
HashMap: key → node
DLL:     [dummy_head] ↔ [most_recent] ↔ ... ↔ [least_recent] ↔ [dummy_tail]

get(key):  move node to front → O(1)
put(key):  insert at front, evict tail if over capacity → O(1)
```

---

## Common Mistakes

- Not using a dummy node → extra null checks for head operations
- Losing reference to next node before redirecting pointer
- Off-by-one in "nth from end" (use n+1 gap, not n)
- Forgetting to handle cycle in palindrome check (restore list after reversing)
- Comparing nodes with `==` instead of `is` for identity checks

---

## Interview Q&A

**Q: Why use a linked list over an array?**
A: Linked lists have O(1) insert/delete at any position (given a pointer to that node) without shifting. Arrays have O(1) random access but O(n) insert/delete. Use linked lists when you have frequent insertions/deletions and don't need random access.

**Q: How does Floyd's cycle detection algorithm work?**
A: Two pointers — slow moves 1 step, fast moves 2 steps. If a cycle exists, fast will eventually lap slow and they'll meet inside the cycle. To find the cycle start: reset slow to head, keep fast at meeting point, move both 1 step at a time — they meet at the cycle start. This works due to a mathematical property of the distances.

**Q: How do you reverse a linked list in O(1) space?**
A: Iterative approach with three pointers: prev=None, cur=head. For each node: save next, point cur.next to prev, advance prev to cur, advance cur to saved next. Return prev as new head.

**Q: What is the time complexity of LRU Cache operations?**
A: O(1) for both get and put. The hash map provides O(1) node lookup, and the doubly linked list provides O(1) node removal and insertion at the front (given a pointer to the node).

**Q: How do you detect if a linked list is a palindrome in O(1) space?**
A: Find the middle using slow/fast pointers, reverse the second half in-place, compare first and second halves node by node, then optionally restore the list. O(n) time, O(1) space.
