"""
PYTHON CODING INTERVIEW QUESTIONS - 40 SOLUTIONS

Each question is implemented as a reusable function.
Run this file to see sample outputs for all 40 questions.
No external packages are required.
"""


# 1. Second-largest unique element without sort() or max()
def second_largest(arr):
    largest = second = None
    for x in arr:
        if largest is None or x > largest:
            if x != largest:
                second = largest
            largest = x
        elif x != largest and (second is None or x > second):
            second = x
    if second is None:
        raise ValueError("At least two unique values are required")
    return second


# 2. All pairs whose sum equals target (unique value pairs)
def pairs_with_sum(arr, target):
    seen, pairs = set(), set()
    for x in arr:
        other = target - x
        if other in seen:
            pairs.add((min(x, other), max(x, other)))
        seen.add(x)
    return sorted(pairs)


# 3. Move zeros to end, preserving other elements' order
def move_zeros(arr):
    nonzero = [x for x in arr if x != 0]
    return nonzero + [0] * (len(arr) - len(nonzero))


# 4. Missing number from 1 to N; array has N-1 values
def missing_number(arr, n):
    return n * (n + 1) // 2 - sum(arr)


# 5. Duplicate elements without nested loops
def find_duplicates(arr):
    seen, duplicates = set(), set()
    for x in arr:
        if x in seen:
            duplicates.add(x)
        else:
            seen.add(x)
    return list(duplicates)


# 6. First non-repeating character
def first_non_repeating(text):
    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in text:
        if counts[ch] == 1:
            return ch
    return None


# 7. Anagram check without sorted()
def are_anagrams(a, b):
    if len(a) != len(b):
        return False
    counts = {}
    for ch in a:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in b:
        counts[ch] = counts.get(ch, 0) - 1
        if counts[ch] < 0:
            return False
    return all(value == 0 for value in counts.values())


# 8. Merge two sorted arrays without sort()
def merge_sorted(a, b):
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    return result + a[i:] + b[j:]


# 9. Rotate array right by K positions
def rotate_right(arr, k):
    if not arr:
        return []
    k %= len(arr)
    return arr[-k:] + arr[:-k] if k else arr[:]


# 10. Intersection including duplicate occurrences
def intersection_with_duplicates(a, b):
    counts = {}
    for x in a:
        counts[x] = counts.get(x, 0) + 1
    result = []
    for x in b:
        if counts.get(x, 0) > 0:
            result.append(x)
            counts[x] -= 1
    return result


