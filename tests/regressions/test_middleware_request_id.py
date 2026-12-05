import uuid
from middleware import RequestIDMiddleware, MiddlewareContext

def test_request_id():
    mw = RequestIDMiddleware()
    ctx = MiddlewareContext("old", "/", "GET", {"x-request-id": "safe-id"}, 0, {})
    mw.process_request(ctx)
    assert mw.process_response(ctx, {})["headers"]["X-Request-ID"] == "safe-id"
    ctx.headers = {"X-Request-ID": "bad\r\nheader"}
    mw.process_request(ctx)
    assert str(uuid.UUID(ctx.request_id)) == ctx.request_id
