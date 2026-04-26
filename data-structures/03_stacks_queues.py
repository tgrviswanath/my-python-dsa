"""
03_stacks_queues.py — Stacks, Queues, Monotonic Stack, Deque
Covers: valid parentheses, next greater element, sliding window max
"""
from typing import List
from collections import deque


# ════════════════════════════════════════════════════════════
# STACK APPLICATIONS
# ════════════════════════════════════════════════════════════

def is_valid_parentheses(s: str) -> bool:
    """
    Valid parentheses using stack.
    O(n) time, O(n) space.
    """
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    for ch in s:
        if ch in mapping:
            top = stack.pop() if stack else '#'
            if mapping[ch] != top:
                return False
        else:
            stack.append(ch)
    return not stack


def evaluate_rpn(tokens: List[str]) -> int:
    """
    Evaluate Reverse Polish Notation.
    O(n) time, O(n) space.
    """
    stack = []
    ops = {'+', '-', '*', '/'}
    for token in tokens:
        if token in ops:
            b, a = stack.pop(), stack.pop()
            if token == '+': stack.append(a + b)
            elif token == '-': stack.append(a - b)
            elif token == '*': stack.append(a * b)
            else: stack.append(int(a / b))   # truncate toward zero
        else:
            stack.append(int(token))
    return stack[0]


def daily_temperatures(temps: List[int]) -> List[int]:
    """
    Days until warmer temperature (monotonic decreasing stack).
    O(n) time, O(n) space.
    Stack stores indices of unresolved temperatures.
    """
    result = [0] * len(temps)
    stack = []   # indices, decreasing temps
    for i, temp in enumerate(temps):
        while stack and temps[stack[-1]] < temp:
            idx = stack.pop()
            result[idx] = i - idx
        stack.append(i)
    return result


def next_greater_element(nums1: List[int], nums2: List[int]) -> List[int]:
    """
    For each element in nums1, find next greater in nums2.
    O(n+m) time using monotonic stack + hash map.
    """
    next_greater = {}
    stack = []
    for num in nums2:
        while stack and stack[-1] < num:
            next_greater[stack.pop()] = num
        stack.append(num)
    return [next_greater.get(n, -1) for n in nums1]


def largest_rectangle_histogram(heights: List[int]) -> int:
    """
    Largest rectangle in histogram.
    O(n) time, O(n) space — monotonic increasing stack.
    Key: for each bar, find left/right boundary where it's the shortest.
    """
    stack = []   # indices, increasing heights
    max_area = 0
    heights = heights + [0]   # sentinel to flush stack
    for i, h in enumerate(heights):
        start = i
        while stack and heights[stack[-1]] > h:
            idx = stack.pop()
            width = i - (stack[-1] + 1 if stack else 0)
            max_area = max(max_area, heights[idx] * width)
            start = idx
        stack.append(start)
        # Trick: use start (not i) to extend left boundary
    return max_area


def min_stack() -> 'MinStack':
    return MinStack()

class MinStack:
    """
    Stack with O(1) getMin().
    Use auxiliary stack to track minimums.
    """
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        min_val = min(val, self.min_stack[-1] if self.min_stack else val)
        self.min_stack.append(min_val)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


# ════════════════════════════════════════════════════════════
# QUEUE APPLICATIONS
# ════════════════════════════════════════════════════════════

class MyQueue:
    """
    Implement queue using two stacks.
    Amortized O(1) per operation.
    """
    def __init__(self):
        self.inbox = []    # push here
        self.outbox = []   # pop from here

    def push(self, x: int) -> None:
        self.inbox.append(x)

    def pop(self) -> int:
        self._transfer()
        return self.outbox.pop()

    def peek(self) -> int:
        self._transfer()
        return self.outbox[-1]

    def empty(self) -> bool:
        return not self.inbox and not self.outbox

    def _transfer(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())


def sliding_window_maximum(nums: List[int], k: int) -> List[int]:
    """
    Maximum in each sliding window of size k.
    O(n) time, O(k) space — monotonic deque.
    Deque stores indices, front = max of current window.
    """
    dq = deque()   # indices, decreasing values
    result = []
    for i, num in enumerate(nums):
        # Remove elements outside window
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        # Remove smaller elements (they can never be max)
        while dq and nums[dq[-1]] < num:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_stacks_queues():
    # Valid parentheses
    assert is_valid_parentheses("()[]{}") == True
    assert is_valid_parentheses("(]") == False
    assert is_valid_parentheses("{[]}") == True
    assert is_valid_parentheses("") == True

    # RPN
    assert evaluate_rpn(["2","1","+","3","*"]) == 9
    assert evaluate_rpn(["4","13","5","/","+"]) == 6

    # Daily temperatures
    assert daily_temperatures([73,74,75,71,69,72,76,73]) == [1,1,4,2,1,1,0,0]

    # Next greater element
    assert next_greater_element([4,1,2],[1,3,4,2]) == [-1,3,-1]

    # Largest rectangle
    assert largest_rectangle_histogram([2,1,5,6,2,3]) == 10
    assert largest_rectangle_histogram([2,4]) == 4

    # Min stack
    ms = MinStack()
    ms.push(-2); ms.push(0); ms.push(-3)
    assert ms.getMin() == -3
    ms.pop()
    assert ms.top() == 0
    assert ms.getMin() == -2

    # Queue from stacks
    q = MyQueue()
    q.push(1); q.push(2)
    assert q.peek() == 1
    assert q.pop() == 1
    assert q.empty() == False

    # Sliding window max
    assert sliding_window_maximum([1,3,-1,-3,5,3,6,7], 3) == [3,3,5,5,6,7]
    assert sliding_window_maximum([1], 1) == [1]

    print("✅ All stack & queue tests passed!")


if __name__ == "__main__":
    test_stacks_queues()
