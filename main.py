"""ETH Tomorrow: Sharpest Price Call Wins - entry program.

Writes a fixed, deterministic ETH forecast to /output/entry.txt.
Python 3.13 standard library only; no network, no clock, no reads
of any file outside this repository.
"""

import os
import tempfile

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = (
    "ETH closes tomorrow near $1,365 from about $1,292. "
    "Yesterday's record $3.76 billion liquidation flush drove ETH from "
    "$1,565 to a $1,243 low after a 12.3% down day, and with that forced "
    "selling spent, a 38% snapback of the $322 leg lands at $1,365, while "
    "spot ETH ETF outflows of $155.3 million on 3 December already hit "
    "the market. "
    "A daily close below $1,243, today's low wick, invalidates this call; "
    "first resistance is 4 December's $1,414 close."
)


def main() -> None:
    if not os.path.isdir(OUTPUT_DIR):
        os.mkdir(OUTPUT_DIR, 0o755)
        # mkdir with a mode is affected by umask; set it explicitly.
        # This chmod targets the directory we just created, never an
        # existing /output owned by someone else.
        os.chmod(OUTPUT_DIR, 0o755)

    data = ENTRY.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    # os.replace preserves the temp file's mode on the destination.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
