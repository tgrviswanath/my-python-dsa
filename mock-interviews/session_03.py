"""
mock_interviews/session_03.py — FAANG-Style Mock Interview Session 3
Time: 45 minutes | Difficulty: Hard | Focus: Graphs + Advanced
"""
from typing import List
from collections import defaultdict, deque
import heapq


# ════════════════════════════════════════════════════════════
# PROBLEM 1 (20 min) — Hard
# ════════════════════════════════════════════════════════════
"""
PROBLEM: Find Critical and Pseudo-Critical Edges in MST
Given weighted undirected graph, find edges that must be in every MST
(critical) and edges that can be in some MST (pseudo-critical).

APPROACH:
1. Build MST using Kruskal's → get base MST weight
2. For each edge e:
   - Critical: remove e, if MST weight increases or graph disconnects → critical
   - Pseudo-critical: force include e, if MST weight == base → pseudo-critical
O(E² * α(V)) time
"""
def find_critical_pseudo_critical_edges(n: int, edges: List[List[int]]) -> List[List[int]]:
    # Add original index to each edge
    edges = [[u, v, w, i] for i, (u, v, w) in enumerate(edges)]
    edges.sort(key=lambda x: x[2])

    def kruskal(n, edges, skip=-1, force=-1):
        parent = list(range(n))
        def find(x):
            while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
            return x
        def union(x, y):
            px, py = find(x), find(y)
            if px == py: return False
            parent[px] = py; return True

        weight = 0; count = 0
        if force != -1:
            u, v, w, _ = edges[force]
            union(u, v); weight += w; count += 1
        for i, (u, v, w, _) in enumerate(edges):
            if i == skip: continue
            if union(u, v): weight += w; count += 1
        return weight if count == n-1 else float('inf')

    base_weight = kruskal(n, edges)
    critical, pseudo = [], []

    for i in range(len(edges)):
        # Check critical: skip edge i
        if kruskal(n, edges, skip=i) > base_weight:
            critical.append(edges[i][3])
        # Check pseudo-critical: force edge i
        elif kruskal(n, edges, force=i) == base_weight:
            pseudo.append(edges[i][3])

    return [critical, pseudo]


# ════════════════════════════════════════════════════════════
# PROBLEM 2 (15 min) — Medium-Hard
# ════════════════════════════════════════════════════════════
"""
PROBLEM: Longest Increasing Path in a Matrix
Find the longest strictly increasing path in a matrix (4 directions).

Example: [[9,9,4],[6,6,8],[2,1,1]] → 4 (path: 1→2→6→9)

APPROACH:
DFS + memoization. dp[i][j] = longest path starting at (i,j).
O(m*n) time — each cell computed once.
"""
def longest_increasing_path(matrix: List[List[int]]) -> int:
    if not matrix: return 0
    m, n = len(matrix), len(matrix[0])
    memo = {}

    def dfs(r, c):
        if (r, c) in memo: return memo[(r, c)]
        best = 1
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            nr, nc = r+dr, c+dc
            if 0<=nr<m and 0<=nc<n and matrix[nr][nc] > matrix[r][c]:
                best = max(best, 1 + dfs(nr, nc))
        memo[(r, c)] = best
        return best

    return max(dfs(r, c) for r in range(m) for c in range(n))


# ════════════════════════════════════════════════════════════
# PROBLEM 3 (10 min) — Medium
# ════════════════════════════════════════════════════════════
"""
PROBLEM: Design Twitter
Implement Twitter with: postTweet, getNewsFeed (10 most recent),
follow, unfollow.

APPROACH:
- tweets: {userId: [(timestamp, tweetId)]}
- following: {userId: set(followeeIds)}
- getNewsFeed: merge k sorted lists using min-heap
O(n log k) for getNewsFeed where k = number of followees
"""
class Twitter:
    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((-self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        users = self.following[userId] | {userId}
        for uid in users:
            if self.tweets[uid]:
                idx = len(self.tweets[uid]) - 1
                t, tid = self.tweets[uid][idx]
                heapq.heappush(heap, (t, tid, uid, idx))
        result = []
        while heap and len(result) < 10:
            t, tid, uid, idx = heapq.heappop(heap)
            result.append(tid)
            if idx > 0:
                t2, tid2 = self.tweets[uid][idx-1]
                heapq.heappush(heap, (t2, tid2, uid, idx-1))
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)


# ════════════════════════════════════════════════════════════
# SYSTEM DESIGN TIPS
# ════════════════════════════════════════════════════════════
SYSTEM_DESIGN_TIPS = """
🏗️ SYSTEM DESIGN FRAMEWORK (45-min interview)

1. CLARIFY REQUIREMENTS (5 min)
   - Functional: what features?
   - Non-functional: scale, latency, consistency, availability
   - Constraints: DAU, QPS, data size

2. CAPACITY ESTIMATION (5 min)
   - Storage: users × data_per_user
   - Bandwidth: QPS × request_size
   - Example: 100M DAU, 10 tweets/day = 1B tweets/day

3. HIGH-LEVEL DESIGN (10 min)
   - Draw main components: clients, load balancer, servers, DB, cache
   - Identify read vs write paths

4. DEEP DIVE (20 min)
   - Pick 2-3 critical components to detail
   - Database schema, API design, caching strategy
   - Handle bottlenecks

5. TRADE-OFFS (5 min)
   - SQL vs NoSQL, consistency vs availability
   - Horizontal vs vertical scaling

KEY CONCEPTS TO KNOW:
- CAP theorem, BASE vs ACID
- Consistent hashing for sharding
- CDN, load balancing strategies
- Message queues (Kafka, RabbitMQ)
- Caching patterns (write-through, write-back, cache-aside)
- Database replication and sharding
"""


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_session_03():
    # Critical edges
    result = find_critical_pseudo_critical_edges(5,
        [[0,1,1],[1,2,1],[2,3,2],[0,3,2],[0,4,3],[3,4,3],[1,4,6]])
    assert sorted(result[0]) == [0, 1]
    assert sorted(result[1]) == [2, 3, 4, 5]

    # Longest increasing path
    assert longest_increasing_path([[9,9,4],[6,6,8],[2,1,1]]) == 4
    assert longest_increasing_path([[3,4,5],[3,2,6],[2,2,1]]) == 4

    # Twitter
    tw = Twitter()
    tw.postTweet(1, 5); tw.postTweet(1, 3)
    assert tw.getNewsFeed(1) == [3, 5]
    tw.follow(1, 2); tw.postTweet(2, 6)
    assert tw.getNewsFeed(1) == [6, 3, 5]
    tw.unfollow(1, 2)
    assert tw.getNewsFeed(1) == [3, 5]

    print("✅ Session 03 tests passed!")
    print(SYSTEM_DESIGN_TIPS)


if __name__ == "__main__":
    test_session_03()
