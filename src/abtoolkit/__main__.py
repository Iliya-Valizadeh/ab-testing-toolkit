import pathlib

from .sim import report

out = pathlib.Path(__file__).resolve().parents[2] / "reports" / "results.md"
out.write_text(report(), encoding="utf-8")
print(out.read_text(encoding="utf-8"))
