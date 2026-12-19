# 미국주식 대시보드 자동 갱신 키트

매일 한국시간 오전 6시 10분(`21:10 UTC`, 미국 정규장 마감 직후)에 GitHub Actions가 자동으로 `update_data.py`를 실행해 `data.json`을 최신 종가와 QQQ 수익률로 업데이트합니다.

## 설정 방법 (무료)
1. GitHub에서 새 저장소를 만듭니다.
2. 이 폴더의 파일들(`update_data.py`, `data.json`, `.github/workflows/daily_update.yml`)과 `toss_stock_dashboard.html`(이름을 `index.html`로 변경)을 업로드합니다.
3. 저장소 `Settings → Actions → General → Workflow permissions`에서 `Read and write permissions`를 켭니다.
4. `Actions` 탭에서 `Daily US Stock Update`를 한 번 수동 실행(`Run workflow`)해 정상 작동을 확인합니다.
5. 이후 매일 아침 갱신된 `data.json`을 대시보드 상단의 **data.json 불러오기** 버튼으로 열면 최신 데이터가 바로 반영됩니다.

## 주의
- 토스증권 실제 보유 수량·평가금은 `data.json`의 `holdings` 항목을 직접 수정하거나, 추후 토스증권 Open API를 별도 로컬 환경에서 연결해 갱신하세요. API 키는 절대 GitHub 저장소에 올리지 마세요.
