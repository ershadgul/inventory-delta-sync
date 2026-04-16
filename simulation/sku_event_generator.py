import random

class SKUEventGenerator:
    def __init__(self, sku_count=100):
        self.skus = [f"SKU{i}" for i in range(sku_count)]

    def generate(self):
        sku = random.choice(self.skus)
        return {
            "sku": sku,
            "qty": random.randint(0, 100),
            "price": random.randint(10, 500),
            "sales_velocity": random.random() * 10
        }