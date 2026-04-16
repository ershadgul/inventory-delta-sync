
from app.main import Engine

import time

from simulation.sku_event_generator import SKUEventGenerator
from simulation.traffic_simulator import TrafficSimulator
from utils.metrics import Metrics

engine = Engine()
generator = SKUEventGenerator()
sim = TrafficSimulator(generator)

stream = sim.stream(rate_per_sec=200)

start = time.time()
while time.time() - start < 20:
    event = next(stream)
    engine.process_event(event)
    engine.tick()

print("Updates received:", Metrics.updates_received)
print("Updates published:", Metrics.updates_published)