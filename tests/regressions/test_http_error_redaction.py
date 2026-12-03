import pytest
from httpclient import Response

def test_response_error_redaction():
    response = Response(500, {}, None, "private credential", 0, "https://example.com", False)
    with pytest.raises(RuntimeError) as error:
        response.raise_for_status()
    assert str(error.value) == "HTTP 500"
