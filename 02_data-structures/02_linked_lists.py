"""
02_linked_lists.py — Singly & Doubly Linked Lists
Covers: reversal, cycle detection, merge, nth from end, LRU Cache
"""
from typing import Optional


# ════════════════════════════════════════════════════════════
# NODE DEFINITIONS
# ════════════════════════════════════════════════════════════

class ListNode:
    def __init__(self, val: int = 0, next: 'Optional[ListNode]' = None):
        self.val = val
        self.next = next

    def __repr__(self):
        vals, node = [], self
        while node:
            vals.append(str(node.val))
            node = node.next
        return " → ".join(vals)


def make_list(vals: list) -> Optional[ListNode]:
    """Helper: create linked list from list."""
    dummy = ListNode(0)
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next

def to_list(head: Optional[ListNode]) -> list:
    """Helper: convert linked list to Python list."""
    result, node = [], head
    while node:
        result.append(node.val)
        node = node.next
    return result


# ════════════════════════════════════════════════════════════
# CORE OPERATIONS
# ════════════════════════════════════════════════════════════

def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Reverse singly linked list.
    O(n) time, O(1) space — iterative.
    Dry run: 1→2→3→None
      prev=None, cur=1: 1→None, prev=1, cur=2
      prev=1,   cur=2: 2→1→None, prev=2, cur=3
      prev=2,   cur=3: 3→2→1→None, prev=3, cur=None
    """
    prev, cur = None, head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def reverse_list_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
    """O(n) time, O(n) space (call stack)."""
    if not head or not head.next:
        return head
    new_head = reverse_list_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head


def has_cycle(head: Optional[ListNode]) -> bool:
    """
    Floyd's cycle detection (fast & slow pointers).
    O(n) time, O(1) space.
    If cycle exists, fast and slow will meet.
    """
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def find_cycle_start(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Find where cycle begins.
    After meeting point: reset one pointer to head.
    Move both one step at a time → they meet at cycle start.
    Mathematical proof: distance from head to cycle start
    equals distance from meeting point to cycle start.
    """
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            slow = head
            while slow is not fast:
                slow = slow.next
                fast = fast.next
            return slow
    return None


def merge_two_sorted(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    """
    Merge two sorted linked lists. O(n+m) time, O(1) space.
    """
    dummy = ListNode(0)
    cur = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            cur.next = l1; l1 = l1.next
        else:
            cur.next = l2; l2 = l2.next
        cur = cur.next
    cur.next = l1 or l2
    return dummy.next


def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    """
    Remove nth node from end in one pass.
    O(n) time, O(1) space — two pointers with n gap.
    """
    dummy = ListNode(0, head)
    fast = slow = dummy
    for _ in range(n + 1):
        fast = fast.next
    while fast:
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next
    return dummy.next


def find_middle(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Find middle node (slow/fast pointers).
    For even length, returns second middle.
    """
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def is_palindrome_list(head: Optional[ListNode]) -> bool:
    """
    Check if linked list is palindrome.
    O(n) time, O(1) space.
    Steps: find middle → reverse second half → compare → restore
    """
    if not head or not head.next:
        return True
    # Find middle
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    # Reverse second half
    second = reverse_list(slow)
    first = head
    # Compare
    result = True
    p = second
    while p:
        if first.val != p.val:
            result = False
            break
        first = first.next
        p = p.next
    # Restore (optional in interviews)
    reverse_list(second)
    return result


def reorder_list(head: Optional[ListNode]) -> None:
    """
    Reorder: L0→L1→...→Ln to L0→Ln→L1→Ln-1→...
    O(n) time, O(1) space.
    Steps: find middle → reverse second half → merge alternately
    """
    if not head or not head.next:
        return
    # Find middle
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    second = slow.next
    slow.next = None
    # Reverse second half
    second = reverse_list(second)
    # Merge
    first = head
    while second:
        tmp1, tmp2 = first.next, second.next
        first.next = second
        second.next = tmp1
        first = tmp1
        second = tmp2


def add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    """
    Add two numbers represented as reversed linked lists.
    O(max(m,n)) time, O(max(m,n)) space.
    """
    dummy = ListNode(0)
    cur = dummy
    carry = 0
    while l1 or l2 or carry:
        val = carry
        if l1: val += l1.val; l1 = l1.next
        if l2: val += l2.val; l2 = l2.next
        carry, val = divmod(val, 10)
        cur.next = ListNode(val)
        cur = cur.next
    return dummy.next


# ════════════════════════════════════════════════════════════
# DOUBLY LINKED LIST
# ════════════════════════════════════════════════════════════

class DLLNode:
    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val
        self.prev = self.next = None


class DoublyLinkedList:
    """Used internally by LRU Cache."""
    def __init__(self):
        self.head = DLLNode()   # dummy head
        self.tail = DLLNode()   # dummy tail
        self.head.next = self.tail
        self.tail.prev = self.head

    def insert_front(self, node: DLLNode):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def remove(self, node: DLLNode):
        node.prev.next = node.next
        node.next.prev = node.prev

    def remove_last(self) -> DLLNode:
        node = self.tail.prev
        self.remove(node)
        return node


# ════════════════════════════════════════════════════════════
# LRU CACHE
# ════════════════════════════════════════════════════════════

class LRUCache:
    """
    O(1) get and put using hash map + doubly linked list.
    Hash map: key → node (O(1) lookup)
    DLL: maintains order (most recent at front)
    """
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.dll = DoublyLinkedList()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.dll.remove(node)
        self.dll.insert_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.dll.remove(self.cache[key])
        node = DLLNode(key, value)
        self.dll.insert_front(node)
        self.cache[key] = node
        if len(self.cache) > self.capacity:
            lru = self.dll.remove_last()
            del self.cache[lru.key]


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_linked_lists():
    # Reverse
    assert to_list(reverse_list(make_list([1,2,3,4,5]))) == [5,4,3,2,1]
    assert to_list(reverse_list_recursive(make_list([1,2,3]))) == [3,2,1]

    # Cycle detection
    head = make_list([3,2,0,-4])
    assert has_cycle(head) == False
    # Create cycle: -4 → 2
    nodes = []
    cur = head
    while cur:
        nodes.append(cur); cur = cur.next
    nodes[-1].next = nodes[1]
    assert has_cycle(head) == True

    # Merge sorted
    l1 = make_list([1,2,4])
    l2 = make_list([1,3,4])
    assert to_list(merge_two_sorted(l1, l2)) == [1,1,2,3,4,4]

    # Remove nth from end
    assert to_list(remove_nth_from_end(make_list([1,2,3,4,5]), 2)) == [1,2,3,5]

    # Middle
    assert find_middle(make_list([1,2,3,4,5])).val == 3
    assert find_middle(make_list([1,2,3,4])).val == 3

    # Palindrome
    assert is_palindrome_list(make_list([1,2,2,1])) == True
    assert is_palindrome_list(make_list([1,2])) == False

    # Add two numbers: 342 + 465 = 807
    l1 = make_list([2,4,3])
    l2 = make_list([5,6,4])
    assert to_list(add_two_numbers(l1, l2)) == [7,0,8]

    # LRU Cache
    lru = LRUCache(2)
    lru.put(1, 1); lru.put(2, 2)
    assert lru.get(1) == 1
    lru.put(3, 3)               # evicts key 2
    assert lru.get(2) == -1
    lru.put(4, 4)               # evicts key 1
    assert lru.get(1) == -1
    assert lru.get(3) == 3
    assert lru.get(4) == 4

    print("✅ All linked list tests passed!")


if __name__ == "__main__":
    test_linked_lists()
