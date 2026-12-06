"""One Line, 2027: The Bold Bitcoin and AI Call — entry writer.

Writes a single bold, checkable 2027 prediction about Bitcoin and AI
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

ENTRY = (
    "By June 2027, autonomous AI agents will hold 100,000 BTC in their own "
    "wallets, and the first one will pay its own server bill in Bitcoin "
    "without a human touching the keys."
)  # 171 chars: bold, falsifiable, concrete (100,000 BTC, June 2027), one line.


def main():
    # Gate: 1-180 characters, a single non-blank line.
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside 1-180"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Round-trip check: what was written is exactly the gated entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    assert len(written) == 171, f"expected 171 chars, got {len(written)}"


if __name__ == "__main__":
    main()
