# 🎪 서울 팝업 레이더

성수·용산·명동·광화문·여의도·잠실에서 **지금 열려 있는** 팝업, 크리스마스 마켓, 백화점 연말 이벤트,
빛 축제, 겨울 체험과, **서울·수도권·전국에서 열리는 겨울 지역축제**를 모아 보여 주고,
**종료일이 지나면 자동으로 목록에서 사라지는** 정적 웹페이지입니다.
분류·지역 두 축의 필터 칩과, 카드마다 **진행중/오픈 예정 상태 배지 + 종료·오픈 D-day**를 갖고 있습니다.

**라이브: <https://roro0913.github.io/seoul-popup-radar/>**

- `popups.json` — 검증된 데이터 (2026-12-07 기준 78건 · 서울 팝업·마켓 등 41건 + 지역축제 23건 + 코엑스 행사 14건)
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
  "area": "성수 | 용산 | 한남 | 명동 | 광화문 | 청계천 | 시청 | 종로 | 여의도 | 잠실 | 삼성동 | 강남 | 코엑스 | 동대문 | 마곡 | 뚝섬 | 노들섬 | 인천 | 양평 | 포천 | 용인 | 횡성 | 화천 | 평창 | 홍천 | 봉화 | 논산 | 보령 | 함양 | 부안 | 임실 | 함평 | 해운대 | 울산",
  "category": "팝업 | 크리스마스 마켓 | 백화점 이벤트 | 전시 | 빛 축제 | 겨울 체험 | 지역축제",
  "place": "장소명 (지도 검색에 쓰임)",
  "address": "도로명 주소",
  "start_date": "YYYY-MM-DD",
  "end_date": "YYYY-MM-DD",
  "hours": "운영 시간",
  "admission": "입장료",
  "reservation": "사전예약 | 현장 웨이팅 | 자유 관람 등",
  "official_url": "공식 페이지 URL 또는 null",
  "official_label": "버튼에 표시할 공식 링크 이름 또는 null",
  "source_url": "정보를 확인한 출처 URL",
  "source_name": "출처 이름 + 확인일",
  "image_url": "공식·보도자료·예매처에서 확인된 이미지 URL 또는 null",
  "image_credit": "이미지 출처 또는 null",
  "summary": "1~2줄 소개",
  "how_to_go": "지하철역·출구·도보 시간 등 가는 법",
  "checkpoint": "현장 체크포인트·꿀팁 1~2줄",
  "tags": ["검색에 쓰이는 키워드"],
  "verified_at": "YYYY-MM-DD"
}
```

`image_url`이 `null`이면 카드에 지역·분류별 그라데이션 자리표시가 뜹니다.
`official_url`이 `null`이면 버튼이 `출처 보기`로 바뀌어 `source_url`을 엽니다.

필터는 두 축으로 동작합니다.

- **분류 필터**: `팝업` / `크리스마스·마켓`(`크리스마스 마켓`) / `백화점·쇼핑몰`(`백화점 이벤트`) / `전시·볼거리`(`전시`·`빛 축제`·`겨울 체험`) / `지역축제`(`지역축제`)
- **지역 필터**: 서울 동네 칩 `성수·뚝섬`(성수·뚝섬) / `용산·한남`(용산·한남·노들섬) / `명동·광화문`(명동·광화문·청계천·시청·종로) / `여의도` / `잠실·강남`(잠실·삼성동·강남·코엑스) / `동대문` / `강서·마곡`(마곡), 그리고 `수도권·경기`(인천·경기 일대) / `전국·지방`(부산·울산·대구·강원·충남·전북·전남·경남·경북 등)

새 지역을 `popups.json`의 `area`에 넣을 때는 `index.html`의 `AREA_OF`에 한 줄을 더해야 해당 칩으로 묶입니다.
매핑이 없는 `area`는 `전국·지방`으로 들어갑니다.

카드 상단 배지는 상태에 따라 이렇게 바뀝니다.

- **진행 중**(`start_date` ≤ 오늘 ≤ `end_date`): `진행중` 배지 + `종료 D-3` 디데이. 3일 이내는 빨간색, 오늘이 마지막 날이면 `오늘 종료`.
- **오픈 예정**(오늘 < `start_date`): `오픈 예정` 배지 + `오픈 D-5` 남은 날짜. 마우스를 올리면 실제 오픈일이 표시됩니다.

`end_date`가 지나면 목록에서 빠집니다.

## 지역축제 수집 기준

- 기간은 **지자체 공지·축제 공식 홈페이지·한국관광공사 축제 정보(대한민국 구석구석)·행정안전부 전국문화축제표준데이터**에 적힌 실제 개최 일정만 넣습니다. 예년 일정이나 추정 날짜는 넣지 않습니다.
- 2026-12-07 기준 23건 — 서울 6(마곡·강남·시청·용산·동대문·종로), 수도권 4(인천·양평·포천·용인), 전국 13(횡성·화천·평창·홍천·봉화·논산·보령·함양·부안·임실·함평·해운대·울산).
- 2027년 일정이 아직 발표되지 않은 태백산 눈축제·인제 빙어축제는 넣지 않았습니다.
- `official_url`은 축제 공식 홈페이지나 지자체 안내 페이지, 없으면 정보 출처를 넣습니다.

## 코엑스 행사 수집 기준

- 코엑스 공식 행사 일정(`coex.co.kr/event/full-schedules/`)과 각 행사의 코엑스 상세 페이지·주최 측 공식 안내에서 확인한 2026-12~2027-01 행사만 넣었습니다.
- 2026-12-07 기준 14건 — 12월 8건(컴업·코리아 테크 페스티벌·정시 대학입학정보박람회·남규리 버스킹·K-핸드메이드페어·공예트렌드페어·홈테이블데코페어·서울아트쇼), 1월 6건(맘스홀릭베이비 페어·가낳지모 캣페어·호텔페어·하우징브랜드페어·교육박람회·K-일러스트레이션페어).
- `admission`에는 **무료 / 사전등록 시 무료 / 현장 요금**을 구분해 적고, 할인 기간이 있으면 날짜까지 적습니다.
- `area`는 `코엑스`로 두고 `AREA_OF`에서 `잠실·강남` 칩으로 묶습니다(`삼성동`도 같은 칩).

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
