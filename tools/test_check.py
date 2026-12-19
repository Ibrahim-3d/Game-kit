from pathlib import Path
from tempfile import TemporaryDirectory
from check import check

with TemporaryDirectory() as temp:
    root = Path(temp)
    (root / "a.md").write_text("ID: A\n## good\n[ok](#good)\n")
    if check(root):
        raise RuntimeError("valid fixture failed")
    (root / "b.md").write_text("ID: A\n## x\n## x\n[bad](a.md#gone) [missing](gone.md)\n")
    errors = check(root)
    for kind in ("duplicate ID", "duplicate anchor", "missing anchor", "broken link"):
        if sum(kind in e for e in errors) != 1:
            raise RuntimeError(kind)
    print("PASS all four intentional defects detected")
