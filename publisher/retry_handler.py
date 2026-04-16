import random
import time

class RetryHandler:
    def run(self, fn, payload, max_retry):
        for attempt in range(max_retry):
            if fn(payload):
                return True
            time.sleep(0.5)
        return False