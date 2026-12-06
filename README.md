# 🎪 서울 팝업 레이더

성수·용산·한남·잠실에서 **지금 열려 있는** 팝업·전시·마켓만 모아 보여 주고,
**종료일이 지나면 자동으로 목록에서 사라지는** 정적 웹페이지입니다.

**라이브: <https://roro0913.github.io/seoul-popup-radar/>**

- `popups.json` — 검증된 팝업 데이터 (2026-12-06 기준 12건)
- `index.html` — 데이터를 fetch해서 렌더링하는 반응형 페이지 (빌드 도구 없음)
- `scripts/cleanup.py` — 만료 항목 삭제 스크립트
- `.github/workflows/cleanup-expired.yml` — 매일 KST 00:10에 스크립트를 돌려 커밋

![미리보기](docs/preview.png)

## 로컬에서 보기

```bash
cd work/seoul-popup-radar
python3 -m http.server 8000
# http://localhost:8000
```

`index.html`을 파일로 바로 열면(`file://`) 브라우저가 `popups.json` fetch를 막기 때문에
로컬 서버로 열어야 합니다.

## 데이터 형식

```json
{
  "id": "slug",
  "title": "팝업 이름",
  "area": "성수 | 용산 | 한남 | 잠실 …",
  "category": "팝업 | 전시 | 마켓",
  "place": "장소명 (지도 검색에 쓰임)",
  "address": "도로명 주소",
  "start_date": "YYYY-MM-DD",
  "end_date": "YYYY-MM-DD",
  "hours": "운영 시간",
  "admission": "입장료·예약 방식",
  "official_url": "공식 페이지 URL 또는 null",
  "official_label": "버튼에 표시할 공식 링크 이름 또는 null",
  "source_url": "정보를 확인한 출처 URL",
  "source_name": "출처 이름 + 확인일",
  "image_url": "공식·보도자료·예매처에서 확인된 이미지 URL 또는 null",
  "image_credit": "이미지 출처 또는 null",
  "summary": "1~2줄 소개",
  "how_to_go": "지하철역·출구·도보 시간 등 가는 법",
  "checkpoint": "현장 체크포인트·꿀팁 1~2줄",
  "verified_at": "YYYY-MM-DD"
}
```

`image_url`이 `null`이면 카드에 지역·분류별 그라데이션 자리표시가 뜹니다.
`official_url`이 `null`이면 버튼이 `출처 보기`로 바뀌어 `source_url`을 엽니다.

지역 필터는 `area` 값을 다음처럼 묶습니다: `성수` → 성수, `용산`·`한남` → 용산·한남, 그 외 → 기타.

## 만료 정리

```bash
python3 scripts/cleanup.py --dry-run              # 지울 목록만 확인
python3 scripts/cleanup.py --today 2026-12-20     # 기준일 바꿔 테스트
python3 scripts/cleanup.py                        # 실제 반영
```

동작 규칙

- 기준일은 `Asia/Seoul`의 오늘 (또는 `--today`).
- `end_date < 기준일` 인 항목만 지웁니다. **당일까지는 남깁니다.**
- `end_date` 형식이 깨진 항목은 지우지 않고 경고만 출력합니다.
- `meta.count`, `meta.cleaned_at`을 갱신합니다.

GitHub Actions는 UTC 15:10 = KST 00:10에 실행되고, 변경이 있을 때만 커밋합니다.
워크플로가 저장소에 커밋하려면 **Settings → Actions → General → Workflow permissions**에서
`Read and write permissions`가 켜져 있어야 합니다.

## 배포 상태

- 저장소: <https://github.com/roro0913/seoul-popup-radar> (public)
- 라이브: <https://roro0913.github.io/seoul-popup-radar/>
- Pages: `main` 브랜치의 `/ (root)`에서 배포 (`Deploy from a branch`)
- Settings → Actions → General → Workflow permissions: `Read and write permissions`
  (만료 정리가 `popups.json`을 커밋하려면 필요)
- 만료 정리 워크플로: Actions 탭에서 `Cleanup expired popups` → `Run workflow`로 수동 실행 가능

`index.html`이 루트에 있어서 `main`에 푸시하면 곧바로 반영됩니다. 커밋 푸시 후
Actions의 `pages build and deployment`가 초록불이 되면 라이브에 적용된 상태입니다.
