import time

from utils.metrics import Metrics

class TrafficSimulator:
    def __init__(self, generator):
        self.generator = generator

    def stream(self, rate_per_sec=50):
        while True:
            Metrics.updates_received += 1
            yield self.generator.generate()
            time.sleep(1 / rate_per_sec)