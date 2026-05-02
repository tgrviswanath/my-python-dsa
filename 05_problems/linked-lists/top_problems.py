"""
problems/linked-lists/top_problems.py
Difficulty-labeled linked list interview problems
"""
from typing import Optional, List
from collections import defaultdict


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val; self.next = next

def make(vals): 
    d = ListNode(0); c = d
    for v in vals: c.next = ListNode(v); c = c.next
    return d.next

def to_list(head):
    r = []
    while head: r.append(head.val); head = head.next
    return r


# ── EASY ──────────────────────────────────────────────────────

# E1: Reverse Linked List
def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """O(n) time, O(1) space."""
    prev, cur = None, head
    while cur:
        nxt = cur.next; cur.next = prev; prev = cur; cur = nxt
    return prev

# E2: Merge Two Sorted Lists
def merge_sorted(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    """O(n+m) time, O(1) space."""
    dummy = ListNode(0); cur = dummy
    while l1 and l2:
        if l1.val <= l2.val: cur.next = l1; l1 = l1.next
        else: cur.next = l2; l2 = l2.next
        cur = cur.next
    cur.next = l1 or l2
    return dummy.next

# E3: Linked List Cycle
def has_cycle(head: Optional[ListNode]) -> bool:
    """O(n) time, O(1) space. Floyd's algorithm."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next; fast = fast.next.next
        if slow is fast: return True
    return False

# E4: Middle of Linked List
def find_middle(head: Optional[ListNode]) -> Optional[ListNode]:
    """O(n) time, O(1) space."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next; fast = fast.next.next
    return slow

# E5: Delete Node (given only that node)
def delete_node(node: ListNode) -> None:
    """O(1) time. Copy next value, skip next node."""
    node.val = node.next.val
    node.next = node.next.next


# ── MEDIUM ────────────────────────────────────────────────────

# M1: Remove Nth Node From End
def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    """O(n) time, O(1) space. Two pointers with n+1 gap."""
    dummy = ListNode(0, head); fast = slow = dummy
    for _ in range(n + 1): fast = fast.next
    while fast: fast = fast.next; slow = slow.next
    slow.next = slow.next.next
    return dummy.next

# M2: Reorder List (L0→Ln→L1→Ln-1→...)
def reorder_list(head: Optional[ListNode]) -> None:
    """O(n) time, O(1) space. Find mid → reverse second half → merge."""
    if not head or not head.next: return
    slow, fast = head, head.next
    while fast and fast.next: slow = slow.next; fast = fast.next.next
    second = slow.next; slow.next = None
    prev, cur = None, second
    while cur: nxt = cur.next; cur.next = prev; prev = cur; cur = nxt
    second = prev
    first = head
    while second:
        t1, t2 = first.next, second.next
        first.next = second; second.next = t1
        first = t1; second = t2

# M3: Add Two Numbers (reversed digits)
def add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    """O(max(m,n)) time."""
    dummy = ListNode(0); cur = dummy; carry = 0
    while l1 or l2 or carry:
        val = carry
        if l1: val += l1.val; l1 = l1.next
        if l2: val += l2.val; l2 = l2.next
        carry, val = divmod(val, 10)
        cur.next = ListNode(val); cur = cur.next
    return dummy.next

# M4: Odd Even Linked List
def odd_even_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """O(n) time, O(1) space. Group odd-indexed then even-indexed nodes."""
    if not head: return head
    odd = head; even = head.next; even_head = even
    while even and even.next:
        odd.next = even.next; odd = odd.next
        even.next = odd.next; even = even.next
    odd.next = even_head
    return head

# M5: Swap Nodes in Pairs
def swap_pairs(head: Optional[ListNode]) -> Optional[ListNode]:
    """O(n) time, O(1) space."""
    dummy = ListNode(0, head); prev = dummy
    while prev.next and prev.next.next:
        a, b = prev.next, prev.next.next
        prev.next = b; a.next = b.next; b.next = a
        prev = a
    return dummy.next

# M6: Sort List (merge sort)
def sort_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """O(n log n) time, O(log n) space."""
    if not head or not head.next: return head
    slow, fast = head, head.next
    while fast and fast.next: slow = slow.next; fast = fast.next.next
    mid = slow.next; slow.next = None
    left = sort_list(head); right = sort_list(mid)
    dummy = ListNode(0); cur = dummy
    while left and right:
        if left.val <= right.val: cur.next = left; left = left.next
        else: cur.next = right; right = right.next
        cur = cur.next
    cur.next = left or right
    return dummy.next


# ── HARD ──────────────────────────────────────────────────────

# H1: Merge K Sorted Lists
def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """O(n log k) time using min-heap."""
    import heapq
    heap = []
    for i, node in enumerate(lists):
        if node: heapq.heappush(heap, (node.val, i, node))
    dummy = ListNode(0); cur = dummy
    while heap:
        val, i, node = heapq.heappop(heap)
        cur.next = node; cur = cur.next
        if node.next: heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next

# H2: Reverse Nodes in K-Group
def reverse_k_group(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    """O(n) time, O(1) space."""
    def reverse(node, k):
        prev, cur = None, node
        for _ in range(k):
            if not cur: return None, node
            nxt = cur.next; cur.next = prev; prev = cur; cur = nxt
        return prev, cur

    dummy = ListNode(0, head); group_prev = dummy
    while True:
        new_head, remaining = reverse(group_prev.next, k)
        if not new_head: break
        group_prev.next.next = remaining
        group_prev.next = new_head
        for _ in range(k): group_prev = group_prev.next
    return dummy.next

# H3: Copy List with Random Pointer
def copy_random_list(head):
    """O(n) time, O(n) space."""
    if not head: return None
    old_to_new = {}
    cur = head
    while cur:
        old_to_new[cur] = type(cur)(cur.val)
        cur = cur.next
    cur = head
    while cur:
        if cur.next: old_to_new[cur].next = old_to_new[cur.next]
        if cur.random: old_to_new[cur].random = old_to_new[cur.random]
        cur = cur.next
    return old_to_new[head]


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_linked_list_problems():
    # Easy
    assert to_list(reverse_list(make([1,2,3,4,5]))) == [5,4,3,2,1]
    assert to_list(merge_sorted(make([1,2,4]), make([1,3,4]))) == [1,1,2,3,4,4]
    assert has_cycle(make([1,2,3])) == False
    assert find_middle(make([1,2,3,4,5])).val == 3
    assert find_middle(make([1,2,3,4])).val == 3

    # Medium
    assert to_list(remove_nth_from_end(make([1,2,3,4,5]), 2)) == [1,2,3,5]
    assert to_list(add_two_numbers(make([2,4,3]), make([5,6,4]))) == [7,0,8]
    assert to_list(odd_even_list(make([1,2,3,4,5]))) == [1,3,5,2,4]
    assert to_list(swap_pairs(make([1,2,3,4]))) == [2,1,4,3]
    assert to_list(sort_list(make([4,2,1,3]))) == [1,2,3,4]

    # Hard
    lists = [make([1,4,5]), make([1,3,4]), make([2,6])]
    assert to_list(merge_k_lists(lists)) == [1,1,2,3,4,4,5,6]
    assert to_list(reverse_k_group(make([1,2,3,4,5]), 2)) == [2,1,4,3,5]

    print("✅ All linked list problem tests passed!")


if __name__ == "__main__":
    test_linked_list_problems()
