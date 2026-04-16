class DeltaDetector:
    def __init__(self):
        self.last_hash = {}

    def is_delta(self, sku: str, new_hash: str) -> bool:
        old = self.last_hash.get(sku)
        if old == new_hash:
            return False
        self.last_hash[sku] = new_hash
        return True