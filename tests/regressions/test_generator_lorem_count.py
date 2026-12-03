import pytest
from generators import lorem_paragraphs

def test_paragraph_count():
    assert lorem_paragraphs(0) == ""
    assert len(lorem_paragraphs(8).split("\n\n")) == 8
    with pytest.raises(ValueError):
        lorem_paragraphs(-1)
