# 계산기 만들기 — 전체 진행표

각자 **담당 문서만** 열고, 위에서부터 명령어를 **복사 → 터미널에 붙여넣기** 하면 됩니다.

| 담당 | 만드는 것 | 문서 |
|---|---|---|
| 이열형 (팀장, **모든 PR 머지**) | 계산기 본체 `src/calculator.py` | [calculator.md](calculator.md) |
| 이경희 | 덧셈 `src/addition_utils.py` | [addition.md](addition.md) |
| 함선우 | 뺄셈 `src/subtraction_utils.py` | [subtraction.md](subtraction.md) |
| 손희진 | 곱셈 `src/multiplication_utils.py` | [multiplication.md](multiplication.md) |
| 우광택 | 나눗셈 `src/division_utils.py` | [division.md](division.md) |

## 1. 누가 먼저, 그다음 누가 (순서대로)

| 순서 | 누가 | 무엇을 | 끝나면 → 다음 |
|---|---|---|---|
| 1 | 이열형 | 계획 문서 PR(#8) 머지, main 보호 설정 📸, 📢 진행 공지 이슈(#9), 준비·제출 이슈(#10, #11), 준비 PR(#12) | 이경희 |
| 2 | 이경희 | 준비 PR에 리뷰 코멘트 | 이열형 |
| 3 | 이열형 | 리뷰 반영 후 답글 | 이경희 |
| 4 | 이경희 | 준비 PR 승인(Approve) | 이열형 |
| 5 | 이열형 | 준비 PR 머지 → 📢 **"2단계 시작"** 공지 | 4명 |
| 6 | 이경희 → 함선우 → 손희진 → 우광택 | **순서대로** 각자 이슈 2개 만들기 (#13~#20, 아래 표) | 4명 |
| 6-2 | 이경희 · 함선우 · 손희진 · 우광택 | 우광택의 "이슈 만들기 끝" 공지 후 **동시에** 각자 함수 PR + Git 실습 📸 | 리뷰어 |
| 7 | 함선우→이경희, 손희진→함선우, 우광택→손희진, 이열형→우광택 | 함수 PR 리뷰 · 승인 (이열형은 우광택에게 revert 요청) | 이열형 |
| 8 | 이열형 | 함수 PR 4개 머지 → 📢 **"3단계 시작"** 공지 | 4명 |
| 9 | 이경희 · 함선우 · 손희진 · 우광택 | **동시에** 계산기 연결 PR 올리기 | 리뷰어 |
| 10 | 함선우 → 이열형 | 함선우가 이경희 연결 PR 승인 → 이열형이 **덧셈 연결 머지** | 함선우 |
| 11 | 함선우 → 손희진 → 이열형 | 함선우 **충돌 #1 해결** 📸 → 손희진 승인 → 이열형 **뺄셈 연결 머지** | 손희진 |
| 12 | 손희진 → 우광택 → 이열형 | 손희진 **충돌 #2 해결** 📸 → 우광택 승인 → 이열형 **곱셈 연결 머지** | 우광택 |
| 13 | 우광택 → 이열형 | 우광택 **충돌 #3 해결** 📸 → 이열형 승인 후 **나눗셈 연결 머지** | 이열형 |
| 14 | 이열형 | 📢 "계산기 완성" 공지 → 제출 정리 PR | 이경희 |
| 15 | 이경희 → 이열형 | 이경희 승인 → 이열형 머지 → **저장소 URL 제출** 🎉 | 끝 |

## 2. 이슈 번호 (미리 정해 둠)

GitHub는 이슈와 PR이 **번호를 같이 씁니다** (누가 만들든 다음 숫자). 그래서 이슈를 정해진 순서로 만들면 번호를 미리 알 수 있고, 각자 문서에 실제 번호가 적혀 있습니다.

| 번호 | 무엇 | 누가 만듦 | 언제 |
|---|---|---|---|
| #8 | 계획 문서 PR | (완료) | - |
| #9 | 📢 진행 공지 이슈 | 이열형 | 1단계 |
| #10 | `[Calculator] 계산기 뼈대와 협업 문서 틀 만들기` | 이열형 | 1단계 |
| #11 | `[Docs] 제출 인덱스와 git log 정리` | 이열형 | 1단계 (미리 만들어 둠) |
| #12 | 준비 PR (`Closes #10`) | 이열형 | 1단계 |
| #13 / #14 | 덧셈 함수 이슈 / 덧셈 연결 이슈 | 이경희 | 2단계 시작 직후 ① |
| #15 / #16 | 뺄셈 함수 이슈 / 뺄셈 연결 이슈 | 함선우 | ② |
| #17 / #18 | 곱셈 함수 이슈 / 곱셈 연결 이슈 | 손희진 | ③ |
| #19 / #20 | 나눗셈 함수 이슈 / 나눗셈 연결 이슈 | 우광택 | ④ |
| #21~ | 함수 PR, 연결 PR, 제출 PR | 각자 | 이후 (번호 상관없음) |

- **이슈 릴레이:** 앞 사람이 📢 진행 공지에 "이슈 만들었습니다" 코멘트를 달면 다음 사람이 만듭니다.
- **기다리기:** 이열형이 #12까지 만들기 전, 그리고 우광택이 "이슈 만들기 끝" 코멘트를 달기 전에는 **아무도 이슈·PR을 만들지 않습니다.**
- **번호가 다르면:** 누가 실수로 먼저 만들어 번호가 밀리면, 실제 번호를 쓰고 📢 진행 공지에 알립니다.

## 3. 리뷰 담당

| PR 올린 사람 | → 리뷰·승인하는 사람 |
|---|---|
| 이열형 | 이경희 |
| 이경희 | 함선우 |
| 함선우 | 손희진 |
| 손희진 | 우광택 |
| 우광택 | 이열형 |

## 4. 증거자료 — 누가, 무엇을, 어디에

📸 캡처 파일은 모두 `docs/images/` 폴더에 넣고, 📝 글 기록은 아래 문서에 남깁니다. 글 기록은 각자 문서의 명령어를 붙여넣으면 **자동으로 작성**됩니다.

| 누가 | 📸 캡처 파일 | 무엇을 캡처 | 📝 기록 위치 |
|---|---|---|---|
| 이열형 | `docs/images/branch-protection.png` | GitHub main 보호 설정 화면 | [SUBMISSION.md](../../SUBMISSION.md) |
| 이경희 | `docs/images/amend.png` | amend 전/후 터미널 화면 | [troubleshooting-log.md#ts-amend](../troubleshooting-log.md#ts-amend) |
| 함선우 | `docs/images/reset.png` | reset 전/후 터미널 화면 | [troubleshooting-log.md#ts-reset](../troubleshooting-log.md#ts-reset) |
| 함선우 | `docs/images/conflict-1.png` | 충돌 메시지 + 충돌 표시 터미널 화면 | [conflict-resolution.md#conflict-1](../conflict-resolution.md#conflict-1) |
| 손희진 | `docs/images/stash.png` | stash / pop 터미널 화면 | [troubleshooting-log.md#ts-stash](../troubleshooting-log.md#ts-stash) |
| 손희진 | `docs/images/conflict-2.png` | 충돌 메시지 + 충돌 표시 터미널 화면 | [conflict-resolution.md#conflict-2](../conflict-resolution.md#conflict-2) |
| 우광택 | `docs/images/revert.png` | revert 전/후 터미널 화면 | [troubleshooting-log.md#ts-revert](../troubleshooting-log.md#ts-revert) |
| 우광택 | `docs/images/conflict-3.png` | 충돌 메시지 + 충돌 표시 터미널 화면 | [conflict-resolution.md#conflict-3](../conflict-resolution.md#conflict-3) |
| 이열형 | (텍스트) `docs/git-log.txt` | `git log --oneline --graph --all` 결과 | [SUBMISSION.md](../../SUBMISSION.md) |

리뷰·답글·승인·머지 기록은 **GitHub PR 화면에 자동으로 남으므로** 캡처하지 않아도 됩니다. 마지막에 이열형이 SUBMISSION.md에 PR 링크로 모읍니다.

## 5. 소통은 GitHub 안에서

| 상황 | 어디에 |
|---|---|
| 단계 시작 공지 (팀장) | Issues 탭 맨 위 고정 이슈 **📢 진행 공지**에 코멘트 |
| 머지 요청 (작성자) | 내 PR 맨 아래 코멘트 `@yhlee53 승인 완료, 머지 부탁드립니다` |
| 충돌 해결 요청 (팀장) | 해당 PR 맨 아래 코멘트 |
| 리뷰 의견 / 반영 답글 | PR의 Files changed 탭에서 줄 코멘트 |

### 알림 받기 (전원, 한 번만 설정)

1. **Watch**: 저장소 첫 화면에서 저장소 이름과 같은 줄 **오른쪽 끝**의 눈 모양 **👁 Watch** 버튼 → **All Activity** 선택
   ```
   yhlee53 / codyssey_b2_2              📌 Pin   👁 Watch ▾   🍴 Fork ▾   ⭐ Star ▾
                                                 ↑ 여기
   ```
   - 로그인해야 보이고, 창이 좁으면 저장소 이름 아래 줄로 내려가 있을 수 있음
2. **Subscribe**: **Issues** 탭 → 맨 위 **📢 진행 공지** 이슈 → 오른쪽 **Notifications → Subscribe**
3. **알림 확인**: 화면 맨 위 오른쪽, **프로필 사진 바로 왼쪽의 받은편지함 모양 📥 아이콘**
   ```
   [🔍 검색] [Copilot ▾] | [+ ▾] [◎] [⇄] [📖] [📥] [👤]
                                                 ↑ 알림 (새 알림이 있으면 파란 점)
   ```
   | 아이콘 | 뜻 |
   |---|---|
   | ◎ | 내가 관련된 이슈 목록 (All issues) |
   | ⇄ | 내가 관련된 PR 목록 |
   | 📖 | 내 저장소 목록 |
   | **📥** | **알림 (Notifications)** — 리뷰 요청, 코멘트, 공지가 여기로 옴 |
   | 👤 | 내 계정 메뉴 |
   - 못 찾으면 주소창에 `https://github.com/notifications`
   - 같은 알림이 GitHub 가입 이메일로도 옵니다 (안 오면 👤 → Settings → Notifications에서 Email 체크)

## 6. 지킬 규칙

1. `main`에 직접 push 금지 → 브랜치 → PR → 리뷰어 승인 → **팀장이 머지**
2. 작성자는 머지 버튼을 누르지 않음
3. 리뷰에 "LGTM"이나 "좋아요"만 쓰지 않기
   - LGTM = **Looks Good To Me** = "제가 보기엔 좋아요(문제없어요)"라는 영어 약자
   - 이 말만 쓰면 코드를 제대로 봤는지 알 수 없으므로, **어느 줄의 무엇이 왜 좋은지 / 무엇을 고치면 좋을지**를 구체적으로 1개 이상 씁니다
   - ❌ `LGTM` / `좋아요` / `확인했습니다`
   - ⭕ `add 함수 docstring에 소수 예시(add(0.5, 1) -> 1.5)도 넣으면 사용법이 더 잘 보일 것 같아요`
   - 작성자는 고친 뒤 답글로 `반영했습니다 (커밋 abc1234)`
4. `git push --force` 금지
5. 정해진 순서가 아닐 때 이슈·PR을 만들지 않기 (번호가 밀림)
