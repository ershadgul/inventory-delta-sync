import time
from collections import defaultdict

class DebounceBuffer:
    def __init__(self, window_sec: int):
        self.window = window_sec
        self.buffer = {}
        self.last_seen = defaultdict(float)

    def add_event(self, sku: str, event: dict):
        self.buffer[sku] = event
        self.last_seen[sku] = time.time()

    def flush_ready(self):
        now = time.time()
        ready = []

        for sku in list(self.buffer.keys()):
            if now - self.last_seen[sku] >= self.window:
                ready.append(self.buffer.pop(sku))
                self.last_seen.pop(sku)

        return ready