# 11. Maximum sum contiguous subarray (Kadane's algorithm)
def max_subarray_sum(arr):
    if not arr:
        raise ValueError("Array cannot be empty")
    current = best = arr[0]
    for x in arr[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best


# 12. Longest substring without repeating characters
def longest_unique_substring(text):
    last_seen = {}
    start = best_start = best_length = 0
    for i, ch in enumerate(text):
        if ch in last_seen and last_seen[ch] >= start:
            start = last_seen[ch] + 1
        last_seen[ch] = i
        if i - start + 1 > best_length:
            best_start, best_length = start, i - start + 1
    return text[best_start:best_start + best_length]


# 13. Longest common prefix
def longest_common_prefix(words):
    if not words:
        return ""
    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


# 14. Group strings into anagram groups
def group_anagrams(words):
    groups = {}
    for word in words:
        key = tuple(sorted(word))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


# 15. Kth largest element (counting duplicates as separate elements)
def kth_largest(arr, k):
    if k < 1 or k > len(arr):
        raise ValueError("k is outside the array length")
    heap = []
    import heapq
    for x in arr:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


# 16. Balanced parentheses using a stack
def balanced_parentheses(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


# 17. All subarrays whose sum equals target
def subarrays_with_sum(arr, target):
    result = []
    for start in range(len(arr)):
        total = 0
        for end in range(start, len(arr)):
            total += arr[end]
            if total == target:
                result.append(arr[start:end + 1])
    return result


# 18. Merge overlapping intervals
def merge_intervals(intervals):
    if not intervals:
        return []
    intervals = sorted(intervals, key=lambda item: item[0])
    merged = [list(intervals[0])]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return [tuple(item) for item in merged]


# 19. Search in rotated sorted array; returns index or -1
def search_rotated(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        if arr[left] <= arr[mid]:
            if arr[left] <= target < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if arr[mid] < target <= arr[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1


# 20. Longest consecutive sequence
def longest_consecutive(arr):
    values = set(arr)
    best = 0
    for x in values:
        if x - 1 not in values:
            length = 1
            while x + length in values:
                length += 1
            best = max(best, length)
    return best


# 21. Trapped rainwater
def trapped_rainwater(height):
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0
    while left < right:
        if height[left] <= height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water


# 22. Median of two sorted arrays in O(log(min(m,n)))
def median_two_sorted(a, b):
    if len(a) > len(b):
        a, b = b, a
    m, n = len(a), len(b)
    if m + n == 0:
        raise ValueError("Both arrays are empty")
    low, high = 0, m
    half = (m + n + 1) // 2
    while low <= high:
        i = (low + high) // 2
        j = half - i
        a_left = float("-inf") if i == 0 else a[i - 1]
        a_right = float("inf") if i == m else a[i]
        b_left = float("-inf") if j == 0 else b[j - 1]
        b_right = float("inf") if j == n else b[j]
        if a_left <= b_right and b_left <= a_right:
            if (m + n) % 2:
                return float(max(a_left, b_left))
            return (max(a_left, b_left) + min(a_right, b_right)) / 2
        if a_left > b_right:
            high = i - 1
        else:
            low = i + 1


# 23. Maximum product contiguous subarray
def max_product_subarray(arr):
    if not arr:
        raise ValueError("Array cannot be empty")
    current_max = current_min = answer = arr[0]
    for x in arr[1:]:
        if x < 0:
            current_max, current_min = current_min, current_max
        current_max = max(x, current_max * x)
        current_min = min(x, current_min * x)
        answer = max(answer, current_max)
    return answer


# 24. Smallest missing positive integer, O(n) time and O(1) extra space
def first_missing_positive(arr):
    nums = arr[:]
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            correct_index = nums[i] - 1
            nums[i], nums[correct_index] = nums[correct_index], nums[i]
    for i, value in enumerate(nums):
        if value != i + 1:
            return i + 1
    return n + 1


# 25. Count subarrays whose sum equals K
def count_subarrays_sum_k(arr, k):
    prefix_count = {0: 1}
    total = answer = 0
    for x in arr:
        total += x
        answer += prefix_count.get(total - k, 0)
        prefix_count[total] = prefix_count.get(total, 0) + 1
    return answer


# 26. Longest increasing subsequence (returns one LIS)
def longest_increasing_subsequence(arr):
    import bisect
    tails, tail_indices, previous = [], [], [-1] * len(arr)
    for i, x in enumerate(arr):
        pos = bisect.bisect_left(tails, x)
        if pos == len(tails):
            tails.append(x)
            tail_indices.append(i)
        else:
            tails[pos] = x
            tail_indices[pos] = i
        if pos > 0:
            previous[i] = tail_indices[pos - 1]
    if not tails:
        return []
    index = tail_indices[-1]
    result = []
    while index != -1:
        result.append(arr[index])
        index = previous[index]
    return result[::-1]


# 27. Coin Change: minimum number of coins; returns -1 if impossible
def coin_change(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for value in range(1, amount + 1):
        for coin in coins:
            if coin > 0 and coin <= value:
                dp[value] = min(dp[value], dp[value - coin] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1


# 28. Word Break
def word_break(text, dictionary):
    words = set(dictionary)
    dp = [False] * (len(text) + 1)
    dp[0] = True
    for end in range(1, len(text) + 1):
        for start in range(end):
            if dp[start] and text[start:end] in words:
                dp[end] = True
                break
    return dp[-1]


# 29. Minimum jumps to reach last index; -1 if impossible
def min_jumps(arr):
    n = len(arr)
    if n <= 1:
        return 0
    jumps = current_end = farthest = 0
    for i in range(n - 1):
        if i > farthest:
            return -1
        farthest = max(farthest, i + arr[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
            if current_end >= n - 1:
                return jumps
            if current_end == i:
                return -1
    return -1


# 30. Maximum stock profit with multiple transactions
def max_stock_profit(prices):
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]
    return profit


# 31. LRU Cache: O(1) get and put using OrderedDict
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        if capacity < 0:
            raise ValueError("Capacity cannot be negative")
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if self.capacity == 0:
            return
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


# 32. Min Stack: O(1) operations
class MinStack:
    def __init__(self):
        self.stack = []
        self.minimums = []

    def push(self, value):
        self.stack.append(value)
        if not self.minimums or value <= self.minimums[-1]:
            self.minimums.append(value)

    def pop(self):
        if not self.stack:
            raise IndexError("Pop from empty stack")
        value = self.stack.pop()
        if value == self.minimums[-1]:
            self.minimums.pop()
        return value

    def top(self):
        if not self.stack:
            raise IndexError("Top of empty stack")
        return self.stack[-1]

    def getMin(self):
        if not self.minimums:
            raise IndexError("Minimum of empty stack")
        return self.minimums[-1]


# 33. Number of islands using DFS (1 = land, 0 = water)
def number_of_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = set()
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in visited:
                islands += 1
                stack = [(r, c)]
                visited.add((r, c))
                while stack:
                    x, y = stack.pop()
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if (0 <= nx < rows and 0 <= ny < cols
                                and grid[nx][ny] == 1 and (nx, ny) not in visited):
                            visited.add((nx, ny))
                            stack.append((nx, ny))
    return islands


# 34. Dijkstra shortest paths from source; graph = {node: [(neighbor, weight), ...]}
def dijkstra(graph, source):
    import heapq
    distances = {node: float("inf") for node in graph}
    distances[source] = 0
    heap = [(0, source)]
    while heap:
        distance, node = heapq.heappop(heap)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph.get(node, []):
            if weight < 0:
                raise ValueError("Dijkstra does not support negative weights")
            new_distance = distance + weight
            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                heapq.heappush(heap, (new_distance, neighbor))
    return distances


# 35. Detect cycle in directed and undirected graphs
def has_cycle_undirected(graph):
    visited = set()

    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False

    for node in graph:
        if node not in visited and dfs(node, None):
            return True
    return False


def has_cycle_directed(graph):
    # 0 = unvisited, 1 = currently visiting, 2 = completely processed
    state = {node: 0 for node in graph}

    def dfs(node):
        state[node] = 1
        for neighbor in graph.get(node, []):
            state.setdefault(neighbor, 0)
            if state[neighbor] == 1:
                return True
            if state[neighbor] == 0 and dfs(neighbor):
                return True
        state[node] = 2
        return False

    return any(state[node] == 0 and dfs(node) for node in list(state))


# 36. Topological sorting using Kahn's algorithm
def topological_sort(graph):
    from collections import deque
    indegree = {node: 0 for node in graph}
    for neighbors in graph.values():
        for neighbor in neighbors:
            indegree.setdefault(neighbor, 0)
            indegree[neighbor] += 1
    queue = deque(node for node, degree in indegree.items() if degree == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    if len(order) != len(indegree):
        raise ValueError("Graph contains a cycle; topological order is impossible")
    return order


# 37. N-Queens: returns all boards, with Q for queen and . for empty
def solve_n_queens(n):
    results = []
    board = [["."] * n for _ in range(n)]
    columns, diag1, diag2 = set(), set(), set()

    def backtrack(row):
        if row == n:
            results.append(["".join(line) for line in board])
            return
        for col in range(n):
            if col in columns or row - col in diag1 or row + col in diag2:
                continue
            columns.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            board[row][col] = "Q"
            backtrack(row + 1)
            board[row][col] = "."
            columns.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0)
    return results


# 38. Unique permutations of a string or list
def unique_permutations(items):
    from collections import Counter
    counts = Counter(items)
    result, path = [], []

    def backtrack():
        if len(path) == len(items):
            result.append(path.copy())
            return
        for item in counts:
            if counts[item] > 0:
                counts[item] -= 1
                path.append(item)
                backtrack()
                path.pop()
                counts[item] += 1

    backtrack()
    return ["".join(p) for p in result] if isinstance(items, str) else result


# 39. Serialize and deserialize a binary tree (level-order)
class TreeNode:
    def __init__(self, value=0, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


class Codec:
    def serialize(self, root):
        from collections import deque
        if not root:
            return "[]"
        result, queue = [], deque([root])
        while queue:
            node = queue.popleft()
            if node is None:
                result.append("null")
            else:
                result.append(str(node.value))
                queue.append(node.left)
                queue.append(node.right)
        while result and result[-1] == "null":
            result.pop()
        return "[" + ",".join(result) + "]"

    def deserialize(self, data):
        from collections import deque
        data = data.strip()[1:-1].strip()
        if not data:
            return None
        values = [x.strip() for x in data.split(",")]
        if values[0] == "null":
            return None
        root = TreeNode(int(values[0]))
        queue, index = deque([root]), 1
        while queue and index < len(values):
            node = queue.popleft()
            if index < len(values) and values[index] != "null":
                node.left = TreeNode(int(values[index]))
                queue.append(node.left)
            index += 1
            if index < len(values) and values[index] != "null":
                node.right = TreeNode(int(values[index]))
                queue.append(node.right)
            index += 1
        return root


# 40. Lowest common ancestor in a binary tree (nodes identified by value)
def lowest_common_ancestor(root, p, q):
    if root is None or root.value == p or root.value == q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root
    return left or right


def show_examples():
    examples = [
        ("1. Second largest", second_largest([10, 5, 8, 10, 3])),
        ("2. Pairs with sum", pairs_with_sum([1, 2, 3, 4, 5], 6)),
        ("3. Move zeros", move_zeros([0, 1, 0, 3, 12])),
        ("4. Missing number", missing_number([1, 2, 4, 5], 5)),
        ("5. Duplicates", find_duplicates([1, 2, 3, 2, 4, 1])),
        ("6. First non-repeating", first_non_repeating("swiss")),
        ("7. Anagrams", are_anagrams("listen", "silent")),
        ("8. Merge sorted arrays", merge_sorted([1, 3, 5], [2, 4, 6])),
        ("9. Rotate right", rotate_right([1, 2, 3, 4, 5], 2)),
        ("10. Intersection with duplicates", intersection_with_duplicates([1, 2, 2, 3], [2, 2, 4])),
        ("11. Maximum subarray sum", max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4])),
        ("12. Longest unique substring", longest_unique_substring("abcabcbb")),
        ("13. Common prefix", longest_common_prefix(["flower", "flow", "flight"])),
        ("14. Anagram groups", group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])),
        ("15. Kth largest", kth_largest([3, 2, 1, 5, 6, 4], 2)),
        ("16. Balanced parentheses", balanced_parentheses("{[()]}")),
        ("17. Subarrays with sum", subarrays_with_sum([1, 2, 3, 2], 5)),
        ("18. Merge intervals", merge_intervals([(1, 3), (2, 6), (8, 10)])),
        ("19. Search rotated array", search_rotated([4, 5, 6, 7, 0, 1, 2], 0)),
        ("20. Longest consecutive", longest_consecutive([100, 4, 200, 1, 3, 2])),
        ("21. Trapped rainwater", trapped_rainwater([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1])),
        ("22. Median of sorted arrays", median_two_sorted([1, 3], [2])),
        ("23. Maximum product subarray", max_product_subarray([2, 3, -2, 4])),
        ("24. First missing positive", first_missing_positive([3, 4, -1, 1])),
        ("25. Count subarrays sum K", count_subarrays_sum_k([1, 1, 1], 2)),
        ("26. Longest increasing subsequence", longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18])),
        ("27. Coin change", coin_change([1, 2, 5], 11)),
        ("28. Word break", word_break("leetcode", ["leet", "code"])),
        ("29. Minimum jumps", min_jumps([2, 3, 1, 1, 4])),
        ("30. Stock profit", max_stock_profit([7, 1, 5, 3, 6, 4])),
        ("31. LRU cache", "See LRUCache class"),
        ("32. Min stack", "See MinStack class"),
        ("33. Number of islands", number_of_islands([[1, 1, 0], [0, 1, 0], [1, 0, 1]])),
        ("34. Dijkstra", dijkstra({"A": [("B", 4), ("C", 1)], "B": [("D", 1)], "C": [("B", 2), ("D", 5)], "D": []}, "A")),
        ("35. Graph cycle detection", has_cycle_directed({"A": ["B"], "B": ["C"], "C": ["A"]})),
        ("36. Topological sort", topological_sort({"A": ["C"], "B": ["C"], "C": ["D"], "D": []})),
        ("37. N-Queens (number of solutions)", len(solve_n_queens(4))),
        ("38. Unique permutations", unique_permutations("aab")),
        ("39. Tree codec", "See Codec and TreeNode classes"),
        ("40. Lowest common ancestor", "See lowest_common_ancestor function"),
    ]
    for title, output in examples:
        print(f"{title}: {output}")


if __name__ == "__main__":
    show_examples()
