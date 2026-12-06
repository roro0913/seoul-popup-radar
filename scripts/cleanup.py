#!/usr/bin/env python3
"""popups.json에서 종료일이 지난 팝업을 지운다.

GitHub Actions가 매일 KST 자정 직후(UTC 15:10) 실행한다.
사용법:
    python3 scripts/cleanup.py            # 실제로 파일을 고친다
    python3 scripts/cleanup.py --dry-run  # 지울 목록만 보여 준다
    python3 scripts/cleanup.py --today 2026-12-10   # 기준일 지정 (테스트용)
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

KST = ZoneInfo("Asia/Seoul")
ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "popups.json"


def kst_today() -> date:
    return datetime.now(KST).date()


def parse_day(value: str) -> date | None:
    try:
        return date.fromisoformat(str(value))
    except (TypeError, ValueError):
        return None


def main() -> int:
    ap = argparse.ArgumentParser(description="만료된 팝업을 popups.json에서 제거")
    ap.add_argument("--file", default=str(DATA_PATH), help="popups.json 경로")
    ap.add_argument("--today", default=None, help="기준일 YYYY-MM-DD (기본: Asia/Seoul 오늘)")
    ap.add_argument("--dry-run", action="store_true", help="파일을 저장하지 않고 결과만 출력")
    args = ap.parse_args()

    path = Path(args.file)
    if not path.exists():
        print(f"[cleanup] 파일이 없습니다: {path}", file=sys.stderr)
        return 1

    today = parse_day(args.today) if args.today else kst_today()
    if today is None:
        print(f"[cleanup] --today 값이 올바르지 않습니다: {args.today}", file=sys.stderr)
        return 2

    with path.open("r", encoding="utf-8") as fp:
        doc = json.load(fp)

    popups = doc.get("popups") or []
    kept: list[dict] = []
    removed: list[dict] = []
    invalid: list[dict] = []

    for item in popups:
        end = parse_day(item.get("end_date"))
        if end is None:
            # 날짜가 깨진 항목은 지우지 않고 남겨서 사람이 확인하게 한다.
            invalid.append(item)
            kept.append(item)
            continue
        if end < today:
            removed.append(item)
        else:
            kept.append(item)

    print(f"[cleanup] 기준일 {today.isoformat()} (Asia/Seoul) · 전체 {len(popups)}건")
    for item in removed:
        print(f"  - 삭제: {item.get('end_date')} | {item.get('title')} ({item.get('area')})")
    for item in invalid:
        print(f"  ! end_date 확인 필요: {item.get('id')} -> {item.get('end_date')!r}", file=sys.stderr)

    if not removed:
        print("[cleanup] 삭제할 항목이 없습니다. 변경 없음.")
        return 0

    doc["popups"] = kept
    meta = doc.setdefault("meta", {})
    meta["count"] = len(kept)
    meta["cleaned_at"] = datetime.now(KST).isoformat(timespec="seconds")

    if args.dry_run:
        print(f"[cleanup] dry-run: {len(removed)}건을 지우고 {len(kept)}건이 남습니다. 파일은 저장하지 않았습니다.")
        return 0

    with path.open("w", encoding="utf-8") as fp:
        json.dump(doc, fp, ensure_ascii=False, indent=2)
        fp.write("\n")

    print(f"[cleanup] {len(removed)}건 삭제 완료 → 남은 항목 {len(kept)}건. {path.name} 저장됨.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
