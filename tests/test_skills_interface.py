import inspect

def test_trend_fetcher_signature():
    sig = inspect.signature(fetch_trends)
    assert "source" in sig.parameters
    assert "timeframe_hours" in sig.parameters
