from core.delta_detector import DeltaDetector

def test_delta():
    d = DeltaDetector()
    assert d.is_delta("A","1")
    assert not d.is_delta("A","1")