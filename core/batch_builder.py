class BatchBuilder:
    def __init__(self, batch_size: int):
        self.batch_size = batch_size

    def build(self, queue):
        batches = []
        while queue.size() >= self.batch_size:
            batches.append(queue.pop_many(self.batch_size))
        return batches