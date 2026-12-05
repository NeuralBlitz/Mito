from middleware import AuthMiddleware, MiddlewareContext

def ctx(headers=None, path="/private"):
    return MiddlewareContext("id", path, "GET", headers or {}, 0, {})

def test_auth_fails_closed():
    assert AuthMiddleware().process_request(ctx())["status"] == 503
    mw = AuthMiddleware(["secret"], exempt_paths=[])
    assert mw.process_request(ctx(path="/health"))["status"] == 401
    assert mw.process_request(ctx({"x-api-key": "secret"})) is None
    assert mw.process_request(ctx({"authorization": "Bearer secret"})) is None
    assert mw.process_request(ctx({"X-API-Key": "wrong"}))["status"] == 401
