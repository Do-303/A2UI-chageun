# 차근 (처음 상주를 위한 장례 도우미) — 인수인계

## 무엇인가
UX/UI 부트캠프 개인 과제(RAG 챗봇 UX + A2UI + Supertonic 3 TTS를 합친 VUI 시안).
모바일 화면용 **단일 파일** `index.html` (HTML/CSS/바닐라 JS, 빌드 없음). 제출 마감: 2026-12-02 17:00(목표 16:30).
사용자는 한국어로 대화, 기술 용어에는 괄호로 짧은 설명을 붙여 달라고 함. 부트캠프 입문자.

## 구조 (index.html 안)
- `DOCS`: 안내 조각 20개 `{id,title,keys,body,src,url}`. `retrieve(q,ids)`는 키워드 점수 검색(서버 연결이 안 될 때 쓰는 예비 방식).
- `VOICE`: 화면별 읽어줄 문장(약 40개). `make_voice.py`가 정규식 `const VOICE=\{(.*?)\};`과 `(\w+):'([^']*)'`로 읽으므로 **문장에 작은따옴표 금지**.
- `SCREENS`: 화면 함수들(start, relation, family, religion, day1, submit, docmap, director, picks, summary, flow, manner, time, after, halls, hall, cost, item, answer…). `surface(build,voice)`가 A2UI 비슷한 JSON(createSurface/updateComponents)을 만들고 `CATALOG` 렌더러가 그린다. 앱의 규칙이 JSON을 만들며 AI가 만드는 게 아님.
- 가장 먼저 할 일: 첫 화면 "잘 모르겠어요" → 3일 흐름 맨 위 "지금 바로 할 일 먼저 보기" → `firststep`(상황 고르기: 병원에서 병으로 → `day1` / 집에서 병으로 → `homecase` / 병이 아닌 경우 → `accident`). 집에서 의사 확인 받는 방법은 근거 없어 "확인 필요"로 표시.
- `CATALOG`: 화면 부품(Card, Column, Text, Button, CheckBox, TextField, PriceList, InfoCard, MapView, Hall, Menu…).
- `show(key,said,arg)`, `act(event,label,btn)`(버튼 이벤트 처리), `ask(q)`(현재 화면 주제 안에서 먼저 검색), `converse(q)`(마이크: 정해진 말이면 이동, 아니면 질문으로 처리), `speak(id)`: `audio/<id>.wav` 재생, 실패하면 브라우저 음성.
- 입력 전송은 `<form>`을 쓰지 않음(미리보기에서 폼 전송이 막혀 보내기가 안 되던 오류 수정).

## 지금 상태 / 하지 않은 것
- **LLM 연결됨**: `server.py`의 `/api/answer`가 안내 자료 조각을 근거로 Gemini 3 Flash(Render 배포, 키는 Render 환경변수)에게 답을 정리시킴. 자료 밖 내용은 "확인 필요"로 답함. 바로 앞 질문 하나만 기억(이어지는 대화 아님). 연결 실패나 `file://`로 열면 안내 자료를 그대로 보여주는 방식으로 되돌아감. 공식 A2UI SDK 필수 여부는 **미확인**.
- **음성 입력의 목적**: 손이 바빠서가 아니라 떨리거나 당황해서 글자를 치기 힘든 상황을 위한 것. 문구도 이 기준으로 씀.
- **사용 기록(GA4·GTM)**: `GTM-TZD8QSJH` → GA4 `G-YQM479VKP7`. `track()`가 이벤트 13종을 dataLayer에 보냄. 인터뷰 참여자는 주소 뒤 `?p=P01`. 질문 원문 등 개인 입력값은 보내지 않음. 설정과 이벤트 목록은 `analytics/README.md`.
- Supertonic 실제 음성 **한 번도 못 만들어봄**(`make_voice.py`는 문법만 확인, 모델 파일 필요). `audio/` 비어 있음.
- 지도, 외부 링크, 실제 마이크·소리, 전화 연결, 휴대폰 화면은 **직접 확인 못 함**.
- 장례식장 정보는 수원 2곳(경기도의료원 수원병원, 수원시연화장) 일부 요금만. 가격은 공식 사이트에서 2026-12-01 발췌, 원문 대조 필요.
- 흐름·예절·종교 안내는 민간 자료와 직접 구성이 섞임(README의 한계 참고). "상주가 당황한다"는 검증 안 된 가설.

## 앞으로 할 일 (우선순위)
1. 과제 조건 확인(LLM·음성 필수 여부, 제출 형식).
2. (완료) LLM 연결은 `server.py`로 함. **API 키를 HTML에 넣지 말 것**(노출됨).
3. Supertonic 음성 생성: `python make_voice.py --model-dir <경로>` → `audio/*.wav`.
4. MVP 시연 경로 고정: 첫 화면 → 관계·종교 → 서류 → 질문 → 음성. 나머지(장례식장, 장례용품, 예절)는 확장 기능으로 소개.
5. 디자인 정리 자료(원칙, 전후 비교, 토큰, 흐름도), 발표 한 장.

## 규칙
- 지어낸 가격, 장례식장, 법 조항을 넣지 않기. 근거 없으면 "확인 필요"로 표시.
- 누르기 전 버튼은 모두 흰색, 눌렀을 때만 진한 색(`.picked`, ✓). 강조색으로 눌린 것처럼 보이게 하지 않기.
- 첫 화면 문구는 죽음을 직접 말하지 않음("지금 뭐부터 해야 할까요?").
- 화면을 바꾸면 `tests/flow.py`를 돌려 끝까지 연결되는지 확인.
