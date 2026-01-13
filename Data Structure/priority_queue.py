# Priority Queue
# Each element has an associated priority. The queue maintans a sorted order.
import heapq

heap = []
heapq.heappush(heap, 10)
heapq.heappush(heap, 20)

print(heapq.heappop(heap))

# Python has only min heap.
# You must simulate max heap.

pq = []
heapq.heappush(pq, -5)
heapq.heappush(pq, -1)
heapq.heappush(pq, -3)

print(-heapq.heappop(pq))

# Conversion
arr = [4, 1, 7, 3, 8, 5]
heapq.heapify(arr)

# | Function       | Time       |
# | -------------- | ---------- |
# | `heappush()`   | O(log n)   |
# | `heappop()`    | O(log n)   |
# | `heapify()`    | O(n)       |
# | `nsmallest(k)` | O(n log k) |
# | `nlargest(k)`  | O(n log k) |

import heapq
nums = [7, 2, 9, 1, 5]
print(heapq.nsmallest(3, nums))