"""Write the Friday 5 PM hotfix commit line to /output/entry.txt.

Reads no network and no files outside this repository.
The output directory comes from MAKEFUN_OUTPUT_DIR, default /output.
The entry names what the Friday 5pm deploy broke and how it was fixed,
with no exclamation mark and no ticket noise.
"""

import os
from pathlib import Path

ENTRY = "fix: Friday 5pm deploy killed checkout; reverted, checkout back live"


def main() -> None:
    assert 1 <= len(ENTRY) <= 100, "entry must be 1..100 characters"
    assert ENTRY == ENTRY.strip(), "no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "single line only"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "!" not in ENTRY, "no exclamation mark"
    assert ENTRY.startswith("fix:"), "commit line must start with fix:"
    assert "Friday 5pm" in ENTRY, "entry must keep the Friday 5pm context"
    assert any(w in ENTRY for w in ("broke", "killed", "down")), "entry must say what broke"
    assert any(w in ENTRY for w in ("reverted", "fixed", "restored", "back live")), "entry must say it was fixed"
    assert "ticket" not in ENTRY.lower() and "#" not in ENTRY, "no ticket noise"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
