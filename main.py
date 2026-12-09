#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof — make.fun entry.

The contest asks for the funniest proof that you are not a robot:
one line in the voice of someone failing a CAPTCHA in the most
human way possible. This entry proves its humanity the only way
that really works — by being terrible at the things robots are
good at: it types its own password wrong four times before noon,
cries at a dog food commercial, and loses a six-minute argument
with a checkbox that keeps unchecking itself. A robot would have
passed on the first try; a human argues with the checkbox, loses,
and then tells you about it. No robot is this bad at its job, and
that is exactly the point.

The house pattern for text-micro entries caps the sealed scorer's
input at 1 to 600 characters of UTF-8 text on a single line, so
the assert below enforces that gate before any file is written.
The entry is 201 characters: no newline, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: the not-a-robot proof — 201 characters, inside the 1-600
# gate, one line.
ENTRY = (
    "I typed my own password wrong four times this morning, cried "
    "at a dog food commercial, and just spent six minutes arguing "
    "with a checkbox that keeps unchecking itself — no robot is "
    "this bad at its job."
)


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, outside the 1-600 gate"
    assert ENTRY.strip(), "entry is only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert not ENTRY.endswith("\n"), "entry must not end with a newline"
    # The joke only lands if all three human failures survive an
    # edit: refuse to ship a proof that lost one of them.
    for beat in ("password wrong", "dog food commercial", "checkbox"):
        assert beat in ENTRY, f"entry lost its {beat} beat"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
