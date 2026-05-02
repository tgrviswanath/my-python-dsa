# System Design Through the Lens of Data Structures & Algorithms

## Why DSA Matters in System Design

Every system design decision maps to a data structure or algorithm:

| System Component | Underlying DSA |
|-----------------|----------------|
| Database index | B-Tree |
| Cache eviction | LRU (Doubly Linked List + HashMap) |
| URL shortener | Hash function + Base62 encoding |
| Autocomplete | Trie |
| Recommendation engine | Graph (BFS/DFS) |
| Rate limiter | Sliding window / Token bucket |
| Load balancer | Consistent hashing |
| Search engine | Inverted index |
| Leaderboard | Sorted set (Skip list) |
| Distributed ID | Snowflake (bit manipulation) |

---

## LRU Cache — The Classic Design Problem

```python
from collections import OrderedDict

class LRUCache:
    """
    O(1) get and put using OrderedDict (doubly linked list + hashmap).
    Most recently used at end, least recently used at front.
    """
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)  # Mark as recently used
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)  # Evict LRU (front)

# Manual implementation (interview version)
class Node:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCacheManual:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}
        # Sentinel nodes (dummy head and tail)
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _insert_at_end(self, node: Node):
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._insert_at_end(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self._remove(self.cache[key])
        node = Node(key, value)
        self.cache[key] = node
        self._insert_at_end(node)
        if len(self.cache) > self.cap:
            lru = self.head.next
            self._remove(lru)
            del self.cache[lru.key]
```

---

## Consistent Hashing — Distributed Systems

```python
import hashlib
import bisect

class ConsistentHashRing:
    """
    Distributes keys across nodes with minimal remapping when nodes change.
    Used in: distributed caches, load balancers, distributed DBs.
    """
    def __init__(self, nodes: list[str] = None, replicas: int = 150):
        self.replicas = replicas  # Virtual nodes per server
        self.ring = {}            # hash → node
        self.sorted_keys = []     # Sorted hash values

        for node in (nodes or []):
            self.add_node(node)

    def _hash(self, key: str) -> int:
        return int(hashlib.md5(key.encode()).hexdigest(), 16)

    def add_node(self, node: str):
        for i in range(self.replicas):
            virtual_key = f"{node}:{i}"
            h = self._hash(virtual_key)
            self.ring[h] = node
            bisect.insort(self.sorted_keys, h)

    def remove_node(self, node: str):
        for i in range(self.replicas):
            virtual_key = f"{node}:{i}"
            h = self._hash(virtual_key)
            del self.ring[h]
            self.sorted_keys.remove(h)

    def get_node(self, key: str) -> str:
        """Find the node responsible for this key."""
        if not self.ring:
            return None
        h = self._hash(key)
        # Find first node clockwise from hash
        idx = bisect.bisect(self.sorted_keys, h) % len(self.sorted_keys)
        return self.ring[self.sorted_keys[idx]]

# Demo
ring = ConsistentHashRing(["server1", "server2", "server3"])
print(ring.get_node("user:123"))   # → server2
print(ring.get_node("user:456"))   # → server1

# Add server — only ~1/N keys remapped
ring.add_node("server4")
print(ring.get_node("user:123"))   # May or may not change
```

---

## Trie — Autocomplete System

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.count = 0  # How many times this word was searched

class AutocompleteSystem:
    """
    Trie-based autocomplete with frequency ranking.
    Used in: search engines, IDE autocomplete, URL bars.
    """
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str, count: int = 1):
        node = self.root
        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        node.count += count

    def search_prefix(self, prefix: str) -> list[tuple[str, int]]:
        """Return all words with given prefix, sorted by frequency."""
        node = self.root
        for char in prefix.lower():
            if char not in node.children:
                return []
            node = node.children[char]

        results = []
        self._dfs(node, prefix, results)
        return sorted(results, key=lambda x: -x[1])[:10]  # Top 10

    def _dfs(self, node: TrieNode, current: str, results: list):
        if node.is_end:
            results.append((current, node.count))
        for char, child in node.children.items():
            self._dfs(child, current + char, results)

# Usage
ac = AutocompleteSystem()
for word, count in [("python", 100), ("pytorch", 80), ("pandas", 60),
                    ("postgresql", 40), ("postman", 30)]:
    ac.insert(word, count)

print(ac.search_prefix("py"))   # [("python", 100), ("pytorch", 80)]
print(ac.search_prefix("po"))   # [("postgresql", 40), ("postman", 30)]
```

---

## Rate Limiter Algorithms

```python
import time
from collections import deque

