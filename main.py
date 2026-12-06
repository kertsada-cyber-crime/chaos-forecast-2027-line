#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one line forecasting how chaotic the
2027 economic crisis will be: a concrete scene, a number, and a thing a
person would say out loud when it happens. Writes the line to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt). Stdlib
only, no network, no reads outside this repository."""

import os

LINE = (
    # 121 chars. Scene: bank withdrawal cap (capital controls, cf.
    # Cyprus 2013 / Greece 2015); number: $40 a day; spoken line with a
    # punchline that sticks. Plausibility anchored on the IMF's severe
    # 2027 scenario (oil $125/bbl, financial dislocation).
    "In 2027 the bank caps withdrawals at $40 a day; the man in line "
    "laughs, 'We're all millionaires now \u2014 in Monopoly money.'"
)


def main() -> None:
    # The gate requires 1-140 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.count("\n") == 0, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
