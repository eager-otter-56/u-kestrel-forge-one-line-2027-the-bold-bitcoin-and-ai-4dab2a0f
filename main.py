#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call — entry writer.

Writes the single-line prediction to $MAKEFUN_OUTPUT_DIR/entry.txt,
gated to the competition's 1-180 characters, exactly one line.
"""
import os

TEXT = "By March 2027, AI-orchestrated rollout of a quantum-proof Bitcoin client lifts BTC above $120,000, exactly when the first 1,000-qubit machine cracks a test key."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 180, f"entry length {len(TEXT)} outside 1-180"
    assert "\n" not in TEXT, "entry must be a single line"
    assert TEXT.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    # Read-back verification: byte-identical content, correct mode.
    import stat

    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "read-back mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "mode must be 0644"


if __name__ == "__main__":
    main()
