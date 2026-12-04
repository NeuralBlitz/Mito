from middleware import CORSMiddleware, MiddlewareContext

def test_cors_origin():
    ctx = MiddlewareContext("id", "/", "OPTIONS", {"origin": "https://a.example", "access-control-request-method": "GET"}, 0, {})
    assert CORSMiddleware().process_request(ctx)["status"] == 403
    mw = CORSMiddleware(["https://a.example", "https://b.example"])
    assert mw.process_request(ctx)["headers"]["Access-Control-Allow-Origin"] == "https://a.example"
    ctx.headers["origin"] = "https://evil.example"
    assert mw.process_request(ctx)["status"] == 403
    assert "Access-Control-Allow-Origin" not in mw.process_response(ctx, {})["headers"]
