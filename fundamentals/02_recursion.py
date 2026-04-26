"""
02_recursion.py — Recursion & Backtracking Fundamentals
Covers: base cases, call stack, tail recursion, backtracking template
"""
from typing import List, Optional


# ════════════════════════════════════════════════════════════
# RECURSION FUNDAMENTALS
# ════════════════════════════════════════════════════════════

def factorial(n: int) -> int:
    """
    O(n) time, O(n) space (call stack).
    Dry run: factorial(4)
      → 4 * factorial(3)
      → 4 * 3 * factorial(2)
      → 4 * 3 * 2 * factorial(1)
      → 4 * 3 * 2 * 1 = 24
    """
    if n <= 1:          # base case
        return 1
    return n * factorial(n - 1)  # recursive case


def power(base: int, exp: int) -> int:
    """
    Fast power: O(log n) time via divide & conquer.
    power(2, 10) = power(2,5)^2 = (power(2,2)^2 * 2)^2
    """
    if exp == 0:
        return 1
    if exp % 2 == 0:
        half = power(base, exp // 2)
        return half * half
    return base * power(base, exp - 1)


def flatten(nested: list) -> list:
    """Flatten arbitrarily nested list. O(n) time."""
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


# ════════════════════════════════════════════════════════════
# BACKTRACKING TEMPLATE
# ════════════════════════════════════════════════════════════
# def backtrack(state, choices):
#     if is_solution(state):
#         record(state)
#         return
#     for choice in choices:
#         if is_valid(choice, state):
#             make_choice(state, choice)
#             backtrack(state, next_choices)
#             undo_choice(state, choice)   ← KEY STEP


def subsets(nums: List[int]) -> List[List[int]]:
    """
    Generate all subsets (power set).
    Time: O(2^n * n), Space: O(2^n * n)

    Dry run for [1,2,3]:
    [] → [1] → [1,2] → [1,2,3]
              → [1,3]
       → [2] → [2,3]
       → [3]
    """
    result = []

    def backtrack(start: int, current: List[int]):
        result.append(current[:])          # record current state
        for i in range(start, len(nums)):
            current.append(nums[i])        # make choice
            backtrack(i + 1, current)      # recurse
            current.pop()                  # undo choice

    backtrack(0, [])
    return result


def permutations(nums: List[int]) -> List[List[int]]:
    """
    Generate all permutations.
    Time: O(n! * n), Space: O(n! * n)
    """
    result = []

    def backtrack(current: List[int], remaining: List[int]):
        if not remaining:
            result.append(current[:])
            return
        for i in range(len(remaining)):
            current.append(remaining[i])
            backtrack(current, remaining[:i] + remaining[i+1:])
            current.pop()

    backtrack([], nums)
    return result


def combinations(n: int, k: int) -> List[List[int]]:
    """
    Choose k numbers from 1..n.
    Time: O(C(n,k) * k), Space: O(k)
    """
    result = []

    def backtrack(start: int, current: List[int]):
        if len(current) == k:
            result.append(current[:])
            return
        # Pruning: remaining needed = k - len(current)
        for i in range(start, n - (k - len(current)) + 2):
            current.append(i)
            backtrack(i + 1, current)
            current.pop()

    backtrack(1, [])
    return result


def n_queens(n: int) -> List[List[str]]:
    """
    Place n queens on n×n board with no attacks.
    Time: O(n!), Space: O(n²)
    """
    result = []
    cols = set()
    diag1 = set()   # row - col
    diag2 = set()   # row + col

    def backtrack(row: int, board: List[List[str]]):
        if row == n:
            result.append(["".join(r) for r in board])
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            cols.add(col); diag1.add(row - col); diag2.add(row + col)
            board[row][col] = 'Q'
            backtrack(row + 1, board)
            board[row][col] = '.'
            cols.remove(col); diag1.remove(row - col); diag2.remove(row + col)

    board = [['.' for _ in range(n)] for _ in range(n)]
    backtrack(0, board)
    return result


def word_search(board: List[List[str]], word: str) -> bool:
    """
    Find word in 2D grid (4-directional).
    Time: O(m*n*4^L), Space: O(L) where L=len(word)
    """
    rows, cols = len(board), len(board[0])

    def dfs(r: int, c: int, idx: int) -> bool:
        if idx == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return False
        if board[r][c] != word[idx]:
            return False
        temp, board[r][c] = board[r][c], '#'   # mark visited
        found = any(dfs(r+dr, c+dc, idx+1) for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)])
        board[r][c] = temp                      # restore
        return found

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_recursion():
    assert factorial(5) == 120
    assert factorial(0) == 1
    assert power(2, 10) == 1024
    assert power(3, 0) == 1
    assert flatten([1, [2, [3, [4]]], 5]) == [1, 2, 3, 4, 5]

def test_backtracking():
    assert sorted(subsets([1, 2, 3])) == sorted([
        [], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3]
    ])
    assert len(permutations([1, 2, 3])) == 6
    assert sorted(combinations(4, 2)) == [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
    assert len(n_queens(4)) == 2
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    assert word_search(board, "ABCCED") == True
    assert word_search(board, "SEE") == True
    assert word_search(board, "ABCB") == False

    print("✅ All recursion & backtracking tests passed!")


if __name__ == "__main__":
    test_recursion()
    test_backtracking()
