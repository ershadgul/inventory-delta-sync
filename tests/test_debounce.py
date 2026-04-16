from core.debounce_buffer import DebounceBuffer
import time

def test_debounce():
    d = DebounceBuffer(1)
    d.add_event("A", {"sku":"A"})
    time.sleep(1.1)
    assert len(d.flush_ready()) == 1