# 1. Fixed Window Counter
class FixedWindowRateLimiter:
    def __init__(self, limit: int, window: int):
        self.limit = limit
        self.window = window
        self.counts = {}  # {window_key: count}

    def is_allowed(self, user_id: str) -> bool:
        window_key = f"{user_id}:{int(time.time()) // self.window}"
        self.counts[window_key] = self.counts.get(window_key, 0) + 1
        return self.counts[window_key] <= self.limit

# 2. Sliding Window Log
class SlidingWindowRateLimiter:
    def __init__(self, limit: int, window: int):
        self.limit = limit
        self.window = window
        self.logs = {}  # {user_id: deque of timestamps}

    def is_allowed(self, user_id: str) -> bool:
        now = time.time()
        if user_id not in self.logs:
            self.logs[user_id] = deque()

        log = self.logs[user_id]
        # Remove timestamps outside window
        while log and log[0] <= now - self.window:
            log.popleft()

        if len(log) < self.limit:
            log.append(now)
            return True
        return False

# 3. Token Bucket (most common in production)
class TokenBucket:
    def __init__(self, capacity: int, refill_rate: float):
        self.capacity = capacity
        self.tokens = capacity
        self.refill_rate = refill_rate  # tokens per second
        self.last_refill = time.time()

    def consume(self, tokens: int = 1) -> bool:
        now = time.time()
        elapsed = now - self.last_refill
        self.tokens = min(self.capacity,
                          self.tokens + elapsed * self.refill_rate)
        self.last_refill = now

        if self.tokens >= tokens:
            self.tokens -= tokens
            return True
        return False
```

---

## Designing a Distributed ID Generator (Snowflake)

```python
import time
import threading

class SnowflakeIDGenerator:
    """
    64-bit unique ID: timestamp(41) + datacenter(5) + machine(5) + sequence(12)
    Generates ~4M unique IDs per second per machine.
    Used by: Twitter, Discord, Instagram.
    """
    EPOCH = 1609459200000  # 2021-01-01 in milliseconds

    def __init__(self, datacenter_id: int, machine_id: int):
        assert 0 <= datacenter_id < 32
        assert 0 <= machine_id < 32
        self.datacenter_id = datacenter_id
        self.machine_id = machine_id
        self.sequence = 0
        self.last_timestamp = -1
        self._lock = threading.Lock()

    def generate(self) -> int:
        with self._lock:
            timestamp = int(time.time() * 1000) - self.EPOCH

            if timestamp == self.last_timestamp:
                self.sequence = (self.sequence + 1) & 0xFFF  # 12 bits
                if self.sequence == 0:
                    # Sequence exhausted — wait for next millisecond
                    while timestamp <= self.last_timestamp:
                        timestamp = int(time.time() * 1000) - self.EPOCH
            else:
                self.sequence = 0

            self.last_timestamp = timestamp

            return (timestamp << 22) | (self.datacenter_id << 17) | \
                   (self.machine_id << 12) | self.sequence

gen = SnowflakeIDGenerator(datacenter_id=1, machine_id=1)
id1 = gen.generate()
id2 = gen.generate()
print(id1, id2)  # Unique, monotonically increasing
```

---

## Interview Q&A

### Q1: Design a leaderboard system for a game with 10M players
```
Data structure: Sorted Set (Redis ZADD/ZRANK)
  - O(log N) insert/update
  - O(log N + M) range query
  - O(log N) rank lookup

Implementation:
  redis.zadd("leaderboard", {user_id: score})
  redis.zrevrank("leaderboard", user_id)  # Rank
  redis.zrevrange("leaderboard", 0, 99, withscores=True)  # Top 100

For 10M players:
  - Redis sorted set handles this easily (< 1GB memory)
  - Persist to DB periodically for durability
  - Shard by game_id for multiple games
```

### Q2: What data structure would you use for a "recently viewed" feature?
A **fixed-size deque** (double-ended queue): O(1) add to front, O(1) remove from back when full. In Redis: `LPUSH user:123:recent item_id` + `LTRIM user:123:recent 0 9` (keep last 10). Alternatively, a **circular buffer** for fixed-size in-memory storage.

### Q3: How does a database B-Tree index work?
B-Tree is a self-balancing tree where each node holds multiple keys and pointers. All leaf nodes are at the same depth. Searches are O(log N). Insertions maintain balance by splitting nodes. For a table with 1M rows and a B-Tree index, finding a row takes ~20 comparisons (log₂(1M) ≈ 20) instead of 1M sequential scans.
