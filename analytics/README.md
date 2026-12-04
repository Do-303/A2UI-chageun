# 차근 · GA4 / GTM 설정 안내

- **GA4** (구글 애널리틱스 4): 사용 기록을 모아서 보여주는 곳
- **GTM** (구글 태그 관리자): 앱이 보낸 신호를 받아서 GA4로 넘겨주는 중간 관리자. 코드를 고치지 않고 GTM 화면에서 무엇을 보낼지 바꿀 수 있어요.
- **dataLayer** (데이터 레이어): 앱이 "이런 일이 있었어요" 하고 쌓아 두는 목록. GTM이 이 목록을 읽어요.

## 지금 연결된 값 (2026-12-04 설정)
- GA4 속성: **차근 chageun** (계정 UXUI D) · 웹 스트림 `차근 웹` → `https://chageun.onrender.com`
- GA4 측정 ID: `G-YQM479VKP7`
- GTM 컨테이너: 계정 `차근` · `chageun.onrender.com` · **`GTM-TZD8QSJH`** (index.html의 `GTM_ID`에 들어 있음)
- GTM 설정 가져오기 완료, GA4 맞춤 측정기준 13개 등록 완료
- 남은 것: GTM **제출(게시)** + 코드 커밋·푸시(Render 재배포)

## 이미 해 둔 것 (코드)
1. `index.html` 맨 위 스크립트에 GTM을 불러오는 코드를 넣었어요. `GTM_ID`가 비어 있으면 아무것도 보내지 않아요.
2. 화면 이동, 버튼, 질문, 음성, 전화 같은 행동마다 `track()`가 dataLayer에 기록을 쌓아요(아래 표).
3. `analytics/gtm-container-chageun.json`: GTM에 **가져오기**만 하면 되는 설정 파일이에요(태그 2개, 트리거 1개, 변수 20개).

## 직접 해야 할 것 (약 15분, 구글 계정 필요)

### 1. GA4 속성 만들기
1. https://analytics.google.com → 관리(톱니바퀴) → **만들기 → 속성**. 이름 `차근`, 시간대 대한민국, 통화 KRW.
2. 데이터 스트림 → **웹** → 주소 입력(Render 주소, 예: `https://chageun.onrender.com`).
3. 화면에 나오는 **측정 ID** `G-로 시작하는 값`을 복사해 두세요.

### 2. GTM 컨테이너 만들고 설정 가져오기
1. https://tagmanager.google.com → 계정 만들기 → 컨테이너 이름 `차근`, 대상 플랫폼 **웹**.
2. 나오는 설치 코드 창은 닫아도 돼요(코드는 이미 넣어 둠). **컨테이너 ID** `GTM-로 시작하는 값`을 복사.
3. 관리 → **컨테이너 가져오기** → `analytics/gtm-container-chageun.json` 선택 → 작업공간 "기존" → **병합(덮어쓰기)** → 확인.
4. 변수 → `GA4 측정 ID` 열기 → `G-XXXXXXXXXX`를 1번에서 복사한 값으로 바꾸고 저장.

> 가져오기가 오류를 내면 알려주세요. 손으로 만드는 방법은 맨 아래에 있어요.

### 3. 앱에 GTM ID 넣기
`index.html`에서 아래 줄을 찾아 값을 넣고 커밋·푸시하면 Render에 다시 배포돼요.
```js
const GTM_ID='GTM-여기에';
```

### 4. 잘 들어오는지 확인
1. GTM 오른쪽 위 **미리보기** → 앱 주소 입력 → 앱에서 버튼 몇 번 누르기. Tag Assistant 창 왼쪽에 `screen_open`, `button_tap`이 보이고 `GA4 이벤트 - 차근 이벤트`가 **Fired(실행됨)** 이면 성공.
2. GA4 → 관리 → **DebugView**에서도 실시간으로 보여요.
3. 확인되면 GTM 오른쪽 위 **제출 → 게시**. 게시하지 않으면 실제 기록이 안 쌓여요.

