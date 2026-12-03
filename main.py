#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence one-star review of planet Earth, as filed by
a disappointed alien tourist, to /output/entry.txt.

Deterministic: the text is a fixed literal, so every run writes the exact
same bytes.
"""

import os

TEXT = (
    "The complimentary airport shuttle \u2014 a metal box the locals call "
    "a car \u2014 spent three hours not moving on a road they proudly call "
    "a highway, and nobody apologised. "
    "One star; the planet's main attraction appears to be sitting still."
)


def _check_gate(text: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse."""
    if not 1 <= len(text) <= 250:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-250")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) > 2:
        raise ValueError(f"entry has {len(sentences)} sentences, gate allows 2")


def main() -> None:
    _check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
