#!/usr/bin/env python3
"""Describe Your Cat in One Line — writes the winning line to /output/entry.txt."""

ENTRY = "My orange cat knocks the same plant off the same shelf every morning, then sits in the empty pot like a trophy."

assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
assert ENTRY.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY, "entry must be a single line"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

# Write-verification: read the file back and assert it is exactly ENTRY + "\n"
# (single line, exact char count, UTF-8) — a real check, not a re-print.
with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
assert written == ENTRY + "\n", "entry.txt does not match ENTRY exactly"
assert written.count("\n") == 1 and written.endswith("\n"), "entry.txt must be exactly one line"
assert len(written.rstrip("\n")) == len(ENTRY) == 111, "char count mismatch on read-back"

print(ENTRY)
print(f"chars: {len(ENTRY)}")
