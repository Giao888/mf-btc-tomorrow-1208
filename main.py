"""BTC call for tomorrow (Dec 8, 2026).

Writes the call to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Anchored to the real market on Dec 7, 2026: BTC ~$47,000 after rebounding
from a weekend low near $40,900, with AI firms publicly easing fears that
AI advances could crack current encryption — the catalyst behind the
short-covering rebound. Committed direction, one catalyst, exact
invalidation: a daily close below $44,000 kills the call.
"""
import os

ENTRY = (
    "Tomorrow BTC pushes higher toward $50,000 from ~$47,000, as AI firms "
    "easing quantum-encryption fears keeps the short-covering rebound from "
    "the weekend's $40,900 low running. The call dies on a daily close "
    "below $44,000, which would confirm the bounce failed and sellers "
    "retook control."
)


def main() -> None:
    # Gate: the call must be 1-400 characters of non-whitespace text,
    # in one or two sentences.
    assert 1 <= len(ENTRY) <= 400, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") <= 2, "entry must be at most two sentences"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
