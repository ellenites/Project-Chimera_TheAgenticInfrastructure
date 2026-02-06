import pytest

def test_trend_relevance_logic():
    # This simulates a 'Worker' trying to fetch a trend
    # It will fail because the 'src' folder doesn't exist yet
    from src.perception import TrendSpotter
    spotter = TrendSpotter()
    result = spotter.analyze("news://ethiopia/fashion")
    assert result['relevance_score'] > 0.7