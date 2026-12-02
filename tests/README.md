# 테스트 (Playwright, 화면을 실제로 눌러보는 자동 테스트)
설치: `pip install playwright` 후 `playwright install chromium`
실행: `python3 tests/flow.py` (가장 중요한 전체 흐름), `python3 tests/t11.py` 등
- 파일 안의 Chrome 경로(`/usr/bin/google-chrome`)는 본인 환경에 맞게 바꾸세요. 생략하면 설치한 chromium을 씁니다.
- 일부 테스트(t2~t9)는 예전 화면 이름을 쓰는 곳이 있어 실패할 수 있습니다. `flow.py`, `rel.py`, `t11`, `t16`, `t17`이 최신 기준입니다.
- `t10.py`는 가짜 마이크로 음성 대화 흐름을 시험합니다. 실제 마이크는 시험하지 못했습니다.
