#!/usr/bin/env python3
"""Write the quick-fix status line to entry.txt in the output directory.

The output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
Standard library only.
"""

import os
import tempfile

# Final line, chosen from the candidates in IDEA.md.
LINE = (
    "Update: the quick fix is done. It took a rewrite of the module, its "
    "three dependents, and my definition of 'quick'. The bug is gone, "
    "along with the feature it lived in. Shipping three days early by "
    "the schedule I invented on day two."
)

MAX_CHARS = 280


def validate(line: str) -> None:
    """Gate mirror: one non-blank line, within the character cap."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry line must be 1-{MAX_CHARS} characters")


def main() -> None:
    validate(LINE)
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(LINE + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
