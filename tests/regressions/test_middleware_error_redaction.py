from middleware import MiddlewareStack, MiddlewareContext

def test_error_redaction():
    ctx = MiddlewareContext("req", "/", "GET", {}, 0, {})
    result = MiddlewareStack().process_error(ctx, RuntimeError("private credential"))
    assert result == {"status": 500, "body": {"error": "Internal server error", "request_id": "req"}}
