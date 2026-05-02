# 03 — Stacks & Queues

## Stack (LIFO)

```
push(1) push(2) push(3)
Stack: [1, 2, 3] ← top
pop() → 3, pop() → 2
```

Python: use `list` — `append()` = push, `pop()` = pop. Both O(1).

## Queue (FIFO)

```
enqueue(1) enqueue(2) enqueue(3)
Queue: 1 ← 2 ← 3
dequeue() → 1, dequeue() → 2
```

Python: use `collections.deque` — `append()` = enqueue, `popleft()` = dequeue. Both O(1).
Never use `list.pop(0)` for queues — it's O(n).

---

## Monotonic Stack

A stack that maintains elements in monotonically increasing or decreasing order.

**Monotonic Decreasing Stack** (for "next greater element"):
```
Process [2, 1, 5, 6, 2, 3]:
i=0: stack=[2]
i=1: 1<2, stack=[2,1]
i=2: 5>1 → pop 1 (next greater=5), 5>2 → pop 2 (next greater=5), stack=[5]
i=3: 6>5 → pop 5 (next greater=6), stack=[6]
i=4: 2<6, stack=[6,2]
i=5: 3>2 → pop 2 (next greater=3), stack=[6,3]
```

**When to use**: next greater/smaller element, daily temperatures, largest rectangle.

---

## Complexity

| Operation | Stack (list) | Queue (deque) | Monotonic Stack |
|-----------|-------------|---------------|-----------------|
| Push/Enqueue | O(1) | O(1) | O(1) amortized |
| Pop/Dequeue | O(1) | O(1) | O(1) |
| Peek | O(1) | O(1) | O(1) |
| Space | O(n) | O(n) | O(n) |

---

## Common Mistakes

- Using `list.pop(0)` for queue operations — O(n), use `deque.popleft()`
- Not checking if stack is empty before `pop()` or `peek()`
- Confusing monotonic increasing vs decreasing stack direction
- Forgetting to flush remaining stack elements at the end (e.g., histogram problem)

---

## Interview Q&A

**Q: How do you implement a queue using two stacks?**
A: Use inbox and outbox stacks. Push to inbox. For pop/peek, if outbox is empty, transfer all inbox elements to outbox (reverses order). Pop from outbox. Amortized O(1) per operation since each element moves at most twice.

**Q: What is a monotonic stack and when do you use it?**
A: A stack maintaining elements in sorted order (increasing or decreasing). Used for problems requiring the next greater/smaller element, span calculations, and histogram area. Each element is pushed and popped at most once → O(n) total.

**Q: What does "Using filesort" mean in MySQL EXPLAIN? (cross-domain)**
A: Unrelated to stacks — but the concept of "maintaining order" applies. A monotonic stack maintains order just like an index maintains sorted order for O(log n) lookups.

**Q: How does the Min Stack work?**
A: Maintain a parallel auxiliary stack that tracks the minimum at each level. When pushing x, push min(x, aux_stack.top()) to the aux stack. getMin() returns aux_stack.top(). O(1) all operations, O(n) space.
