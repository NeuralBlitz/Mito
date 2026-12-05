import csv
import io
from serializers import to_tsv

def test_tsv_cells():
    rows = [{"a": "x,y", "b": "x\ty"}, {"c": "line\nbreak"}]
    parsed = list(csv.DictReader(io.StringIO(to_tsv(rows)), delimiter="\t"))
    assert parsed == [{"a": "x,y", "b": "x\ty", "c": ""}, {"a": "", "b": "", "c": "line\nbreak"}]
