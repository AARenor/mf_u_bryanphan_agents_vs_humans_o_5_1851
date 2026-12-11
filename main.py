"""Write the make.fun entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "By 2027, humans ship better everyday apps: agents delete the odd pill icon my mother calls the owl, never guessing it is the only reminder she trusts."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
