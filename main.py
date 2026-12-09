"""Write the Friday 5 PM hotfix commit line to /output/entry.txt.

Reads no network and no files outside this repository.
The output directory comes from MAKEFUN_OUTPUT_DIR, default /output.
"""

import os
from pathlib import Path

ENTRY = "fix: Friday 5pm deploy broke checkout; reverted, checkout restored"


def main() -> None:
    assert 1 <= len(ENTRY) <= 100, "entry must be 1..100 characters"
    assert ENTRY == ENTRY.strip(), "no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "single line only"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
