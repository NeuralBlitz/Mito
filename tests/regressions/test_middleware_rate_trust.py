from middleware import RateLimitMiddleware, MiddlewareContext

def test_untrusted_forwarded_header():
    mw = RateLimitMiddleware(rate=1)
    first = MiddlewareContext("id", "/", "GET", {"X-Forwarded-For": "1.2.3.4"}, 0, {"client_ip": "trusted"})
    second = MiddlewareContext("id", "/", "GET", {"X-Forwarded-For": "5.6.7.8"}, 0, {"client_ip": "trusted"})
    assert mw.process_request(first) is None
    assert mw.process_request(second)["status"] == 429
