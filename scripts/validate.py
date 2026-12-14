#!/usr/bin/env python3
"""Checks draws.csv before it is published.

    python3 scripts/validate.py draws.csv                     # file rules only
    python3 scripts/validate.py draws.csv --base old.csv      # also: only new rounds appended

Rules match the app's on-device validator, but stricter: the feed is typed by
hand, so anything unusual is an error, not a warning. No third-party packages.
"""

import argparse
import csv
import datetime as dt
import sys

HEADER = ["round", "draw_date", "n1", "n2", "n3", "n4", "n5", "n6", "bonus", "total_sales_krw"]


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        text = f.read()
    if text.startswith("﻿"):
        raise SystemExit(f"{path}: UTF-8 BOM 없이 저장해 주세요")
    return list(csv.reader(text.splitlines()))


def check(rows):
    errors = []
    if not rows or rows[0] != HEADER:
        return [f"1행: 헤더는 정확히 {','.join(HEADER)} 이어야 합니다"]
    prev_date = None
    for i, row in enumerate(rows[1:], start=2):
        where = f"{i}행"
        if len(row) != len(HEADER):
            errors.append(f"{where}: 열이 {len(row)}개입니다 (10개여야 함)")
            continue
        try:
            rnd = int(row[0])
            nums = [int(x) for x in row[2:8]]
            bonus = int(row[8])
            date = dt.date.fromisoformat(row[1])
        except ValueError as e:
            errors.append(f"{where}: 숫자나 날짜(YYYY-MM-DD)를 읽을 수 없습니다 ({e})")
            continue
        where = f"{i}행(제 {rnd}회)"
        if rnd != i - 1:
            errors.append(f"{where}: 회차가 {i - 1}이어야 합니다 (빠지거나 중복된 회차)")
        if len(set(nums)) != 6 or not all(1 <= n <= 45 for n in nums):
            errors.append(f"{where}: 번호는 1~45 사이 서로 다른 6개여야 합니다: {nums}")
        elif nums != sorted(nums):
            errors.append(f"{where}: 번호를 오름차순으로 적어 주세요: {nums}")
        if not 1 <= bonus <= 45 or bonus in nums:
            errors.append(f"{where}: 보너스 {bonus}가 범위 밖이거나 본번호와 겹칩니다")
        if date.weekday() != 5:
            errors.append(f"{where}: {date}는 토요일이 아닙니다")
        if prev_date is not None and (date - prev_date).days != 7:
            errors.append(f"{where}: 이전 회차({prev_date})와 7일 차이가 아닙니다")
        if row[9].strip() and not row[9].strip().isdigit():
            errors.append(f"{where}: total_sales_krw는 쉼표 없는 숫자이거나 비워 둡니다")
        prev_date = date
    return errors


def check_append_only(base, new):
    if len(new) < len(base):
        return [f"기존 {len(base) - 1}개 회차 중 일부가 지워졌습니다"]
    return [
        f"{i}행(제 {old[0]}회): 이미 공개한 회차가 바뀌었습니다 {old} → {cur}"
        for i, (old, cur) in enumerate(zip(base, new), start=1)
        if old != cur
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--base", help="직전에 공개한 파일. 기존 회차가 바뀌면 실패")
    a = ap.parse_args()
    rows = read(a.file)
    errors = check(rows)
    if a.base:
        errors += check_append_only(read(a.base), rows)
    for e in errors:
        print("✗ " + e, file=sys.stderr)
    if errors:
        return 1
    last = rows[-1]
    print(f"✓ {len(rows) - 1}개 회차, 최신 제 {last[0]}회 ({last[1]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
