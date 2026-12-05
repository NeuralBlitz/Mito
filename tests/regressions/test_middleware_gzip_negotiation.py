import gzip
from middleware import CompressionMiddleware, MiddlewareContext

def test_gzip_negotiation():
    mw = CompressionMiddleware(min_size=1)
    for accepted in ("", "gzip;q=0", "gzip;q=bogus"):
        ctx = MiddlewareContext("x", "/", "GET", {"accept-encoding": accepted}, 0, {})
        result = mw.process_response(ctx, {"body": "hello", "headers": {}})
        assert result["body"] == "hello"
        assert "Content-Encoding" not in result["headers"]
    ctx = MiddlewareContext("x", "/", "GET", {"Accept-Encoding": "gzip"}, 0, {})
    result = mw.process_response(ctx, {"body": "héllo", "headers": {"content-length": "6"}})
    assert gzip.decompress(result["body"]).decode() == "héllo"
    assert result["headers"]["Content-Length"] == str(len(result["body"]))
    assert result["headers"]["Vary"] == "Accept-Encoding"
