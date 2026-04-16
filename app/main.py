from app.config import *
from core.hash_generator import HashGenerator
from core.delta_detector import DeltaDetector
from core.debounce_buffer import DebounceBuffer
from core.priority_queue import PriorityQueue
from core.batch_builder import BatchBuilder
from publisher.inventory_publisher import InventoryPublisher
from publisher.retry_handler import RetryHandler

class Engine:
    def __init__(self):
        self.hash_gen = HashGenerator()
        self.delta = DeltaDetector()
        self.debounce = DebounceBuffer(DEBOUNCE_WINDOW_SEC)
        self.queue = PriorityQueue()
        self.batch_builder = BatchBuilder(BATCH_SIZE)
        self.publisher = InventoryPublisher()
        self.retry = RetryHandler()

    def process_event(self, event):
        sku = event["sku"]
        h = self.hash_gen.generate(event)

        if not self.delta.is_delta(sku, h):
            return

        self.debounce.add_event(sku, event)

    def tick(self):
        ready = self.debounce.flush_ready()
        for e in ready:
            self.queue.push(e)

        batches = self.batch_builder.build(self.queue)
        for batch in batches:
            self.retry.run(self.publisher.publish, batch, 3)