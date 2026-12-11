"""The Funniest One-Line Excuse for Being Late.

Writes a single one-line excuse (1 to 120 characters) to
/output/entry.txt. Standard library only, deterministic: the same
excuse is written on every run.
"""

import hashlib
import os

ENTRY = (
    "Sorry I'm late; my alarm and I negotiated, and it accepted "
    "two snoozes and my dignity as payment."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 120


def validate_entry(text):
    """Check the entry against the competition gate.

    The gate requires UTF-8 text of 1 to 120 characters, on one
    line, not only white space. Raises ValueError on any violation.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d to %d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def output_path():
    """Entry destination: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return OUTPUT_PATH


def main():
    validate_entry(ENTRY)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read back and verify byte-exactly: no trailing newline may
    # sneak in, and the digest must match the intended entry.
    with open(path, "rb") as handle:
        raw = handle.read()
    intended = ENTRY.encode("utf-8")
    if raw != intended:
        raise SystemExit("read-back mismatch: written bytes differ from entry")
    if hashlib.sha256(raw).hexdigest() != hashlib.sha256(intended).hexdigest():
        raise SystemExit("read-back digest mismatch")
    print("wrote %d characters to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
