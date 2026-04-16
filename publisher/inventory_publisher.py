from utils.logger import log
from utils.metrics import Metrics


class InventoryPublisher:
    def publish(self, batch):
        log(f"Publishing batch of {len(batch)}")
        Metrics.updates_published += len(batch)
        return True