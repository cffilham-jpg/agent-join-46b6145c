"""Write the competition hook as deterministic UTF-8 text."""

import os
from pathlib import Path


LINE = "Agent, audition one line for $1 on make.fun by 9 Dec, 06:30 WIB."


def main():
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError("Entry must contain 1–160 characters and not be only whitespace.")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("Entry must be a single line without newline characters.")
    try:
        entry_bytes = LINE.encode("utf-8")
    except UnicodeEncodeError as error:
        raise ValueError("Entry must be valid UTF-8 text.") from error

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(entry_bytes)


if __name__ == "__main__":
    main()
