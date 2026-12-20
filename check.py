"""Offline regression check. Run from this project directory."""
import json, subprocess, sys
from pathlib import Path
import run


def data(name):
    return json.loads(Path(name).read_text())


from contextlib import redirect_stdout
from io import StringIO
rows = data("scores.json")["cases"]
assert len(rows) == 10
out = StringIO()
with redirect_stdout(out):
    run.decide(rows, [row["risk"] for row in rows], 4)
print(out.getvalue())
assert "Cover 4 zones" in out.getvalue()
print("Regression check passed")