### 5. 맞춤 측정기준 등록 (보고서에서 값을 보려면 필수)
GA4 → 관리 → **맞춤 정의 → 맞춤 측정기준 만들기**, 범위는 모두 **이벤트**. 매개변수 이름 그대로 등록:
`participant_id`, `screen_key`, `screen_label`, `from_screen`, `action`, `button_label`, `input_method`, `question_route`, `answer_status`, `voice_engine`, `mic_result`, `feedback`, `hall_name`
(`question_length`, `step`은 숫자라 **맞춤 측정항목**으로 등록해도 돼요.) 등록 전에 들어온 기록에는 적용되지 않으니 **인터뷰 전에** 해 두세요.

## 인터뷰 때 쓰는 법
- 참여자마다 주소 뒤에 `?p=P01`, `?p=P02`를 붙여서 열어 주세요. 기록에 `participant_id`로 남아서 사람별로 나눠 볼 수 있어요.
- GA4 보고서는 몇 시간 늦게 나와요. 인터뷰 직후에는 **실시간** 또는 **DebugView**로 보세요.
- 분석 예: 탐색 → 유입경로 탐색 분석으로 `screen_open`(screen_key=start → relation → submit → answer) 단계별 이탈 보기.
- 참여자에게 "화면 사용 기록(누른 버튼, 본 화면)을 익명으로 남겨요"라고 미리 알리고 동의를 받으세요.

## 보내는 이벤트

| 이벤트 | 언제 | 주요 값 |
|---|---|---|
| `screen_open` | 화면이 바뀔 때 | screen_key, screen_label, from_screen, step |
| `button_tap` | 화면 안 버튼을 누를 때 | action, action_detail, button_label, screen_key |
| `tab_tap` | 아래 탭을 누를 때 | tab |
| `question_ask` | 질문을 보낼 때(입력·말) | input_method(typed/voice), question_length, question_route(item/halls/answer/intent:…) |
| `answer_result` | 답이 나왔을 때 | answer_status(answered/partial/clarify/unknown/error…) |
| `answer_feedback` | "도움이 됐어요/아쉬워요" | feedback(up/down) |
| `voice_play` | 읽어주기 시작 | voice_id, voice_engine(supertonic/browser) |
| `voice_stop` | 읽기 멈춤 버튼 | screen_key |
| `mic_start` / `mic_result` | 마이크 시작 / 결과 | mic_result(heard/denied/error/unsupported) |
| `save_toggle` | 보관함 넣기·빼기 | saved(on/off), action_detail |
| `call_open` / `call_confirm` | 전화 창 열기 / 전화하기 | hall_name |

외부 링크 클릭과 스크롤은 GA4 **향상된 측정**(기본으로 켜져 있음)이 자동으로 기록해요.

**보내지 않는 것**: 질문 원문, 입력한 지역, 날짜·시간 같은 개인 입력값(질문은 글자 수만 보냄). GA4는 개인정보 수집을 금지해요.

## 손으로 만드는 방법 (가져오기가 안 될 때)
1. 변수 → 사용자 정의 → **상수** `GA4 측정 ID` = G-값.
2. 변수 → **데이터 영역 변수** 위 표의 값마다 하나씩(이름 `DLV - screen_key`, 데이터 영역 변수 이름 `screen_key` …), `participant_id`도 포함.
3. 트리거 → **맞춤 이벤트**, 이름 `CE - 차근 이벤트`, 이벤트 이름 칸에 아래를 넣고 "정규 표현식 일치 사용" 체크:
   `^(screen_open|button_tap|tab_tap|question_ask|answer_result|answer_feedback|voice_play|voice_stop|mic_start|mic_result|save_toggle|call_open|call_confirm)$`
4. 태그 → **구글 태그**, 태그 ID `{{GA4 측정 ID}}`, 트리거 All Pages.
5. 태그 → **GA4 이벤트**, 측정 ID `{{GA4 측정 ID}}`, 이벤트 이름 `{{Event}}`, 이벤트 매개변수에 2번 변수들을 같은 이름으로 추가, 트리거 `CE - 차근 이벤트`.
