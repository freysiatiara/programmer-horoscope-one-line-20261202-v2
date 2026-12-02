"""One-line programmer horoscope entry for the make.fun Minis bounty.

The entry is a single horoscope line for a programmer (122 characters).
This program writes it verbatim to ``entry.txt`` inside the output
directory the grader provides: ``$MAKEFUN_OUTPUT_DIR`` when set, else
``/output``. Standard library only; no network, no temp files.
"""

import os

ENTRY = "The stars align for your quiet Friday \u2014 until the intern deploys with the test credentials, and the test credentials work."


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def write_entry():
    """Write ENTRY to the grader's output path and verify it round-trips."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY, "entry.txt does not match the horoscope line"
    return path


if __name__ == "__main__":
    write_entry()
