#!/usr/bin/env python3
"""Appends one draw to draws.csv and validates the result.

    python3 scripts/add_draw.py 1255 2026-12-19 3 11 17 25 38 44 9 [총판매금액]

Numbers may be typed in any order; they are written sorted. The file is only
changed when the new row passes every rule in validate.py.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate import check, read  # noqa: E402

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "draws.csv")


def main(argv):
    if len(argv) not in (9, 10):
        print(__doc__, file=sys.stderr)
        return 2
    rnd, date, *rest = argv
    nums = sorted(int(x) for x in rest[:6])
    row = [rnd, date, *map(str, nums), rest[6], (rest[7] if len(rest) > 7 else "").replace(",", "")]
    rows = read(PATH) + [row]
    errors = check(rows)
    for e in errors:
        print("✗ " + e, file=sys.stderr)
    if errors:
        print("draws.csv를 바꾸지 않았습니다.", file=sys.stderr)
        return 1
    with open(PATH, "a", encoding="utf-8", newline="") as f:
        f.write(",".join(row) + "\n")
    print(f"✓ 추가: {','.join(row)}")
    print("확인 후: git commit -am '제 {0}회' && git push".format(rnd))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
