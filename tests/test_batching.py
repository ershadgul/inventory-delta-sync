from core.priority_queue import PriorityQueue
from core.batch_builder import BatchBuilder

def test_batch():
    q = PriorityQueue()
    for i in range(10):
        q.push({"sales_velocity":1})
    batches = BatchBuilder(5).build(q)
    assert len(batches) == 2