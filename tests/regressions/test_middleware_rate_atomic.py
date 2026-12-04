from concurrent.futures import ThreadPoolExecutor
from middleware import RateLimitMiddleware, MiddlewareContext

def test_concurrent_admission():
    mw = RateLimitMiddleware(rate=3)
    ctx = MiddlewareContext("id", "/", "GET", {}, 0, {})
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda _: mw.process_request(ctx), range(40)))
    assert results.count(None) == 3
    assert all(r["status"] == 429 for r in results if r is not None)
