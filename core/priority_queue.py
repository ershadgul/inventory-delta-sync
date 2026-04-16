import heapq
import time

class PriorityQueue:
    def __init__(self):
        self.heap = []

    def push(self, event):
        priority = -event["sales_velocity"]
        heapq.heappush(self.heap, (priority, time.time(), event))

    def pop_many(self, n):
        items = []
        while self.heap and len(items) < n:
            items.append(heapq.heappop(self.heap)[2])
        return items

    def size(self):
        return len(self.heap)