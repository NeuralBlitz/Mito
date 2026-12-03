import pytest
from vectorstores import VectorDocument

def test_cosine_extremes():
    for scale in (1e300, 1e-300):
        doc = VectorDocument("x", "", [scale, scale])
        assert doc.cosine_similarity([scale, scale]) == pytest.approx(1)
        assert doc.cosine_similarity([-scale, -scale]) == pytest.approx(-1)
        assert doc.cosine_similarity([scale, -scale]) == pytest.approx(0)
    with pytest.raises(ValueError):
        VectorDocument("x", "", [float("inf")]).cosine_similarity([1])
