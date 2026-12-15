"""One Spreadsheet Formula That Saves an Hour entry for make.fun.

A deduplicated comma list from a flag column, in a single paste.
"""
import os

ENTRY = """FORMULA (Google Sheets, paste in C2):
=TEXTJOIN(", ",TRUE,UNIQUE(FILTER(A2:A100,B2:B100="yes")))
WHEN: You need a clean comma list of names flagged "yes" — no more scanning, copying and deleting duplicates by hand for an hour.
EXAMPLE:
A (name) | B (invite?) -> C2 result
Ana | yes
Ben | no
Ana | yes
Cleo | yes
Result: Ana, Cleo
ERROR CHECKLIST:
- #N/A: no "yes" rows match; wrap in IFERROR(...,"none").
- Blank names in list: TRUE in TEXTJOIN already skips empties; check column A for spaces.
- "Yes" vs "yes": FILTER is case-insensitive for text equality in Sheets, but trailing spaces break it — TRIM column B.
- Wrong range: extend A2:A100/B2:B100 together, same size, or you get a mismatch error.
- Excel: UNIQUE/FILTER/TEXTJOIN need Microsoft 365; older Excel shows #NAME?."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 1000
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
