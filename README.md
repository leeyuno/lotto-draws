# lotto-draws

로또 6/45 당첨 번호 CSV입니다. 앱 "육감 - 로또 번호 생성기"가 이 파일을 받아 새 회차를 추가합니다.

- 배포 주소: `https://leeyuno.github.io/lotto-draws/draws.csv` (GitHub Pages)
- 형식: `round,draw_date,n1,n2,n3,n4,n5,n6,bonus,total_sales_krw` (UTF-8, BOM 없음, 번호 오름차순, `total_sales_krw`는 비워도 됨)

## 매주 할 일 (토요일 추첨 후)

```bash
python3 scripts/add_draw.py <회차> <YYYY-MM-DD> <번호 6개> <보너스> [총판매금액]
git commit -am "제 <회차>회" && git push
```

`add_draw.py`는 규칙을 통과할 때만 파일을 바꿉니다. GitHub 웹에서 직접 한 줄을 추가해도 됩니다.

## 안전장치

- 푸시하면 GitHub Actions(`publish`)가 검증한 뒤에만 Pages에 올립니다. 검증에 실패하면 이전 파일이 그대로 공개됩니다.
- 검증 규칙: 회차가 1부터 빠짐없이 이어짐, 토요일, 이전 회차와 7일 차이, 번호 1~45 중복 없음·오름차순, 보너스가 본번호와 겹치지 않음, **이미 공개한 회차는 바꾸거나 지울 수 없음**.
- 앱도 받은 파일을 다시 검증하고, 이미 저장한 회차는 덮어쓰지 않습니다. 기존 회차를 고쳐야 하면 앱 쪽 대응이 필요합니다.

## 출처

당첨 번호는 동행복권이 발표한 결과입니다. 1~1254회는 공개 사본(smok95/lotto)에서 가져왔고, 이후 회차는 운영자가 공식 발표를 보고 직접 입력합니다.
