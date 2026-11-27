#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short thank-you text to /output/entry.txt. Standard library
only, no network, deterministic: the same bytes on every run.
"""

import os

TEXT = (
    "Somewhere past midnight, between one entry and the next, you are still "
    "reading \u2014 so here is a small room instead of another argument: a "
    "window left open, rain on the sill, a kettle just boiled and poured "
    "for two. Nothing here needs your verdict. Sit a minute. The rain will "
    "keep its own pace, the tea will cool at its own pace, and thank you "
    "for staying long enough to notice. When you turn the page, the room "
    "will still be here: warm, waiting, glad you stopped by."
)


def main() -> None:
    # The gate allows 1 to 1000 Unicode code points, not only whitespace.
    if not (1 <= len(TEXT) <= 1000) or not TEXT.strip():
        raise ValueError("entry text outside the 1-1000 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(f"wrote {path} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
