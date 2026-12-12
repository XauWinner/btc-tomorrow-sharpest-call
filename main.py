"""BTC Tomorrow: one exact Dec 13 close call, one catalyst, <=160 chars."""
import os
import sys

ENTRY = (
    "BTC/USD closes Dec 13 at $48,240: Friday's reported $145.8M spot-ETF "
    "inflow forces shorts to cover through $47,857 resistance, clear of "
    "the $46,000 floor."
)
MAX_CHARS = 160


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    return text


def main():
    text = validate(ENTRY)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    if len(sys.argv) > 1:  # guard probe: validate argv text, write nothing
        validate(sys.argv[1])
        print(f"ok: {len(sys.argv[1])} chars")
    else:
        main()
