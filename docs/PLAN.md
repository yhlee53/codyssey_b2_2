# PLAN — 이 파일 하나만 위에서부터 순서대로

4칙연산 계산기를 5명이 함께 만들며 Git 협업을 연습합니다.

1. 아래 표에서 **자기 색깔**의 STEP을 찾습니다.
2. **⏳ 시작 조건**이 되면 명령어를 복사해 터미널에 붙여넣습니다.
3. 끝나면 **📢 진행 공지** 이슈에서 그 STEP을 체크합니다.

📋 **복사하는 방법:** 이 문서를 **GitHub 웹에서** 열고, 명령어 상자 **오른쪽 위의 복사 아이콘**(네모 두 개가 겹친 모양)을 누르면 상자 전체가 복사됩니다. 아이콘이 안 보이면 상자 위에 마우스를 올려 보세요.

`▶ 명령어 뜻 보기`를 누르면 각 명령어와 옵션의 설명이 펼쳐지고, 다시 누르면 접힙니다.

## 전체 순서

| STEP | 담당 | 할 일 |
|---|---|---|
| [0](#step0) | 👥 모두 | 내 컴퓨터 준비 (한 번만) |
| [1](#step1) | 🟥 이열형 | 계획 문서 PR 머지, main 보호 확인 📸 |
| [2](#step2) | 🟥 이열형 | 이슈 3개 만들기 (공지판 포함) |
| [3](#step3) | 🟥 이열형 | 준비 PR 올리기 (계산기 뼈대 + 문서 틀) |
| [4](#step4) | 🟧 이경희 ↔ 🟥 이열형 | 준비 PR 리뷰 → 반영 → 머지 |
| [5](#step5) | 🟧 이경희 → 🟨 함선우 → 🟩 손희진 → 🟦 우광택 | 순서대로 이슈 2개씩 만들기 |
| [6](#step6) | 🟧 이경희 | 덧셈 함수 + amend 실습 📸 |
| [7](#step7) | 🟨 함선우 | 뺄셈 함수 + reset 실습 📸 |
| [8](#step8) | 🟩 손희진 | 곱셈 함수 + stash 실습 📸 |
| [9](#step9) | 🟦 우광택 | 나눗셈 함수 + 일부러 잘못된 커밋 올리기 |
| [10](#step10) | 🟨 함선우 ↔ 🟧 이경희 | 덧셈 함수 PR 리뷰 → 반영 → 머지(🟥 이열형) |
| [11](#step11) | 🟩 손희진 ↔ 🟨 함선우 | 뺄셈 함수 PR 리뷰 → 반영 → 머지(🟥 이열형) |
| [12](#step12) | 🟦 우광택 ↔ 🟩 손희진 | 곱셈 함수 PR 리뷰 → 반영 → 머지(🟥 이열형) |
| [13](#step13) | 🟥 이열형 ↔ 🟦 우광택 | 나눗셈 함수 PR 리뷰 → revert 실습 📸 → 머지 |
| [14](#step14) | 🟥 이열형 | 3단계 시작 공지 |
| [15](#step15) | 🟧 이경희 · 🟨 함선우 · 🟩 손희진 · 🟦 우광택 | 계산기 연결 PR 올리기 (동시에) |
| [16](#step16) | 🟨 함선우 ↔ 🟧 이경희 | 덧셈 연결 PR 리뷰 → 머지(🟥 이열형), 충돌 없음 |
| [17](#step17) | 🟨 함선우 ↔ 🟩 손희진 | 충돌 #1 해결 📸 → 뺄셈 연결 PR 머지(🟥 이열형) |
| [18](#step18) | 🟩 손희진 ↔ 🟦 우광택 | 충돌 #2 해결 📸 → 곱셈 연결 PR 머지(🟥 이열형) |
| [19](#step19) | 🟦 우광택 ↔ 🟥 이열형 | 충돌 #3 해결 📸 → 나눗셈 연결 PR 머지(🟥 이열형) |
| [20](#step20) | 🟥 이열형 | 제출 정리 PR 올리기 |
| [21](#step21) | 🟧 이경희 ↔ 🟥 이열형 | 마지막 확인 → 머지 → 제출 🎉 |

`↔`는 두 사람이 주고받는 STEP이고, PR 머지는 항상 🟥 이열형이 합니다.

## 내 STEP만 보기

| 담당 | 순서 |
|---|---|
| 🟥 이열형 | [0](#step0) → [1](#step1) → [2](#step2) → [3](#step3) → [4](#step4) → [10](#step10) → [11](#step11) → [12](#step12) → [13](#step13) → [14](#step14) → [16](#step16) → [17](#step17) → [18](#step18) → [19](#step19) → [20](#step20) → [21](#step21) |
| 🟧 이경희 | [0](#step0) → [4](#step4) → [5](#step5) → [6](#step6) → [10](#step10) → [15](#step15) → [16](#step16) → [21](#step21) |
| 🟨 함선우 | [0](#step0) → [5](#step5) → [7](#step7) → [10](#step10) → [11](#step11) → [15](#step15) → [16](#step16) → [17](#step17) |
| 🟩 손희진 | [0](#step0) → [5](#step5) → [8](#step8) → [11](#step11) → [12](#step12) → [15](#step15) → [17](#step17) → [18](#step18) |
| 🟦 우광택 | [0](#step0) → [5](#step5) → [9](#step9) → [12](#step12) → [13](#step13) → [15](#step15) → [18](#step18) → [19](#step19) |

<a id="numbers"></a>
<details>
<summary>이슈·PR 번호표 (번호가 다를 때도 여기)</summary>

GitHub는 이슈와 PR에 만든 순서대로 번호를 붙입니다. 아래 명령어에는 이 번호가 이미 들어 있습니다.

| 번호 | 무엇 | 만드는 사람 |
|---|---|---|
| #10 | PR `docs: 할 일 문서를 docs/PLAN.md 하나로 정리` | 이경희 |
| #11 | 📢 진행 공지 | 이열형 |
| #12, #13 | 준비 이슈, 제출 이슈 | 이열형 |
| #14 | 준비 PR | 이열형 |
| #15, #16 | 덧셈 함수 이슈, 덧셈 연결 이슈 | 이경희 |
| #17, #18 | 뺄셈 함수 이슈, 뺄셈 연결 이슈 | 함선우 |
| #19, #20 | 곱셈 함수 이슈, 곱셈 연결 이슈 | 손희진 |
| #21, #22 | 나눗셈 함수 이슈, 나눗셈 연결 이슈 | 우광택 |
| #23부터 | 함수 PR, 연결 PR, 제출 PR | 올리는 순서대로 |

**번호가 다르면** 누군가 먼저 이슈나 PR을 만든 것입니다. 내 STEP의 `export N=`과 PR 본문의 `Closes #`을 실제 번호로 바꿔 쓰고 📢 진행 공지에 알립니다. `Closes #`이 틀리면 다른 사람의 이슈가 닫히므로 꼭 확인합니다.

</details>

## 웹에서 하는 일

<a id="how-pr"></a>
<details>
<summary>PR 만드는 방법</summary>

1. push한 뒤 저장소 첫 화면의 노란 줄에서 **Compare & pull request**를 누릅니다. 안 보이면 **Pull requests → New pull request**에서 compare를 내 브랜치로 고릅니다.
2. STEP에 있는 제목과 본문을 붙여넣습니다.
3. 오른쪽 **Reviewers**에서 리뷰어를 고르고 **Create pull request**를 누릅니다.

**PR(Pull Request)** 은 "내 브랜치를 main에 합쳐 주세요"라는 요청입니다. 본문의 `Closes #번호`는 머지될 때 그 이슈를 자동으로 닫습니다.

</details>

<a id="how-review"></a>
<details>
<summary>리뷰하고 승인하는 방법</summary>

1. PR에서 **Files changed** 탭을 엽니다.
2. 해당 줄에 마우스를 올려 파란 **+** 를 누르고 코멘트를 쓴 뒤 **Start a review**를 누릅니다.
3. 오른쪽 위 **Review changes**(또는 **Submit review**) → **Comment** → **Submit review**
4. 작성자가 답글을 달면 확인하고, 내 코멘트 아래의 **Resolve conversation**을 누릅니다.
5. 3번과 같은 버튼에서 **Approve → Submit review**

코멘트 문구는 예시입니다. 코드를 직접 보고 **자기 말로 바꿔** 쓰세요. "LGTM"(Looks Good To Me, 좋아 보여요)만 쓰면 과제 기준에 맞지 않습니다.

</details>

<a id="how-reply"></a>
<details>
<summary>리뷰에 답글 다는 방법</summary>

PR의 **Conversation** 탭 → 리뷰 코멘트 아래 **Reply** → 답글 작성 → **Comment**

**Resolve conversation**(해결됨 표시)은 답글을 단 사람이 아니라 **코멘트를 남긴 리뷰어**가 답글을 확인한 뒤 누릅니다.

커밋 해시 7글자는 `git log --oneline -1` 결과의 맨 앞 글자입니다.

</details>

<a id="how-merge"></a>
<details>
<summary>머지하는 방법 (🟥 이열형만)</summary>

1. PR에 승인(✅)이 있고, 리뷰 코멘트에 답글이 달렸고, 충돌이 없는지 확인합니다.
2. **Merge pull request** 옆 ▼ → **Create a merge commit** → **Confirm merge**
3. **Delete branch**

승인이 있는데도 규칙을 건너뛰겠냐는 체크 칸(bypass rules)이 나오면 체크하고 머지합니다. main은 허용된 사람만 바꿀 수 있게 설정되어 있기 때문입니다. **승인이 없으면 체크하지 않습니다.**

**Create a merge commit**을 써야 `git log --graph`에 브랜치가 갈라졌다 합쳐진 모양이 남습니다.

</details>

**규칙 3가지:** `main`에 직접 push하지 않기 · `git push --force` 쓰지 않기 · 자기 차례가 아닐 때 이슈와 PR 만들지 않기

---

<a id="step0"></a>
## STEP 0 · 👥 모두 — 내 컴퓨터 준비 (한 번만)

⏳ **시작 조건:** 지금 바로. 5명이 동시에 해도 됩니다


Mac은 **터미널**, Windows는 **Git Bash**를 엽니다. 예전에 다른 폴더에 받은 적이 있어도 새로 받습니다.

```bash
cd ~
git clone https://github.com/yhlee53/codyssey_b2_2.git
cd ~/codyssey_b2_2
git config pull.rebase false
python3 --version
```
`Python 3.10` 이상이면 됩니다. 낮으면 [python.org](https://www.python.org/downloads/)에서 설치합니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~` | 홈 폴더로 이동. `~` = 내 홈 폴더 |
| `git clone 주소` | GitHub 저장소를 내 컴퓨터로 통째로 복사. `codyssey_b2_2` 폴더가 생김 |
| `cd ~/codyssey_b2_2` | 방금 받은 폴더로 이동 |
| `git config pull.rebase false` | `git pull` 할 때 합치기(merge) 방식을 쓰도록 설정. 기록을 다시 쓰지 않아 안전 |
| `python3 --version` | 설치된 파이썬 버전 확인 |

</details>

**이름과 이메일을 자기 것으로 바꿔서** 실행합니다.

```bash
git config user.name "내이름"
git config user.email "GitHub에-등록한-이메일"
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `git config user.name` | 커밋에 표시될 내 이름. 이 폴더에만 적용됨 |
| `git config user.email` | 커밋을 내 GitHub 계정과 연결하는 이메일. GitHub에 등록한 이메일과 같아야 내 기여로 집계됨 |

</details>

**알림 켜기:** 저장소 첫 화면 오른쪽 위 **👁 Watch → All Activity**. 알림은 프로필 사진 왼쪽 **📥** 아이콘에서 봅니다.

<details>
<summary>문제가 생겼을 때 (python3가 없음 / push 비밀번호 / 터미널을 닫았을 때)</summary>

- **Windows에서 `python3`가 안 됨:** 한 번만 실행 → `echo "alias python3=python" >> ~/.bashrc && source ~/.bashrc`
- **`git push`가 비밀번호를 물음:** GitHub 비밀번호가 아니라 토큰을 넣습니다. 프로필 → Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token → `repo` 체크 → 나온 값을 붙여넣기. 토큰은 다른 사람에게 보여 주지 않습니다.
- **중간에 터미널을 닫음:** 하던 STEP의 `cd`와 `export N=` 두 줄을 다시 실행하고 `git status`로 지금 브랜치를 확인합니다.

</details>

---

<a id="step1"></a>
## STEP 1 · 🟥 이열형 — 계획 문서 PR 머지, main 보호 확인 📸

⏳ **시작 조건:** PR #10 `docs: 할 일 문서를 docs/PLAN.md 하나로 정리`가 올라오면


### 1-1. PR 머지

저장소의 **Pull requests** 탭에서 아래 PR을 열어 [승인](#how-review)하고 [머지](#how-merge)합니다.

| 번호 | PR 제목 | 브랜치 |
|---|---|---|
| **#10** | `docs: 할 일 문서를 docs/PLAN.md 하나로 정리` | `feature/calculator-todo` |

### 1-2. 최신 내용 받기

```bash
cd ~/codyssey_b2_2
git switch main
git pull
ls
```
`README.md`와 `docs`만 보이면 최신 상태입니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `ls` | 지금 폴더에 있는 파일과 폴더 목록 보기. `ls` = list |

</details>

### 1-3. main 보호 설정 화면 열기

보호 설정은 이미 켜져 있습니다. 아래 주소를 브라우저 주소창에 붙여넣습니다.
```text
https://github.com/yhlee53/codyssey_b2_2/rules
```

규칙 목록이 나오면 **main-2**를 누릅니다. `Rulesets / main-2` 화면이 열리면 **Require a pull request before merging** 아래의 **Show additional settings**를 눌러 펼칩니다. 아래 내용이 보이면 됩니다.

| 화면에 보이는 글자 | 뜻 |
|---|---|
| `Active` | 규칙이 켜져 있음 |
| Target branches: `main` | main 브랜치에 적용됨 |
| `Restrict updates` | 허용된 사람만 main을 바꿀 수 있음 |
| `Require a pull request before merging` | PR 없이는 main에 넣을 수 없음 |
| Required approvals: `1` | 1명이 승인해야 머지할 수 있음 |

<details>
<summary>main-1, main-2는 무엇이고 주소 끝의 숫자는 무엇인가요?</summary>

**Ruleset(규칙 모음)** 은 브랜치를 보호하는 규칙입니다. 우리 저장소에는 2개가 있습니다.

| 이름 | 내용 |
|---|---|
| main-1 | main 브랜치 삭제 금지, force push 금지 |
| main-2 | PR 필수, 승인 1명 필요, 허용된 사람만 main 변경 가능 |

PR과 승인 규칙이 **main-2**에 있어서 이 화면을 캡처합니다.

main-2를 누르면 주소가 `.../rules/숫자`처럼 바뀝니다. 끝의 숫자는 규칙을 만들 때 GitHub가 자동으로 붙인 고유 번호입니다. 내용을 수정해도 번호는 그대로지만, 규칙을 삭제하고 새로 만들면 바뀝니다. 그래서 번호 대신 목록에서 이름으로 찾아갑니다.

</details>

📸 **캡처할 화면: 1-3에서 연 브라우저의 `Rulesets / main-2` 화면** — 위 표의 내용이 보이게 캡처합니다. 한 화면에 다 안 들어오면 브라우저를 축소(Mac `Cmd + -`, Windows `Ctrl + -`)합니다

- Mac: `Cmd + Shift + 4` 후 드래그
- Windows: `Win + Shift + S` 후 드래그하고 저장

⚠️ **Mac은 화면 오른쪽 아래의 작은 미리보기 이미지가 사라진 뒤(약 5초)** 아래 명령을 실행합니다. 사라져야 바탕화면에 저장됩니다.

캡처하고 **10분 안에** 실행:
```bash
cd ~/codyssey_b2_2
mkdir -p docs/images
SHOT="$(find ~/Desktop ~/Pictures ~/OneDrive -maxdepth 3 -name '*.png' -mmin -10 -exec ls -t {} + 2>/dev/null | head -1)"
echo "복사할 파일: $SHOT"
cp "$SHOT" docs/images/branch-protection.png
ls docs/images/branch-protection.png
```
- **성공:** `복사할 파일:` 뒤에 방금 캡처한 파일 이름이 나오고, 마지막 줄에 `docs/images/branch-protection.png`이 나옵니다.
- **다른 파일 이름이 나오거나 `No such file`이 나오면:** 다시 캡처하고 한 번 더 실행합니다. 새 캡처로 덮어써집니다.
- **Mac에서 폴더 접근을 허용할지 물으면:** **허용**을 누릅니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `mkdir -p docs/images` | 캡처를 넣을 폴더 만들기. 지금 있는 폴더가 기준이라 실제 위치는 `~/codyssey_b2_2/docs/images`. `-p` = 이미 있어도 오류 내지 않음 |
| `SHOT="$(…)"` | 괄호 안 명령의 결과(파일 이름)를 `SHOT`이라는 이름으로 기억 |
| `find … -name '*.png' -mmin -10` | 바탕화면·사진 폴더에서 최근 10분 안에 생긴 png 파일 찾기. `-maxdepth 3` = 3단계 하위 폴더까지만 |
| `-exec ls -t {} +` | 찾은 파일을 최신순으로 정렬. `-t` = time(시간순) |
| `2>/dev/null` | 없는 폴더에 대한 오류 메시지는 숨김 |
| `\| head -1` | 맨 위 1개, 즉 가장 최근 캡처만 고름 |
| `cp A B` | A 파일을 B라는 이름으로 복사. `cp` = copy. 원본 캡처는 바탕화면에 그대로 남음 |
| `ls 파일` | 파일이 있는지 확인. `ls` = list |

</details>

이 파일은 STEP 3에서 커밋합니다.

### 1-4. 팀원 확인

저장소 **Settings → Collaborators**에서 4명 모두 초대를 수락했는지 확인합니다. (캡처하지 않습니다)

---

<a id="step2"></a>
## STEP 2 · 🟥 이열형 — 이슈 3개 만들기 (공지판 포함)

⏳ **시작 조건:** STEP 1이 끝나면. **이때 다른 사람은 이슈·PR을 만들지 않습니다**


### 2-1. 공지판 이슈

**Issues → New issue**

제목:
```text
📢 진행 공지
```

본문 (아이디 4개는 실제 팀원 아이디가 맞는지 확인):
```text
@aha645 @balsamncedar @jin1732 @yerihanview
진행 상황은 이 이슈에 코멘트로 공지합니다. 오른쪽 Subscribe를 눌러 주세요.
할 일은 저장소의 docs/PLAN.md를 보고, 자기 STEP이 끝나면 아래 칸을 체크해 주세요.

- [ ] STEP 3 · 🟥 이열형 — 준비 PR 올리기 (계산기 뼈대 + 문서 틀)
- [ ] STEP 4 · 🟧 이경희 ↔ 🟥 이열형 — 준비 PR 리뷰 → 반영 → 머지
- [ ] STEP 5 · 🟧 이경희 → 🟨 함선우 → 🟩 손희진 → 🟦 우광택 — 순서대로 이슈 2개씩 만들기
- [ ] STEP 6 · 🟧 이경희 — 덧셈 함수 + amend 실습 📸
- [ ] STEP 7 · 🟨 함선우 — 뺄셈 함수 + reset 실습 📸
- [ ] STEP 8 · 🟩 손희진 — 곱셈 함수 + stash 실습 📸
- [ ] STEP 9 · 🟦 우광택 — 나눗셈 함수 + 일부러 잘못된 커밋 올리기
- [ ] STEP 10 · 🟨 함선우 ↔ 🟧 이경희 — 덧셈 함수 PR 리뷰 → 반영 → 머지(🟥 이열형)
- [ ] STEP 11 · 🟩 손희진 ↔ 🟨 함선우 — 뺄셈 함수 PR 리뷰 → 반영 → 머지(🟥 이열형)
- [ ] STEP 12 · 🟦 우광택 ↔ 🟩 손희진 — 곱셈 함수 PR 리뷰 → 반영 → 머지(🟥 이열형)
- [ ] STEP 13 · 🟥 이열형 ↔ 🟦 우광택 — 나눗셈 함수 PR 리뷰 → revert 실습 📸 → 머지
- [ ] STEP 14 · 🟥 이열형 — 3단계 시작 공지
- [ ] STEP 15 · 🟧 이경희 · 🟨 함선우 · 🟩 손희진 · 🟦 우광택 — 계산기 연결 PR 올리기 (동시에)
- [ ] STEP 16 · 🟨 함선우 ↔ 🟧 이경희 — 덧셈 연결 PR 리뷰 → 머지(🟥 이열형), 충돌 없음
- [ ] STEP 17 · 🟨 함선우 ↔ 🟩 손희진 — 충돌 #1 해결 📸 → 뺄셈 연결 PR 머지(🟥 이열형)
- [ ] STEP 18 · 🟩 손희진 ↔ 🟦 우광택 — 충돌 #2 해결 📸 → 곱셈 연결 PR 머지(🟥 이열형)
- [ ] STEP 19 · 🟦 우광택 ↔ 🟥 이열형 — 충돌 #3 해결 📸 → 나눗셈 연결 PR 머지(🟥 이열형)
- [ ] STEP 20 · 🟥 이열형 — 제출 정리 PR 올리기
- [ ] STEP 21 · 🟧 이경희 ↔ 🟥 이열형 — 마지막 확인 → 머지 → 제출 🎉
```

**Submit new issue** → 주소창 끝 숫자가 **11**인지 확인 → 오른쪽 아래 **Pin issue**

> 이 체크 칸은 클릭만 하면 표시됩니다. 체크가 안 된 첫 번째 줄이 지금 할 차례입니다.

### 2-2. 이슈 2개 더 만들기


**제목만 적고 본문은 비워 둡니다.** 아래 표의 위에서부터 한 개씩, 두 번 반복합니다.

1. **Issues → New issue**
2. 표의 제목을 **Title** 칸에 붙여넣기
3. **Submit new issue**를 누르고 주소창 끝 숫자가 표의 번호와 같은지 확인

| 순서 | 제목 | 번호 확인 |
|---|---|---|
| 1 | `[Calculator] 계산기 뼈대와 협업 문서 틀 만들기` | **#12** |
| 2 | `[Docs] 제출 인덱스와 git log 정리` | **#13** |

---

<a id="step3"></a>
## STEP 3 · 🟥 이열형 — 준비 PR 올리기 (계산기 뼈대 + 문서 틀)

⏳ **시작 조건:** STEP 2가 끝나면


### 3-1. 브랜치 만들기

```bash
cd ~/codyssey_b2_2
export N=12
git switch main
git pull
git switch -c feature/calculator-setup
echo "__pycache__/" > .gitignore
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `git switch -c 브랜치이름` | 새 브랜치를 만들고 바로 이동. `-c` = create(만들기) |
| `echo "…" > .gitignore` | Git이 무시할 목록을 만듦. `__pycache__/`는 파이썬이 자동으로 만드는 임시 폴더라 올릴 필요가 없음 |

</details>

### 3-2. 계산기 뼈대

```bash
mkdir -p src
cat > src/calculator.py << 'EOF'
"""4칙연산 계산기 (담당: 이열형)  실행: python3 -m src.calculator"""
OPERATIONS = {}
# ---- 연산 등록: 각 담당자가 이 아래에 2줄씩 추가 ----


if __name__ == '__main__':
    a = float(input('숫자1: '))
    op = input('연산자(+ - * /): ')
    b = float(input('숫자2: '))
    print(OPERATIONS[op](a, b))
EOF
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `mkdir -p src` | 코드를 넣을 `src` 폴더 만들기. `-p` = 이미 있어도 오류 내지 않음 |
| `cat > 파일 << 'EOF' … EOF` | 두 `EOF` 사이의 글을 그대로 파일에 저장. `>` = 파일에 쓰기(기존 내용은 덮어씀), `EOF` = 글의 끝 표시 |
| `OPERATIONS = {}` | 연산 기호와 함수를 짝지어 넣을 빈 사전(dict). 나중에 4명이 `+ - * /`를 등록함 |
| `if __name__ == '__main__':` | 이 파일을 직접 실행했을 때만 아래 코드를 실행 |
| `float(input('숫자1: '))` | 입력받은 글자를 소수로 바꿈. 그래서 2 + 3이 `5.0`으로 나옴 |
| `OPERATIONS[op](a, b)` | 입력한 기호에 맞는 함수를 꺼내 계산 |

</details>

### 3-3. 협업 규칙 문서

```bash
cat > docs/CONTRIBUTING.md << 'EOF'
# Contributing Guide

## 브랜치 전략 (GitHub Flow)
- `main`: 항상 실행되는 상태. 직접 push 금지, PR + 1명 승인 후 팀장(이열형)이 머지
- `feature/*`: 작업 브랜치. 이슈 1개 = 브랜치 1개 = PR 1개

GitHub Flow를 선택한 이유:
1. 브랜치가 main과 feature 두 종류뿐이라 처음 협업하는 팀도 쉽게 지킬 수 있다.
2. 모든 변경이 PR을 거쳐서 리뷰와 이슈 기록이 자동으로 남는다.
3. 작게 자주 머지하므로 충돌이 작고, 문제가 생기면 그 PR만 되돌리면 된다.

## 브랜치 이름
- `feature/<연산>-<작업>` 예) `feature/addition-function`, `feature/division-calculator`
- 연산: addition, subtraction, multiplication, division, calculator

## 커밋 메시지
- `feat:` 기능 추가 / `fix:` 버그 수정 / `docs:` 문서 / `refactor:` 구조 개선
- 예) `feat: 덧셈 함수 add 추가 (#15)`
- 금지: `update`, `fix`, `temp`, `wip`, `final`, `수정` 처럼 무엇을 왜 바꿨는지 모르는 메시지

## PR 규칙
- 본문에 `Closes #이슈번호`, What(무엇을) / Why(왜) / How(어떻게 확인했나)
- 리뷰어 1명 지정 → 승인 1개 → 팀장이 Create a merge commit으로 머지

## 코드 리뷰 규칙
- "LGTM"(Looks Good To Me = "제가 보기엔 좋아요")이나 "좋아요"만 쓰지 않는다
- 특정 줄에 질문·제안·위험 지적 중 1개 이상
- 작성자는 반영한 뒤 커밋 해시와 함께 답글을 단다

## 충돌이 나면
1. 팀장이 충돌 난 PR에 "충돌 해결 부탁" 코멘트
2. PR 작성자가 `git merge origin/main` → 충돌 표시 정리 → 실행 확인 → 커밋 → push
3. `docs/conflict-resolution.md`의 내 칸에 기록, 캡처는 `docs/images/`
EOF
```

### 3-4. 트러블슈팅 기록 틀

```bash
cat > docs/troubleshooting-log.md << 'EOF'
# Troubleshooting Log

| 시나리오 | 담당 | 바로가기 |
|---|---|---|
| git commit --amend | 이경희 | [보기](#ts-amend) |
| git reset --soft HEAD~1 | 함선우 | [보기](#ts-reset) |
| git stash / stash pop | 손희진 | [보기](#ts-stash) |
| git revert | 우광택(실행), 이열형(발견·확인) | [보기](#ts-revert) |

<a id="ts-amend"></a>
## 1. git commit --amend — 이경희

(이경희 작성 예정)

<a id="ts-reset"></a>
## 2. git reset --soft HEAD~1 — 함선우

(함선우 작성 예정)

<a id="ts-stash"></a>
## 3. git stash / git stash pop — 손희진

(손희진 작성 예정)

<a id="ts-revert"></a>
## 4. git revert — 우광택, 이열형

(우광택 작성 예정)
EOF
```

### 3-5. 충돌 기록 틀

```bash
cat > docs/conflict-resolution.md << 'EOF'
# Conflict Resolution Log

모든 충돌은 `src/calculator.py`의 "연산 등록" 위치(같은 줄)를 여러 명이 동시에 수정해서 생겼다.

| # | 해결한 사람 | 상대 | 바로가기 |
|---|---|---|---|
| 1 | 함선우 | 이경희 | [보기](#conflict-1) |
| 2 | 손희진 | 함선우 | [보기](#conflict-2) |
| 3 | 우광택 | 손희진 | [보기](#conflict-3) |

<a id="conflict-1"></a>
## 충돌 #1 — 함선우

(함선우 작성 예정)

<a id="conflict-2"></a>
## 충돌 #2 — 손희진

(손희진 작성 예정)

<a id="conflict-3"></a>
## 충돌 #3 — 우광택

(우광택 작성 예정)
EOF
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cat > 파일 << 'EOF' … EOF` | 두 `EOF` 사이의 글을 그대로 파일에 저장. `>` = 파일에 쓰기(기존 내용은 덮어씀), `EOF` = 글의 끝 표시 |
| `<a id="ts-amend"></a>` | README에서 링크를 누르면 바로 이 위치로 오게 하는 표시(앵커) |
| `(이경희 작성 예정)` | 나중에 각자의 명령어가 이 글자를 찾아 실제 기록으로 바꿈. 손으로 고치지 않기 |

</details>

### 3-6. 커밋하고 올리기

```bash
git add -A
git status --short
git commit -m "feat: 계산기 뼈대와 협업 문서 틀 추가 (#$N)"
git push -u origin feature/calculator-setup
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `git add -A` | 바뀐 파일을 전부 고름. `-A` = all |
| `git status --short` | 커밋에 들어갈 파일을 짧게 보기. `A` = 새 파일, `M` = 수정 |
| `git commit -m "메시지"` | 고른 파일을 하나의 기록으로 저장. `-m` = message(메시지) |
| `git push -u origin 브랜치이름` | 내 브랜치를 GitHub에 올림. `origin` = GitHub 저장소의 별명, `-u` = 연결을 기억해 다음부터 `git push`만 쳐도 되게 함 |

</details>

### 3-7. PR 만들기

([방법](#how-pr)) · Reviewers: **🟧 이경희** · 이 PR이 **#14**가 됩니다

제목:
```text
feat: 계산기 뼈대와 협업 문서 틀 추가
```

본문:
```text
Closes #12

## What
- src/calculator.py: 계산기 뼈대 (연산은 아직 없음)
- docs/CONTRIBUTING.md: 브랜치·커밋·PR·리뷰 규칙
- docs/troubleshooting-log.md: amend, reset, stash, revert 실습 기록 틀
- docs/conflict-resolution.md: 충돌 3건 기록 틀
- docs/images/branch-protection.png: main 보호 설정 캡처
- .gitignore: __pycache__ 제외
## Why
- 연산별 파일로 계산기를 만들고, 팀원이 기록할 자리를 미리 나누기 위해
## How
- python3 -m src.calculator 실행 시 숫자 입력을 받는지 확인 (연산 등록 전이라 계산은 아직 안 됨)
```

---

<a id="step4"></a>
## STEP 4 · 🟧 이경희 ↔ 🟥 이열형 — 준비 PR 리뷰 → 반영 → 머지

⏳ **시작 조건:** 준비 PR(#14)이 올라오면


### 4-1. 🟧 이경희: 리뷰

**코멘트 남기기**

1. **PR 열기:** 저장소 → **Pull requests** → **#14** `feat: 계산기 뼈대와 협업 문서 틀 추가`
2. **파일 찾기:** 위쪽 **Files changed** 탭 → `docs/CONTRIBUTING.md`
3. **줄 찾기:** 아래 줄에 마우스를 올리면 줄 번호 옆에 파란 **+** 가 나타납니다. 누릅니다.

   ```text
   - `feat:` 기능 추가 / `fix:` 버그 수정 / `docs:` 문서 / `refactor:` 구조 개선
   ```

4. **코멘트 쓰기:** 열린 칸에 적습니다. 아래는 예시이니 자기 말로 바꿔 써도 됩니다.

   ```text
   커밋 타입에 테스트 추가용 test: 도 넣으면 좋겠습니다.
   ```

5. **Start a review**를 누릅니다. 아직은 나에게만 보입니다.
6. **리뷰 보내기:** 오른쪽 위 **Review changes**(또는 **Submit review**) → **Comment** 선택 → **Submit review**. 이제 🟥 이열형에게 보입니다.

**Approve는 아직 누르지 않습니다.** 🟥 이열형의 답글을 확인한 뒤에 누릅니다.

### 4-2. 🟥 이열형: 리뷰 내용 반영

```bash
cd ~/codyssey_b2_2
export N=12
git switch feature/calculator-setup
python3 - << 'EOF'
p = 'docs/CONTRIBUTING.md'
s = open(p, encoding='utf-8').read()
s = s.replace('/ `refactor:` 구조 개선', '/ `refactor:` 구조 개선 / `test:` 테스트')
open(p, 'w', encoding='utf-8').write(s)
EOF
git commit -am "docs: 커밋 타입에 test 추가 (리뷰 반영) (#$N)"
git push
git log --oneline -1
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `s.replace('A', 'B')` | 문서에서 A를 찾아 B로 바꿈 |
| `git commit -am "메시지"` | **전에 커밋한 적 있는 파일**의 수정 내용만 자동으로 골라 커밋. `-a` = 그런 파일을 모두 고름, `-m` = message(메시지). 새로 만든 파일은 고르지 않으므로, 새 파일이 있으면 `git add 파일` 후 `git commit -m`을 사용 |
| `git push` | 새 커밋을 GitHub에 올림. 이미 만든 PR에 자동으로 추가됨 |
| `git log --oneline -1` | 커밋 기록 보기. `--oneline` = 한 줄로 짧게, `-1` = 최근 1개만. 맨 앞 7글자가 커밋 해시(커밋의 고유 번호) |

</details>

`git push`를 하면 이미 열려 있는 PR에 수정 내용이 **자동으로 추가**됩니다. PR을 새로 만들지 않습니다.

**이제 답글을 답니다.**

1. **터미널에서 커밋 해시 복사:** 방금 실행한 명령의 **마지막 줄**에서 맨 앞 7글자를 복사합니다. (아래는 예시이고, 실제 값은 다릅니다)

   ```text
   7b92a9a docs: 커밋 타입에 test 추가 (리뷰 반영) (#12)
   ```

   여기서는 `7b92a9a`입니다.
2. **웹에서 PR 열기:** 저장소 → **Pull requests** → **#14** `feat: 계산기 뼈대와 협업 문서 틀 추가`
3. **코멘트 찾기:** **Conversation** 탭을 아래로 내려 🟧 이경희의 코멘트를 찾습니다.
4. **답글 쓰기:** 그 코멘트 바로 아래 **Reply...** 칸에 적고 **Comment**를 누릅니다. 해시는 복사한 값으로 바꿉니다.

   ```text
   반영했습니다 (커밋 7b92a9a)
   ```


여기까지가 내 차례입니다. **Resolve conversation**은 누르지 않습니다. 리뷰어(🟧 이경희)가 확인한 뒤 누릅니다.

답글의 해시는 자동으로 링크가 되어, 누르면 수정한 내용이 보입니다.

### 4-3. 🟧 이경희: 승인

1. 작성자가 답글을 달면 알림이 옵니다. 프로필 사진 왼쪽 **📥** 아이콘에서 알림을 눌러 PR을 엽니다. PR을 이미 열어 두었다면 **새로고침**합니다. (Mac `Cmd + R` / Windows `F5`)
2. **Conversation** 탭에서 내 코멘트의 답글을 찾아 **커밋 해시**를 누릅니다. 이번에 고친 부분만 보입니다. (빨간 줄 = 전, 초록 줄 = 후)
3. 제대로 고쳐졌으면 PR로 돌아와 내 코멘트 아래 **Resolve conversation**을 누릅니다.
4. **Files changed** 탭 → 오른쪽 위 **Review changes**(또는 **Submit review**) → **Approve** 선택 → **Submit review**

> 고친 줄에 단 코멘트에는 **Outdated**라고 표시될 수 있습니다. 코멘트를 단 뒤에 그 줄이 바뀌었다는 뜻이니 정상입니다.

### 4-4. 🟥 이열형: 머지

[머지 방법](#how-merge)대로 머지합니다. 그다음 **📢 진행 공지** 이슈에 코멘트:
```text
준비 PR 머지 완료! 이제 STEP 5입니다.
이경희 → 함선우 → 손희진 → 우광택 순서로 이슈를 2개씩 만들어 주세요.
앞 사람이 여기에 코멘트를 달면 다음 사람 차례입니다.
```

---

<a id="step5"></a>
## STEP 5 · 🟧 이경희 → 🟨 함선우 → 🟩 손희진 → 🟦 우광택 — 순서대로 이슈 2개씩 만들기

⏳ **시작 조건:** 이열형의 "준비 PR 머지 완료" 공지가 올라오면 이경희부터


자기 줄만 하면 됩니다. 이슈는 **제목만 적고 본문은 비워 둡니다.** **Issues → New issue**에서 첫 번째 이슈를 만들고, 이어서 두 번째 이슈를 만든 뒤 📢 진행 공지에 코멘트를 답니다.

| 순서 | 담당 | 첫 번째 이슈 제목 | 번호 | 두 번째 이슈 제목 | 번호 | 📢 공지 코멘트 |
|---|---|---|---|---|---|---|
| 1 | 🟧 이경희 | `[Addition] 덧셈 함수 add 추가` | **#15** | `[Addition] 계산기에 + 연결` | **#16** | `이슈 #15, #16 만들었습니다. 함선우님 차례입니다` |
| 2 | 🟨 함선우 | `[Subtraction] 뺄셈 함수 subtract 추가` | **#17** | `[Subtraction] 계산기에 - 연결` | **#18** | `이슈 #17, #18 만들었습니다. 손희진님 차례입니다` |
| 3 | 🟩 손희진 | `[Multiplication] 곱셈 함수 multiply 추가` | **#19** | `[Multiplication] 계산기에 * 연결` | **#20** | `이슈 #19, #20 만들었습니다. 우광택님 차례입니다` |
| 4 | 🟦 우광택 | `[Division] 나눗셈 함수 divide 추가` | **#21** | `[Division] 계산기에 / 연결` | **#22** | `이슈 #21, #22 만들었습니다. 이슈 만들기 끝! 모두 함수 작업을 시작해 주세요` |

주소창 끝 숫자(`.../issues/15`)가 표의 번호와 같은지 확인합니다. 다르면 [번호가 다를 때](#numbers)를 봅니다.

---

<a id="step6"></a>
## STEP 6 · 🟧 이경희 — 덧셈 함수 + amend 실습 📸

⏳ **시작 조건:** 우광택의 "이슈 만들기 끝" 공지가 올라오면

⏩ STEP 6~9는 네 사람이 **동시에** 해도 됩니다.


### 6-1. 함수 만들기

```bash
cd ~/codyssey_b2_2
export N=15
git switch main
git pull
git switch -c feature/addition-function
cat > src/addition_utils.py << 'EOF'
def add(a, b):
    """덧셈. 예) add(2, 3) -> 5"""
    return a + b
EOF
python3 -c "from src.addition_utils import add; print(add(2, 3))"
```
`5`가 나오면 성공입니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `git switch -c 브랜치이름` | 새 브랜치를 만들고 바로 이동. `-c` = create(만들기) |
| `cat > 파일 << 'EOF' … EOF` | 두 `EOF` 사이의 글을 그대로 파일에 저장. `>` = 파일에 쓰기(기존 내용은 덮어씀), `EOF` = 글의 끝 표시 |
| `def 함수(a, b): … return …` | 두 값을 받아 계산 결과를 돌려주는 함수. `"""…"""`는 사용 예시를 적는 설명글(docstring) |
| `python3 -c "코드"` | 따옴표 안의 파이썬 코드를 바로 실행. `-c` = command. 함수가 잘 되는지 확인하는 용도 |

</details>

### 6-2. amend 실습

일부러 나쁜 메시지로 커밋한 뒤 고칩니다.
```bash
git add src/addition_utils.py
git commit -m "update"
echo "===== amend 전 =====" && git log --oneline -1
export BEFORE="$(git log --oneline -1)"
git commit --amend -m "feat: 덧셈 함수 add 추가 (#$N)"
echo "===== amend 후 =====" && git log --oneline -1
export AFTER="$(git log --oneline -1)"
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `git add 파일` | 커밋에 넣을 파일을 고름 (스테이징) |
| `git commit -m "update"` | 일부러 규칙을 어긴 메시지로 커밋 (무엇을 바꿨는지 알 수 없음) |
| `echo "===== … ====="` | 화면에 글자를 출력. 캡처할 때 구분하기 쉽게 하는 제목 |
| `A && B` | A가 성공하면 이어서 B를 실행 |
| `git log --oneline -1` | 커밋 기록 보기. `--oneline` = 한 줄로 짧게, `-1` = 최근 1개만. 맨 앞 7글자가 커밋 해시(커밋의 고유 번호) |
| `export BEFORE="$(명령)"` | 명령의 결과를 `BEFORE`라는 이름으로 기억. 6-3에서 기록 문서에 자동으로 들어감 |
| `git commit --amend -m "…"` | **가장 최근 커밋**을 새 메시지로 고쳐 씀. `--amend` = 수정하다. 커밋 해시도 새로 바뀜. push 전에만 사용 |

</details>

📸 **캡처할 화면: 방금 명령어를 실행한 터미널 창** — "amend 전"과 "amend 후"가 모두 보이게

- Mac: `Cmd + Shift + 4` 후 드래그
- Windows: `Win + Shift + S` 후 드래그하고 저장

⚠️ **Mac은 화면 오른쪽 아래의 작은 미리보기 이미지가 사라진 뒤(약 5초)** 아래 명령을 실행합니다. 사라져야 바탕화면에 저장됩니다.

캡처하고 **10분 안에** 실행:
```bash
cd ~/codyssey_b2_2
mkdir -p docs/images
SHOT="$(find ~/Desktop ~/Pictures ~/OneDrive -maxdepth 3 -name '*.png' -mmin -10 -exec ls -t {} + 2>/dev/null | head -1)"
echo "복사할 파일: $SHOT"
cp "$SHOT" docs/images/amend.png
ls docs/images/amend.png
```
- **성공:** `복사할 파일:` 뒤에 방금 캡처한 파일 이름이 나오고, 마지막 줄에 `docs/images/amend.png`이 나옵니다.
- **다른 파일 이름이 나오거나 `No such file`이 나오면:** 다시 캡처하고 한 번 더 실행합니다. 새 캡처로 덮어써집니다.
- **Mac에서 폴더 접근을 허용할지 물으면:** **허용**을 누릅니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `mkdir -p docs/images` | 캡처를 넣을 폴더 만들기. 지금 있는 폴더가 기준이라 실제 위치는 `~/codyssey_b2_2/docs/images`. `-p` = 이미 있어도 오류 내지 않음 |
| `SHOT="$(…)"` | 괄호 안 명령의 결과(파일 이름)를 `SHOT`이라는 이름으로 기억 |
| `find … -name '*.png' -mmin -10` | 바탕화면·사진 폴더에서 최근 10분 안에 생긴 png 파일 찾기. `-maxdepth 3` = 3단계 하위 폴더까지만 |
| `-exec ls -t {} +` | 찾은 파일을 최신순으로 정렬. `-t` = time(시간순) |
| `2>/dev/null` | 없는 폴더에 대한 오류 메시지는 숨김 |
| `\| head -1` | 맨 위 1개, 즉 가장 최근 캡처만 고름 |
| `cp A B` | A 파일을 B라는 이름으로 복사. `cp` = copy. 원본 캡처는 바탕화면에 그대로 남음 |
| `ls 파일` | 파일이 있는지 확인. `ls` = list |

</details>

### 6-3. 📝 기록 자동 작성 → push

(통째로 복사)
````bash
python3 - << 'EOF'
import os
p = 'docs/troubleshooting-log.md'
s = open(p, encoding='utf-8').read()
s = s.replace('(이경희 작성 예정)', f"""- 참여자: 이경희
- 상황: 덧셈 함수를 커밋하면서 메시지를 `update`로 써서 커밋 규칙을 어김 (push 전)
- 명령: `git commit --amend -m "feat: 덧셈 함수 add 추가 (#{os.environ['N']})"`
- 결과: `{os.environ['BEFORE']}` → `{os.environ['AFTER']}` (커밋 해시가 새로 바뀜)
- 증거: ![amend](images/amend.png)
- 주의: push 전에만 사용한다. push 후에 amend 하면 force push가 필요해 팀원 기록과 어긋난다
- 왜: 가장 최근 커밋의 메시지만 틀렸을 때 가장 간단한 방법이라서""")
open(p, 'w', encoding='utf-8').write(s)
EOF
git add docs/troubleshooting-log.md docs/images/amend.png
git commit -m "docs: commit --amend 실습 기록 (#$N)"
git push -u origin feature/addition-function
````
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `s.replace('(… 작성 예정)', …)` | 기록 문서에서 내 자리 표시를 찾아 실제 기록으로 바꿈 |
| `os.environ['이름']` | 위에서 `export`로 기억해 둔 값을 꺼내 기록에 넣음 |
| `git add 파일` | 커밋에 넣을 파일을 고름 (스테이징) |
| `git commit -m "메시지"` | 고른 파일을 하나의 기록으로 저장. `-m` = message(메시지) |
| `git push -u origin 브랜치이름` | 내 브랜치를 GitHub에 올림. `origin` = GitHub 저장소의 별명, `-u` = 연결을 기억해 다음부터 `git push`만 쳐도 되게 함 |

</details>

### 6-4. PR 만들기

([방법](#how-pr)) · Reviewers: **🟨 함선우**

제목:
```text
feat: 덧셈 함수 add 추가
```

본문:
```text
Closes #15

## What
- src/addition_utils.py에 add 함수 추가, amend 실습 기록
## Why
- 계산기 덧셈 담당
## How
- add(2, 3) 실행 → 5 확인
```

---

<a id="step7"></a>
## STEP 7 · 🟨 함선우 — 뺄셈 함수 + reset 실습 📸

⏳ **시작 조건:** 우광택의 "이슈 만들기 끝" 공지가 올라오면

⏩ STEP 6~9는 네 사람이 **동시에** 해도 됩니다.


### 7-1. 함수 만들기

```bash
cd ~/codyssey_b2_2
export N=17
git switch main
git pull
git switch -c feature/subtraction-function
cat > src/subtraction_utils.py << 'EOF'
def subtract(a, b):
    """뺄셈. 예) subtract(5, 3) -> 2"""
    return a - b
EOF
python3 -c "from src.subtraction_utils import subtract; print(subtract(5, 3))"
```
`2`가 나오면 성공입니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `git switch -c 브랜치이름` | 새 브랜치를 만들고 바로 이동. `-c` = create(만들기) |
| `cat > 파일 << 'EOF' … EOF` | 두 `EOF` 사이의 글을 그대로 파일에 저장. `>` = 파일에 쓰기(기존 내용은 덮어씀), `EOF` = 글의 끝 표시 |
| `def 함수(a, b): … return …` | 두 값을 받아 계산 결과를 돌려주는 함수. `"""…"""`는 사용 예시를 적는 설명글(docstring) |
| `python3 -c "코드"` | 따옴표 안의 파이썬 코드를 바로 실행. `-c` = command. 함수가 잘 되는지 확인하는 용도 |

</details>

### 7-2. reset 실습

개인 메모까지 커밋한 실수를 되돌립니다.
```bash
echo "개인 메모" > memo.txt
git add .
git commit -m "feat: 뺄셈 함수 subtract 추가 (#$N)"
echo "===== reset 전 =====" && git show --stat --format="%h %s" HEAD
export BEFORE="$(git show --stat --format='%h %s' HEAD)"
git reset --soft HEAD~1
git restore --staged memo.txt
rm memo.txt
git commit -m "feat: 뺄셈 함수 subtract 추가 (#$N)"
echo "===== reset 후 =====" && git show --stat --format="%h %s" HEAD
export AFTER="$(git show --stat --format='%h %s' HEAD)"
```
reset 전에는 `memo.txt`가 있고, reset 후에는 `subtraction_utils.py`만 있으면 성공입니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `git add .` | 현재 폴더의 바뀐 파일을 전부 고름. `.` = 현재 폴더. 그래서 memo.txt까지 들어가는 실수가 생김 |
| `git show --stat --format="%h %s" HEAD` | 최근 커밋 보기. `--stat` = 바뀐 파일 목록, `%h` = 짧은 해시, `%s` = 메시지, `HEAD` = 지금 있는 최신 커밋 |
| `export BEFORE="$(명령)"` | 명령의 결과를 기억해 두었다가 기록에 넣음 |
| `git reset --soft HEAD~1` | 최근 커밋 1개를 취소. `HEAD~1` = 한 단계 전 커밋, `--soft` = 파일 내용은 그대로 둠 (`--hard`는 내용까지 지워서 위험) |
| `git restore --staged memo.txt` | memo.txt만 커밋할 목록에서 뺌. `--staged` = 고른 목록에서만 빼고 파일은 남김 |
| `rm memo.txt` | 파일 삭제. `rm` = remove |

</details>

📸 **캡처할 화면: 방금 명령어를 실행한 터미널 창** — "reset 전"과 "reset 후"가 모두 보이게

- Mac: `Cmd + Shift + 4` 후 드래그
- Windows: `Win + Shift + S` 후 드래그하고 저장

⚠️ **Mac은 화면 오른쪽 아래의 작은 미리보기 이미지가 사라진 뒤(약 5초)** 아래 명령을 실행합니다. 사라져야 바탕화면에 저장됩니다.

캡처하고 **10분 안에** 실행:
```bash
cd ~/codyssey_b2_2
mkdir -p docs/images
SHOT="$(find ~/Desktop ~/Pictures ~/OneDrive -maxdepth 3 -name '*.png' -mmin -10 -exec ls -t {} + 2>/dev/null | head -1)"
echo "복사할 파일: $SHOT"
cp "$SHOT" docs/images/reset.png
ls docs/images/reset.png
```
- **성공:** `복사할 파일:` 뒤에 방금 캡처한 파일 이름이 나오고, 마지막 줄에 `docs/images/reset.png`이 나옵니다.
- **다른 파일 이름이 나오거나 `No such file`이 나오면:** 다시 캡처하고 한 번 더 실행합니다. 새 캡처로 덮어써집니다.
- **Mac에서 폴더 접근을 허용할지 물으면:** **허용**을 누릅니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `mkdir -p docs/images` | 캡처를 넣을 폴더 만들기. 지금 있는 폴더가 기준이라 실제 위치는 `~/codyssey_b2_2/docs/images`. `-p` = 이미 있어도 오류 내지 않음 |
| `SHOT="$(…)"` | 괄호 안 명령의 결과(파일 이름)를 `SHOT`이라는 이름으로 기억 |
| `find … -name '*.png' -mmin -10` | 바탕화면·사진 폴더에서 최근 10분 안에 생긴 png 파일 찾기. `-maxdepth 3` = 3단계 하위 폴더까지만 |
| `-exec ls -t {} +` | 찾은 파일을 최신순으로 정렬. `-t` = time(시간순) |
| `2>/dev/null` | 없는 폴더에 대한 오류 메시지는 숨김 |
| `\| head -1` | 맨 위 1개, 즉 가장 최근 캡처만 고름 |
| `cp A B` | A 파일을 B라는 이름으로 복사. `cp` = copy. 원본 캡처는 바탕화면에 그대로 남음 |
| `ls 파일` | 파일이 있는지 확인. `ls` = list |

</details>

### 7-3. 📝 기록 자동 작성 → push

(통째로 복사)
````bash
python3 - << 'EOF'
import os
p = 'docs/troubleshooting-log.md'
s = open(p, encoding='utf-8').read()
s = s.replace('(함선우 작성 예정)', f"""- 참여자: 함선우
- 상황: `git add .`로 개인 메모(memo.txt)까지 커밋함 (push 전)
- 명령: `git reset --soft HEAD~1` → `git restore --staged memo.txt` → 다시 커밋
- 결과 (reset 전):

```txt
{os.environ['BEFORE']}
```

- 결과 (reset 후):

```txt
{os.environ['AFTER']}
```

- 증거: ![reset](images/reset.png)
- 주의: push 후에는 reset 대신 revert를 써야 한다 (force push 금지)
- 왜: --soft는 작업 내용을 잃지 않고 커밋만 취소한다 (--hard는 변경까지 지워져 위험)""")
open(p, 'w', encoding='utf-8').write(s)
EOF
git add docs/troubleshooting-log.md docs/images/reset.png
git commit -m "docs: reset --soft 실습 기록 (#$N)"
git push -u origin feature/subtraction-function
````
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `s.replace('(… 작성 예정)', …)` | 기록 문서에서 내 자리 표시를 찾아 실제 기록으로 바꿈 |
| `os.environ['이름']` | 위에서 `export`로 기억해 둔 값을 꺼내 기록에 넣음 |
| `git add 파일` | 커밋에 넣을 파일을 고름 (스테이징) |
| `git commit -m "메시지"` | 고른 파일을 하나의 기록으로 저장. `-m` = message(메시지) |
| `git push -u origin 브랜치이름` | 내 브랜치를 GitHub에 올림. `origin` = GitHub 저장소의 별명, `-u` = 연결을 기억해 다음부터 `git push`만 쳐도 되게 함 |

</details>

### 7-4. PR 만들기

([방법](#how-pr)) · Reviewers: **🟩 손희진**

제목:
```text
feat: 뺄셈 함수 subtract 추가
```

본문:
```text
Closes #17

## What
- src/subtraction_utils.py에 subtract 함수 추가, reset --soft 실습 기록
## Why
- 계산기 뺄셈 담당
## How
- subtract(5, 3) 실행 → 2 확인
```

---

<a id="step8"></a>
## STEP 8 · 🟩 손희진 — 곱셈 함수 + stash 실습 📸

⏳ **시작 조건:** 우광택의 "이슈 만들기 끝" 공지가 올라오면

⏩ STEP 6~9는 네 사람이 **동시에** 해도 됩니다.


### 8-1. 함수 만들기

(아직 커밋하지 않습니다)
```bash
cd ~/codyssey_b2_2
export N=19
git switch main
git pull
git switch -c feature/multiplication-function
cat > src/multiplication_utils.py << 'EOF'
def multiply(a, b):
    """곱셈. 예) multiply(3, 4) -> 12"""
    return a * b
EOF
python3 -c "from src.multiplication_utils import multiply; print(multiply(3, 4))"
```
`12`가 나오면 성공입니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `git switch -c 브랜치이름` | 새 브랜치를 만들고 바로 이동. `-c` = create(만들기) |
| `cat > 파일 << 'EOF' … EOF` | 두 `EOF` 사이의 글을 그대로 파일에 저장. `>` = 파일에 쓰기(기존 내용은 덮어씀), `EOF` = 글의 끝 표시 |
| `def 함수(a, b): … return …` | 두 값을 받아 계산 결과를 돌려주는 함수. `"""…"""`는 사용 예시를 적는 설명글(docstring) |
| `python3 -c "코드"` | 따옴표 안의 파이썬 코드를 바로 실행. `-c` = command. 함수가 잘 되는지 확인하는 용도 |

</details>

### 8-2. stash 실습

작성 중인 파일을 잠시 보관하고 main에 다녀옵니다.
```bash
echo "===== stash 전 =====" && git status --short
export S1="$(git status --short)"
git stash -u
echo "===== stash 후 =====" && git stash list && git status --short
export S2="$(git stash list)"
git switch main
git pull
git switch feature/multiplication-function
git stash pop
echo "===== pop 후 =====" && git status --short
export S3="$(git status --short)"
```
마지막에 `?? src/multiplication_utils.py`가 다시 보이면 성공입니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `git status --short` | 바뀐 파일을 짧게 보기. `??` = Git이 아직 모르는 새 파일 |
| `export S1="$(명령)"` | 명령의 결과를 기억해 두었다가 기록에 넣음 |
| `git stash -u` | 작업 중인 내용을 임시 보관함에 넣고 폴더를 깨끗하게 함. `-u` = untracked(새 파일)도 포함 |
| `git stash list` | 보관함 목록 보기. `stash@{0}` = 가장 최근에 보관한 것 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `git stash pop` | 보관한 내용을 다시 꺼내고 보관함에서는 지움 |

</details>

📸 **캡처할 화면: 방금 명령어를 실행한 터미널 창** — "stash 전", "stash 후", "pop 후"가 모두 보이게

- Mac: `Cmd + Shift + 4` 후 드래그
- Windows: `Win + Shift + S` 후 드래그하고 저장

⚠️ **Mac은 화면 오른쪽 아래의 작은 미리보기 이미지가 사라진 뒤(약 5초)** 아래 명령을 실행합니다. 사라져야 바탕화면에 저장됩니다.

캡처하고 **10분 안에** 실행:
```bash
cd ~/codyssey_b2_2
mkdir -p docs/images
SHOT="$(find ~/Desktop ~/Pictures ~/OneDrive -maxdepth 3 -name '*.png' -mmin -10 -exec ls -t {} + 2>/dev/null | head -1)"
echo "복사할 파일: $SHOT"
cp "$SHOT" docs/images/stash.png
ls docs/images/stash.png
```
- **성공:** `복사할 파일:` 뒤에 방금 캡처한 파일 이름이 나오고, 마지막 줄에 `docs/images/stash.png`이 나옵니다.
- **다른 파일 이름이 나오거나 `No such file`이 나오면:** 다시 캡처하고 한 번 더 실행합니다. 새 캡처로 덮어써집니다.
- **Mac에서 폴더 접근을 허용할지 물으면:** **허용**을 누릅니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `mkdir -p docs/images` | 캡처를 넣을 폴더 만들기. 지금 있는 폴더가 기준이라 실제 위치는 `~/codyssey_b2_2/docs/images`. `-p` = 이미 있어도 오류 내지 않음 |
| `SHOT="$(…)"` | 괄호 안 명령의 결과(파일 이름)를 `SHOT`이라는 이름으로 기억 |
| `find … -name '*.png' -mmin -10` | 바탕화면·사진 폴더에서 최근 10분 안에 생긴 png 파일 찾기. `-maxdepth 3` = 3단계 하위 폴더까지만 |
| `-exec ls -t {} +` | 찾은 파일을 최신순으로 정렬. `-t` = time(시간순) |
| `2>/dev/null` | 없는 폴더에 대한 오류 메시지는 숨김 |
| `\| head -1` | 맨 위 1개, 즉 가장 최근 캡처만 고름 |
| `cp A B` | A 파일을 B라는 이름으로 복사. `cp` = copy. 원본 캡처는 바탕화면에 그대로 남음 |
| `ls 파일` | 파일이 있는지 확인. `ls` = list |

</details>

### 8-3. 📝 기록 자동 작성 → push

(통째로 복사)
````bash
python3 - << 'EOF'
import os
p = 'docs/troubleshooting-log.md'
s = open(p, encoding='utf-8').read()
s = s.replace('(손희진 작성 예정)', f"""- 참여자: 손희진
- 상황: 곱셈 파일을 커밋하기 전에 main 최신 내용을 받으러 브랜치를 옮겨야 함
- 명령: `git stash -u` → `git switch main` → `git pull` → 다시 내 브랜치 → `git stash pop`
- 결과:

```txt
[stash 전]
{os.environ['S1']}
[stash 후 - stash list]
{os.environ['S2']}
[pop 후]
{os.environ['S3']}
```

- 증거: ![stash](images/stash.png)
- 주의: 새 파일은 `-u` 없이 stash하면 보관되지 않는다. pop 중 충돌이 나면 stash가 남으니 해결 후 `git stash drop`
- 왜: `wip` 같은 의미 없는 임시 커밋 없이 작업을 잠시 보관할 수 있어서""")
open(p, 'w', encoding='utf-8').write(s)
EOF
git add src/multiplication_utils.py docs/troubleshooting-log.md docs/images/stash.png
git commit -m "feat: 곱셈 함수 multiply 추가 및 stash 실습 기록 (#$N)"
git push -u origin feature/multiplication-function
````
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `s.replace('(… 작성 예정)', …)` | 기록 문서에서 내 자리 표시를 찾아 실제 기록으로 바꿈 |
| `os.environ['이름']` | 위에서 `export`로 기억해 둔 값을 꺼내 기록에 넣음 |
| `git add 파일` | 커밋에 넣을 파일을 고름 (스테이징) |
| `git commit -m "메시지"` | 고른 파일을 하나의 기록으로 저장. `-m` = message(메시지) |
| `git push -u origin 브랜치이름` | 내 브랜치를 GitHub에 올림. `origin` = GitHub 저장소의 별명, `-u` = 연결을 기억해 다음부터 `git push`만 쳐도 되게 함 |

</details>

### 8-4. PR 만들기

([방법](#how-pr)) · Reviewers: **🟦 우광택**

제목:
```text
feat: 곱셈 함수 multiply 추가
```

본문:
```text
Closes #19

## What
- src/multiplication_utils.py에 multiply 함수 추가, stash 실습 기록
## Why
- 계산기 곱셈 담당
## How
- multiply(3, 4) 실행 → 12 확인
```

---

<a id="step9"></a>
## STEP 9 · 🟦 우광택 — 나눗셈 함수 + 일부러 잘못된 커밋 올리기

⏳ **시작 조건:** 우광택의 "이슈 만들기 끝" 공지가 올라오면

⏩ STEP 6~9는 네 사람이 **동시에** 해도 됩니다.


### 9-1. 함수 만들고 올리기

```bash
cd ~/codyssey_b2_2
export N=21
git switch main
git pull
git switch -c feature/division-function
cat > src/division_utils.py << 'EOF'
def divide(a, b):
    """나눗셈. 예) divide(10, 4) -> 2.5"""
    return a / b
EOF
python3 -c "from src.division_utils import divide; print(divide(10, 4))"
git add src/division_utils.py
git commit -m "feat: 나눗셈 함수 divide 추가 (#$N)"
git push -u origin feature/division-function
```
`2.5`가 나오면 성공입니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `git switch -c 브랜치이름` | 새 브랜치를 만들고 바로 이동. `-c` = create(만들기) |
| `cat > 파일 << 'EOF' … EOF` | 두 `EOF` 사이의 글을 그대로 파일에 저장. `>` = 파일에 쓰기(기존 내용은 덮어씀), `EOF` = 글의 끝 표시 |
| `def 함수(a, b): … return …` | 두 값을 받아 계산 결과를 돌려주는 함수. `"""…"""`는 사용 예시를 적는 설명글(docstring) |
| `python3 -c "코드"` | 따옴표 안의 파이썬 코드를 바로 실행. `-c` = command. 함수가 잘 되는지 확인하는 용도 |
| `git add 파일` | 커밋에 넣을 파일을 고름 (스테이징) |
| `git commit -m "메시지"` | 고른 파일을 하나의 기록으로 저장. `-m` = message(메시지) |
| `git push -u origin 브랜치이름` | 내 브랜치를 GitHub에 올림. `origin` = GitHub 저장소의 별명, `-u` = 연결을 기억해 다음부터 `git push`만 쳐도 되게 함 |

</details>

### 9-2. 일부러 잘못된 커밋 올리기

(STEP 13에서 `git revert`로 되돌립니다)
```bash
cat > src/division_utils.py << 'EOF'
def divide(a, b):
    """나눗셈. 예) divide(10, 4) -> 2.5"""
    return a // b
EOF
git commit -am "refactor: divide를 정수 나눗셈으로 변경 (#$N)"
git push
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cat > 파일 << 'EOF' … EOF` | 두 `EOF` 사이의 글을 그대로 파일에 저장. `>` = 파일에 쓰기(기존 내용은 덮어씀), `EOF` = 글의 끝 표시 |
| `a // b` | 몫만 구하는 정수 나눗셈이라 10 // 4 = 2. 올바른 나눗셈은 `a / b` = 2.5 |
| `git commit -am "메시지"` | **전에 커밋한 적 있는 파일**의 수정 내용만 자동으로 골라 커밋. `-a` = 그런 파일을 모두 고름, `-m` = message(메시지). 새로 만든 파일은 고르지 않으므로, 새 파일이 있으면 `git add 파일` 후 `git commit -m`을 사용 |
| `git push` | 새 커밋을 GitHub에 올림. 이미 만든 PR에 자동으로 추가됨 |

</details>

### 9-3. PR 만들기

([방법](#how-pr)) · Reviewers: **🟥 이열형**

제목:
```text
feat: 나눗셈 함수 divide 추가
```

본문:
```text
Closes #21

## What
- src/division_utils.py에 divide 함수 추가, revert 실습 기록
## Why
- 계산기 나눗셈 담당
## How
- divide(10, 4) 실행 → 2.5 확인
```

---

<a id="step10"></a>
## STEP 10 · 🟨 함선우 ↔ 🟧 이경희 — 덧셈 함수 PR 리뷰 → 반영 → 머지(🟥 이열형)

⏳ **시작 조건:** 이경희가 덧셈 함수 PR을 올리면

⏩ STEP 10~13은 PR이 올라온 것부터 **동시에** 해도 됩니다.


### 10-1. 🟨 함선우: 리뷰

**코멘트 남기기**

1. **PR 열기:** 저장소 → **Pull requests** → `feat: 덧셈 함수 add 추가`
2. **파일 찾기:** 위쪽 **Files changed** 탭 → `src/addition_utils.py`
3. **줄 찾기:** 아래 줄에 마우스를 올리면 줄 번호 옆에 파란 **+** 가 나타납니다. 누릅니다.

   ```text
   """덧셈. 예) add(2, 3) -> 5"""
   ```

4. **코멘트 쓰기:** 열린 칸에 적습니다. 아래는 예시이니 자기 말로 바꿔 써도 됩니다.

   ```text
   소수 예시(add(0.5, 1) -> 1.5)도 넣으면 사용법이 더 잘 보일 것 같아요.
   ```

5. **Start a review**를 누릅니다. 아직은 나에게만 보입니다.
6. **리뷰 보내기:** 오른쪽 위 **Review changes**(또는 **Submit review**) → **Comment** 선택 → **Submit review**. 이제 🟧 이경희에게 보입니다.

**Approve는 아직 누르지 않습니다.** 🟧 이경희의 답글을 확인한 뒤에 누릅니다.

### 10-2. 🟧 이경희: 리뷰 내용 반영

```bash
cd ~/codyssey_b2_2
export N=15
git switch feature/addition-function
cat > src/addition_utils.py << 'EOF'
def add(a, b):
    """덧셈. 예) add(2, 3) -> 5, add(0.5, 1) -> 1.5"""
    return a + b
EOF
git commit -am "docs: add 예시에 소수 추가 (리뷰 반영) (#$N)"
git push
git log --oneline -1
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `cat > 파일 << 'EOF' … EOF` | 두 `EOF` 사이의 글을 그대로 파일에 저장. `>` = 파일에 쓰기(기존 내용은 덮어씀), `EOF` = 글의 끝 표시 |
| `git commit -am "메시지"` | **전에 커밋한 적 있는 파일**의 수정 내용만 자동으로 골라 커밋. `-a` = 그런 파일을 모두 고름, `-m` = message(메시지). 새로 만든 파일은 고르지 않으므로, 새 파일이 있으면 `git add 파일` 후 `git commit -m`을 사용 |
| `git push` | 새 커밋을 GitHub에 올림. 이미 만든 PR에 자동으로 추가됨 |
| `git log --oneline -1` | 커밋 기록 보기. `--oneline` = 한 줄로 짧게, `-1` = 최근 1개만. 맨 앞 7글자가 커밋 해시(커밋의 고유 번호) |

</details>

`git push`를 하면 이미 열려 있는 PR에 수정 내용이 **자동으로 추가**됩니다. PR을 새로 만들지 않습니다.

**이제 답글을 답니다.**

1. **터미널에서 커밋 해시 복사:** 방금 실행한 명령의 **마지막 줄**에서 맨 앞 7글자를 복사합니다. (아래는 예시이고, 실제 값은 다릅니다)

   ```text
   7b92a9a docs: add 예시에 소수 추가 (리뷰 반영) (#15)
   ```

   여기서는 `7b92a9a`입니다.
2. **웹에서 PR 열기:** 저장소 → **Pull requests** → `feat: 덧셈 함수 add 추가`
3. **코멘트 찾기:** **Conversation** 탭을 아래로 내려 🟨 함선우의 코멘트를 찾습니다.
4. **답글 쓰기:** 그 코멘트 바로 아래 **Reply...** 칸에 적고 **Comment**를 누릅니다. 해시는 복사한 값으로 바꿉니다.

   ```text
   반영했습니다 (커밋 7b92a9a)
   ```


여기까지가 내 차례입니다. **Resolve conversation**은 누르지 않습니다. 리뷰어(🟨 함선우)가 확인한 뒤 누릅니다.

답글의 해시는 자동으로 링크가 되어, 누르면 수정한 내용이 보입니다.

### 10-3. 🟨 함선우: 승인

1. 작성자가 답글을 달면 알림이 옵니다. 프로필 사진 왼쪽 **📥** 아이콘에서 알림을 눌러 PR을 엽니다. PR을 이미 열어 두었다면 **새로고침**합니다. (Mac `Cmd + R` / Windows `F5`)
2. **Conversation** 탭에서 내 코멘트의 답글을 찾아 **커밋 해시**를 누릅니다. 이번에 고친 부분만 보입니다. (빨간 줄 = 전, 초록 줄 = 후)
3. 제대로 고쳐졌으면 PR로 돌아와 내 코멘트 아래 **Resolve conversation**을 누릅니다.
4. **Files changed** 탭 → 오른쪽 위 **Review changes**(또는 **Submit review**) → **Approve** 선택 → **Submit review**

> 고친 줄에 단 코멘트에는 **Outdated**라고 표시될 수 있습니다. 코멘트를 단 뒤에 그 줄이 바뀌었다는 뜻이니 정상입니다.

### 10-4. 🟧 이경희: 머지 요청

PR에 코멘트 `@yhlee53 승인 완료, 머지 부탁드립니다`

### 10-5. 🟥 이열형: 머지

[머지 방법](#how-merge)대로 머지합니다.

---

<a id="step11"></a>
## STEP 11 · 🟩 손희진 ↔ 🟨 함선우 — 뺄셈 함수 PR 리뷰 → 반영 → 머지(🟥 이열형)

⏳ **시작 조건:** 함선우가 뺄셈 함수 PR을 올리면

⏩ STEP 10~13은 PR이 올라온 것부터 **동시에** 해도 됩니다.


### 11-1. 🟩 손희진: 리뷰

**코멘트 남기기**

1. **PR 열기:** 저장소 → **Pull requests** → `feat: 뺄셈 함수 subtract 추가`
2. **파일 찾기:** 위쪽 **Files changed** 탭 → `src/subtraction_utils.py`
3. **줄 찾기:** 아래 줄에 마우스를 올리면 줄 번호 옆에 파란 **+** 가 나타납니다. 누릅니다.

   ```text
   """뺄셈. 예) subtract(5, 3) -> 2"""
   ```

4. **코멘트 쓰기:** 열린 칸에 적습니다. 아래는 예시이니 자기 말로 바꿔 써도 됩니다.

   ```text
   결과가 음수인 예시(subtract(3, 5) -> -2)도 넣으면 빼는 순서가 더 분명해질 것 같아요.
   ```

5. **Start a review**를 누릅니다. 아직은 나에게만 보입니다.
6. **리뷰 보내기:** 오른쪽 위 **Review changes**(또는 **Submit review**) → **Comment** 선택 → **Submit review**. 이제 🟨 함선우에게 보입니다.

**Approve는 아직 누르지 않습니다.** 🟨 함선우의 답글을 확인한 뒤에 누릅니다.

### 11-2. 🟨 함선우: 리뷰 내용 반영

```bash
cd ~/codyssey_b2_2
export N=17
git switch feature/subtraction-function
cat > src/subtraction_utils.py << 'EOF'
def subtract(a, b):
    """뺄셈. 예) subtract(5, 3) -> 2, subtract(3, 5) -> -2"""
    return a - b
EOF
git commit -am "docs: subtract 예시에 음수 결과 추가 (리뷰 반영) (#$N)"
git push
git log --oneline -1
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `cat > 파일 << 'EOF' … EOF` | 두 `EOF` 사이의 글을 그대로 파일에 저장. `>` = 파일에 쓰기(기존 내용은 덮어씀), `EOF` = 글의 끝 표시 |
| `git commit -am "메시지"` | **전에 커밋한 적 있는 파일**의 수정 내용만 자동으로 골라 커밋. `-a` = 그런 파일을 모두 고름, `-m` = message(메시지). 새로 만든 파일은 고르지 않으므로, 새 파일이 있으면 `git add 파일` 후 `git commit -m`을 사용 |
| `git push` | 새 커밋을 GitHub에 올림. 이미 만든 PR에 자동으로 추가됨 |
| `git log --oneline -1` | 커밋 기록 보기. `--oneline` = 한 줄로 짧게, `-1` = 최근 1개만. 맨 앞 7글자가 커밋 해시(커밋의 고유 번호) |

</details>

`git push`를 하면 이미 열려 있는 PR에 수정 내용이 **자동으로 추가**됩니다. PR을 새로 만들지 않습니다.

**이제 답글을 답니다.**

1. **터미널에서 커밋 해시 복사:** 방금 실행한 명령의 **마지막 줄**에서 맨 앞 7글자를 복사합니다. (아래는 예시이고, 실제 값은 다릅니다)

   ```text
   7b92a9a docs: subtract 예시에 음수 결과 추가 (리뷰 반영) (#17)
   ```

   여기서는 `7b92a9a`입니다.
2. **웹에서 PR 열기:** 저장소 → **Pull requests** → `feat: 뺄셈 함수 subtract 추가`
3. **코멘트 찾기:** **Conversation** 탭을 아래로 내려 🟩 손희진의 코멘트를 찾습니다.
4. **답글 쓰기:** 그 코멘트 바로 아래 **Reply...** 칸에 적고 **Comment**를 누릅니다. 해시는 복사한 값으로 바꿉니다.

   ```text
   반영했습니다 (커밋 7b92a9a)
   ```


여기까지가 내 차례입니다. **Resolve conversation**은 누르지 않습니다. 리뷰어(🟩 손희진)가 확인한 뒤 누릅니다.

답글의 해시는 자동으로 링크가 되어, 누르면 수정한 내용이 보입니다.

### 11-3. 🟩 손희진: 승인

1. 작성자가 답글을 달면 알림이 옵니다. 프로필 사진 왼쪽 **📥** 아이콘에서 알림을 눌러 PR을 엽니다. PR을 이미 열어 두었다면 **새로고침**합니다. (Mac `Cmd + R` / Windows `F5`)
2. **Conversation** 탭에서 내 코멘트의 답글을 찾아 **커밋 해시**를 누릅니다. 이번에 고친 부분만 보입니다. (빨간 줄 = 전, 초록 줄 = 후)
3. 제대로 고쳐졌으면 PR로 돌아와 내 코멘트 아래 **Resolve conversation**을 누릅니다.
4. **Files changed** 탭 → 오른쪽 위 **Review changes**(또는 **Submit review**) → **Approve** 선택 → **Submit review**

> 고친 줄에 단 코멘트에는 **Outdated**라고 표시될 수 있습니다. 코멘트를 단 뒤에 그 줄이 바뀌었다는 뜻이니 정상입니다.

### 11-4. 🟨 함선우: 머지 요청

PR에 코멘트 `@yhlee53 승인 완료, 머지 부탁드립니다`

### 11-5. 🟥 이열형: 머지

[머지 방법](#how-merge)대로 머지합니다.

---

<a id="step12"></a>
## STEP 12 · 🟦 우광택 ↔ 🟩 손희진 — 곱셈 함수 PR 리뷰 → 반영 → 머지(🟥 이열형)

⏳ **시작 조건:** 손희진이 곱셈 함수 PR을 올리면

⏩ STEP 10~13은 PR이 올라온 것부터 **동시에** 해도 됩니다.


### 12-1. 🟦 우광택: 리뷰

**코멘트 남기기**

1. **PR 열기:** 저장소 → **Pull requests** → `feat: 곱셈 함수 multiply 추가`
2. **파일 찾기:** 위쪽 **Files changed** 탭 → `src/multiplication_utils.py`
3. **줄 찾기:** 아래 줄에 마우스를 올리면 줄 번호 옆에 파란 **+** 가 나타납니다. 누릅니다.

   ```text
   """곱셈. 예) multiply(3, 4) -> 12"""
   ```

4. **코멘트 쓰기:** 열린 칸에 적습니다. 아래는 예시이니 자기 말로 바꿔 써도 됩니다.

   ```text
   0을 곱하는 예시(multiply(5, 0) -> 0)도 넣으면 경계값 동작이 잘 보일 것 같아요.
   ```

5. **Start a review**를 누릅니다. 아직은 나에게만 보입니다.
6. **리뷰 보내기:** 오른쪽 위 **Review changes**(또는 **Submit review**) → **Comment** 선택 → **Submit review**. 이제 🟩 손희진에게 보입니다.

**Approve는 아직 누르지 않습니다.** 🟩 손희진의 답글을 확인한 뒤에 누릅니다.

### 12-2. 🟩 손희진: 리뷰 내용 반영

```bash
cd ~/codyssey_b2_2
export N=19
git switch feature/multiplication-function
cat > src/multiplication_utils.py << 'EOF'
def multiply(a, b):
    """곱셈. 예) multiply(3, 4) -> 12, multiply(5, 0) -> 0"""
    return a * b
EOF
git commit -am "docs: multiply 예시에 0 곱하기 추가 (리뷰 반영) (#$N)"
git push
git log --oneline -1
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `cat > 파일 << 'EOF' … EOF` | 두 `EOF` 사이의 글을 그대로 파일에 저장. `>` = 파일에 쓰기(기존 내용은 덮어씀), `EOF` = 글의 끝 표시 |
| `git commit -am "메시지"` | **전에 커밋한 적 있는 파일**의 수정 내용만 자동으로 골라 커밋. `-a` = 그런 파일을 모두 고름, `-m` = message(메시지). 새로 만든 파일은 고르지 않으므로, 새 파일이 있으면 `git add 파일` 후 `git commit -m`을 사용 |
| `git push` | 새 커밋을 GitHub에 올림. 이미 만든 PR에 자동으로 추가됨 |
| `git log --oneline -1` | 커밋 기록 보기. `--oneline` = 한 줄로 짧게, `-1` = 최근 1개만. 맨 앞 7글자가 커밋 해시(커밋의 고유 번호) |

</details>

`git push`를 하면 이미 열려 있는 PR에 수정 내용이 **자동으로 추가**됩니다. PR을 새로 만들지 않습니다.

**이제 답글을 답니다.**

1. **터미널에서 커밋 해시 복사:** 방금 실행한 명령의 **마지막 줄**에서 맨 앞 7글자를 복사합니다. (아래는 예시이고, 실제 값은 다릅니다)

   ```text
   7b92a9a docs: multiply 예시에 0 곱하기 추가 (리뷰 반영) (#19)
   ```

   여기서는 `7b92a9a`입니다.
2. **웹에서 PR 열기:** 저장소 → **Pull requests** → `feat: 곱셈 함수 multiply 추가`
3. **코멘트 찾기:** **Conversation** 탭을 아래로 내려 🟦 우광택의 코멘트를 찾습니다.
4. **답글 쓰기:** 그 코멘트 바로 아래 **Reply...** 칸에 적고 **Comment**를 누릅니다. 해시는 복사한 값으로 바꿉니다.

   ```text
   반영했습니다 (커밋 7b92a9a)
   ```


여기까지가 내 차례입니다. **Resolve conversation**은 누르지 않습니다. 리뷰어(🟦 우광택)가 확인한 뒤 누릅니다.

답글의 해시는 자동으로 링크가 되어, 누르면 수정한 내용이 보입니다.

### 12-3. 🟦 우광택: 승인

1. 작성자가 답글을 달면 알림이 옵니다. 프로필 사진 왼쪽 **📥** 아이콘에서 알림을 눌러 PR을 엽니다. PR을 이미 열어 두었다면 **새로고침**합니다. (Mac `Cmd + R` / Windows `F5`)
2. **Conversation** 탭에서 내 코멘트의 답글을 찾아 **커밋 해시**를 누릅니다. 이번에 고친 부분만 보입니다. (빨간 줄 = 전, 초록 줄 = 후)
3. 제대로 고쳐졌으면 PR로 돌아와 내 코멘트 아래 **Resolve conversation**을 누릅니다.
4. **Files changed** 탭 → 오른쪽 위 **Review changes**(또는 **Submit review**) → **Approve** 선택 → **Submit review**

> 고친 줄에 단 코멘트에는 **Outdated**라고 표시될 수 있습니다. 코멘트를 단 뒤에 그 줄이 바뀌었다는 뜻이니 정상입니다.

### 12-4. 🟩 손희진: 머지 요청

PR에 코멘트 `@yhlee53 승인 완료, 머지 부탁드립니다`

### 12-5. 🟥 이열형: 머지

[머지 방법](#how-merge)대로 머지합니다.

---

<a id="step13"></a>
## STEP 13 · 🟥 이열형 ↔ 🟦 우광택 — 나눗셈 함수 PR 리뷰 → revert 실습 📸 → 머지

⏳ **시작 조건:** 우광택이 나눗셈 함수 PR을 올리면

⏩ STEP 10~13은 PR이 올라온 것부터 **동시에** 해도 됩니다.


### 13-1. 🟥 이열형: 리뷰

**코멘트 남기기**

1. **PR 열기:** 저장소 → **Pull requests** → `feat: 나눗셈 함수 divide 추가`
2. **파일 찾기:** 위쪽 **Files changed** 탭 → `src/division_utils.py`
3. **줄 찾기:** 아래 줄에 마우스를 올리면 줄 번호 옆에 파란 **+** 가 나타납니다. 누릅니다.

   ```text
   return a // b
   ```

4. **코멘트 쓰기:** 열린 칸에 적습니다. 아래는 예시이니 자기 말로 바꿔 써도 됩니다.

   ```text
   divide(10, 4)가 2.5가 아니라 2가 됩니다. 이미 push된 커밋이니 git revert로 되돌려 주세요.
   ```

5. **Start a review**를 누릅니다. 아직은 나에게만 보입니다.
6. **리뷰 보내기:** 오른쪽 위 **Review changes**(또는 **Submit review**) → **Comment** 선택 → **Submit review**. 이제 🟦 우광택에게 보입니다.

**Approve는 아직 누르지 않습니다.** 🟦 우광택의 답글을 확인한 뒤에 누릅니다.

### 13-2. 🟦 우광택: revert로 되돌리기

```bash
cd ~/codyssey_b2_2
export N=21
git switch feature/division-function
echo "===== revert 전 =====" && git log --oneline -2
python3 -c "from src.division_utils import divide; print('divide(10, 4) =', divide(10, 4))"
export BEFORE="$(git log --oneline -2)"
git revert HEAD --no-edit
echo "===== revert 후 =====" && git log --oneline -3
python3 -c "from src.division_utils import divide; print('divide(10, 4) =', divide(10, 4))"
export AFTER="$(git log --oneline -3)"
git push
```
revert 전에는 `2`, 후에는 `2.5`가 나오면 성공입니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `echo "===== … ====="` | 화면에 글자를 출력. 캡처할 때 구분하기 쉽게 하는 제목 |
| `git log --oneline -2` | 최근 커밋 2개를 한 줄씩 보기 |
| `python3 -c "코드"` | 따옴표 안의 파이썬 코드를 바로 실행. `-c` = command. 함수가 잘 되는지 확인하는 용도 |
| `export BEFORE="$(명령)"` | 명령의 결과를 기억해 두었다가 기록에 넣음 |
| `git revert HEAD --no-edit` | 최근 커밋(`HEAD`)을 반대로 되돌리는 **새 커밋**을 만듦. 기록을 지우지 않아 이미 push한 뒤에도 안전. `--no-edit` = 메시지 편집 화면을 열지 않음 |
| `git push` | 새 커밋을 GitHub에 올림. 이미 만든 PR에 자동으로 추가됨 |

</details>

📸 **캡처할 화면: 방금 명령어를 실행한 터미널 창** — "revert 전"과 "revert 후"가 모두 보이게

- Mac: `Cmd + Shift + 4` 후 드래그
- Windows: `Win + Shift + S` 후 드래그하고 저장

⚠️ **Mac은 화면 오른쪽 아래의 작은 미리보기 이미지가 사라진 뒤(약 5초)** 아래 명령을 실행합니다. 사라져야 바탕화면에 저장됩니다.

캡처하고 **10분 안에** 실행:
```bash
cd ~/codyssey_b2_2
mkdir -p docs/images
SHOT="$(find ~/Desktop ~/Pictures ~/OneDrive -maxdepth 3 -name '*.png' -mmin -10 -exec ls -t {} + 2>/dev/null | head -1)"
echo "복사할 파일: $SHOT"
cp "$SHOT" docs/images/revert.png
ls docs/images/revert.png
```
- **성공:** `복사할 파일:` 뒤에 방금 캡처한 파일 이름이 나오고, 마지막 줄에 `docs/images/revert.png`이 나옵니다.
- **다른 파일 이름이 나오거나 `No such file`이 나오면:** 다시 캡처하고 한 번 더 실행합니다. 새 캡처로 덮어써집니다.
- **Mac에서 폴더 접근을 허용할지 물으면:** **허용**을 누릅니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `mkdir -p docs/images` | 캡처를 넣을 폴더 만들기. 지금 있는 폴더가 기준이라 실제 위치는 `~/codyssey_b2_2/docs/images`. `-p` = 이미 있어도 오류 내지 않음 |
| `SHOT="$(…)"` | 괄호 안 명령의 결과(파일 이름)를 `SHOT`이라는 이름으로 기억 |
| `find … -name '*.png' -mmin -10` | 바탕화면·사진 폴더에서 최근 10분 안에 생긴 png 파일 찾기. `-maxdepth 3` = 3단계 하위 폴더까지만 |
| `-exec ls -t {} +` | 찾은 파일을 최신순으로 정렬. `-t` = time(시간순) |
| `2>/dev/null` | 없는 폴더에 대한 오류 메시지는 숨김 |
| `\| head -1` | 맨 위 1개, 즉 가장 최근 캡처만 고름 |
| `cp A B` | A 파일을 B라는 이름으로 복사. `cp` = copy. 원본 캡처는 바탕화면에 그대로 남음 |
| `ls 파일` | 파일이 있는지 확인. `ls` = list |

</details>

### 13-3. 🟦 우광택: 📝 기록 자동 작성 → push

(통째로 복사)
````bash
python3 - << 'EOF'
import os
p = 'docs/troubleshooting-log.md'
s = open(p, encoding='utf-8').read()
s = s.replace('(우광택 작성 예정)', f"""- 참여자: 우광택(실행), 이열형(리뷰에서 잘못된 커밋 발견, revert 요청 및 결과 확인)
- 상황: divide를 `//`(정수 나눗셈)로 바꾼 잘못된 커밋을 원격에 push함 → divide(10, 4)가 2가 됨
- 명령: `git revert HEAD --no-edit` → `git push`
- 결과 (revert 전):

```txt
{os.environ['BEFORE']}
```

- 결과 (revert 후, 원래 커밋과 Revert 커밋이 모두 남음):

```txt
{os.environ['AFTER']}
```

- 증거: ![revert](images/revert.png)
- 주의: 이미 push한 커밋을 reset으로 지우면 force push가 필요하고 팀원 기록과 어긋난다
- 왜: revert는 취소하는 커밋을 추가하는 방식이라 이미 공유된 브랜치에서도 안전하다""")
open(p, 'w', encoding='utf-8').write(s)
EOF
git add docs/troubleshooting-log.md docs/images/revert.png
git commit -m "docs: revert 실습 기록 (#$N)"
git push
git log --oneline -3
````
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `s.replace('(… 작성 예정)', …)` | 기록 문서에서 내 자리 표시를 찾아 실제 기록으로 바꿈 |
| `os.environ['이름']` | 위에서 `export`로 기억해 둔 값을 꺼내 기록에 넣음 |
| `git add 파일` | 커밋에 넣을 파일을 고름 (스테이징) |
| `git commit -m "메시지"` | 고른 파일을 하나의 기록으로 저장. `-m` = message(메시지) |
| `git push` | 새 커밋을 GitHub에 올림. 이미 만든 PR에 자동으로 추가됨 |

</details>

`git push`를 하면 이미 열려 있는 PR에 수정 내용이 **자동으로 추가**됩니다. PR을 새로 만들지 않습니다.

**이제 답글을 답니다.**

1. **터미널에서 커밋 해시 복사:** 마지막에 나온 3줄 중 **`Revert`가 적힌 줄**에서 맨 앞 7글자를 복사합니다. (아래는 예시이고, 실제 값은 다릅니다)

   ```text
   3c1d5e8 Revert "refactor: divide를 정수 나눗셈으로 변경 (#21)"
   ```

   여기서는 `3c1d5e8`입니다.
2. **웹에서 PR 열기:** 저장소 → **Pull requests** → `feat: 나눗셈 함수 divide 추가`
3. **코멘트 찾기:** **Conversation** 탭을 아래로 내려 🟥 이열형의 코멘트를 찾습니다.
4. **답글 쓰기:** 그 코멘트 바로 아래 **Reply...** 칸에 적고 **Comment**를 누릅니다. 해시는 복사한 값으로 바꿉니다.

   ```text
   revert 했습니다 (커밋 3c1d5e8)
   ```


여기까지가 내 차례입니다. **Resolve conversation**은 누르지 않습니다. 리뷰어(🟥 이열형)가 확인한 뒤 누릅니다.

답글의 해시는 자동으로 링크가 되어, 누르면 수정한 내용이 보입니다.

### 13-4. 🟥 이열형: 확인하고 승인

```bash
cd ~/codyssey_b2_2
git fetch
git switch feature/division-function
git pull
python3 -c "from src.division_utils import divide; print('divide(10, 4) =', divide(10, 4))"
git switch main
```
`2.5`가 나오면 내 코멘트 아래 **Resolve conversation** → [**Approve**](#how-review) → [머지](#how-merge)

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `git fetch` | GitHub의 최신 정보를 받아오기만 함 (내 파일에는 아직 합치지 않음) |
| `git switch feature/division-function` | 우광택의 브랜치를 내 컴퓨터로 받아 이동 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `python3 -c "코드"` | 따옴표 안의 파이썬 코드를 바로 실행. `-c` = command. 함수가 잘 되는지 확인하는 용도 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |

</details>

---

<a id="step14"></a>
## STEP 14 · 🟥 이열형 — 3단계 시작 공지

⏳ **시작 조건:** 함수 PR 4개(STEP 10~13)가 모두 머지되면


**📢 진행 공지** 이슈에 코멘트:
```text
함수 PR 4개 모두 머지됐습니다! STEP 15를 시작해 주세요.
4명 모두 "계산기 연결 PR"을 올려 주세요. 4개가 다 올라오기 전에는 머지하지 않습니다.
```

---

<a id="step15"></a>
## STEP 15 · 🟧 이경희 · 🟨 함선우 · 🟩 손희진 · 🟦 우광택 — 계산기 연결 PR 올리기 (동시에)

⏳ **시작 조건:** 이열형의 "STEP 15를 시작해 주세요" 공지가 올라오면


자기 이름의 명령어만 실행합니다. 네 사람이 **같은 파일의 같은 위치**를 고치기 때문에 나중에 충돌이 나는데, 이것이 실습입니다.

### 🟧 이경희

```bash
cd ~/codyssey_b2_2
export N=16
git switch main
git pull
git switch -c feature/addition-calculator
python3 - << 'EOF'
p = 'src/calculator.py'
s = open(p, encoding='utf-8').read()
mark = '# ---- 연산 등록: 각 담당자가 이 아래에 2줄씩 추가 ----\n'
s = s.replace(mark, mark + "from src.addition_utils import add\nOPERATIONS['+'] = add\n")
open(p, 'w', encoding='utf-8').write(s)
EOF
git commit -am "feat: 계산기에 덧셈(+) 연결 (#$N)"
git push -u origin feature/addition-calculator
```

**PR 만들기** ([방법](#how-pr)) · Reviewers: **🟨 함선우**

제목:
```text
feat: 계산기에 덧셈(+) 연결
```

본문:
```text
Closes #16

## What
- calculator.py에 덧셈(+) 연산 등록
## Why
- 계산기에서 덧셈을 쓸 수 있게 하기 위해
## How
- python3 -m src.calculator 로 계산 결과 확인
```

### 🟨 함선우

```bash
cd ~/codyssey_b2_2
export N=18
git switch main
git pull
git switch -c feature/subtraction-calculator
python3 - << 'EOF'
p = 'src/calculator.py'
s = open(p, encoding='utf-8').read()
mark = '# ---- 연산 등록: 각 담당자가 이 아래에 2줄씩 추가 ----\n'
s = s.replace(mark, mark + "from src.subtraction_utils import subtract\nOPERATIONS['-'] = subtract\n")
open(p, 'w', encoding='utf-8').write(s)
EOF
git commit -am "feat: 계산기에 뺄셈(-) 연결 (#$N)"
git push -u origin feature/subtraction-calculator
```

**PR 만들기** ([방법](#how-pr)) · Reviewers: **🟩 손희진**

제목:
```text
feat: 계산기에 뺄셈(-) 연결
```

본문:
```text
Closes #18

## What
- calculator.py에 뺄셈(-) 연산 등록
## Why
- 계산기에서 뺄셈을 쓸 수 있게 하기 위해
## How
- python3 -m src.calculator 로 계산 결과 확인
```

### 🟩 손희진

```bash
cd ~/codyssey_b2_2
export N=20
git switch main
git pull
git switch -c feature/multiplication-calculator
python3 - << 'EOF'
p = 'src/calculator.py'
s = open(p, encoding='utf-8').read()
mark = '# ---- 연산 등록: 각 담당자가 이 아래에 2줄씩 추가 ----\n'
s = s.replace(mark, mark + "from src.multiplication_utils import multiply\nOPERATIONS['*'] = multiply\n")
open(p, 'w', encoding='utf-8').write(s)
EOF
git commit -am "feat: 계산기에 곱셈(*) 연결 (#$N)"
git push -u origin feature/multiplication-calculator
```

**PR 만들기** ([방법](#how-pr)) · Reviewers: **🟦 우광택**

제목:
```text
feat: 계산기에 곱셈(*) 연결
```

본문:
```text
Closes #20

## What
- calculator.py에 곱셈(*) 연산 등록
## Why
- 계산기에서 곱셈을 쓸 수 있게 하기 위해
## How
- python3 -m src.calculator 로 계산 결과 확인
```

### 🟦 우광택

```bash
cd ~/codyssey_b2_2
export N=22
git switch main
git pull
git switch -c feature/division-calculator
python3 - << 'EOF'
p = 'src/calculator.py'
s = open(p, encoding='utf-8').read()
mark = '# ---- 연산 등록: 각 담당자가 이 아래에 2줄씩 추가 ----\n'
s = s.replace(mark, mark + "from src.division_utils import divide\nOPERATIONS['/'] = divide\n")
open(p, 'w', encoding='utf-8').write(s)
EOF
git commit -am "feat: 계산기에 나눗셈(/) 연결 (#$N)"
git push -u origin feature/division-calculator
```

**PR 만들기** ([방법](#how-pr)) · Reviewers: **🟥 이열형**

제목:
```text
feat: 계산기에 나눗셈(/) 연결
```

본문:
```text
Closes #22

## What
- calculator.py에 나눗셈(/) 연산 등록
## Why
- 계산기에서 나눗셈을 쓸 수 있게 하기 위해
## How
- python3 -m src.calculator 로 계산 결과 확인
```

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `git switch -c 브랜치이름` | 새 브랜치를 만들고 바로 이동. `-c` = create(만들기) |
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `mark = '# ---- 연산 등록 …'` | `calculator.py`에서 내 코드를 넣을 위치를 찾는 표시 |
| `s.replace(mark, mark + "…")` | 표시 줄 바로 아래에 2줄을 끼워 넣음 |
| `from src.addition_utils import add` | 내가 만든 파일에서 함수를 가져옴 |
| `OPERATIONS['+'] = add` | `+`를 입력하면 `add` 함수를 쓰도록 등록 |
| `git commit -am "메시지"` | **전에 커밋한 적 있는 파일**의 수정 내용만 자동으로 골라 커밋. `-a` = 그런 파일을 모두 고름, `-m` = message(메시지). 새로 만든 파일은 고르지 않으므로, 새 파일이 있으면 `git add 파일` 후 `git commit -m`을 사용 |
| `git push -u origin 브랜치이름` | 내 브랜치를 GitHub에 올림. `origin` = GitHub 저장소의 별명, `-u` = 연결을 기억해 다음부터 `git push`만 쳐도 되게 함 |

</details>

---

<a id="step16"></a>
## STEP 16 · 🟨 함선우 ↔ 🟧 이경희 — 덧셈 연결 PR 리뷰 → 머지(🟥 이열형), 충돌 없음

⏳ **시작 조건:** 연결 PR **4개가 모두** 올라오면


### 16-1. 🟨 함선우: 실행해 보고 리뷰

```bash
cd ~/codyssey_b2_2
git fetch
git switch feature/addition-calculator
git pull
printf '2\n+\n3\n' | python3 -m src.calculator
git switch main
```
마지막에 `5.0`이 나오면 `OPERATIONS['+'] = add` 줄에 [코멘트](#how-review):

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `git fetch` | GitHub의 최신 정보를 받아오기만 함 (내 파일에는 아직 합치지 않음) |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `printf '…\n' \| python3 -m src.calculator` | 키보드 대신 값을 자동으로 입력해 계산기를 실행. `\n` = 엔터, `\|` = 앞의 출력을 뒤 프로그램에 전달, `-m` = 모듈(src 폴더의 calculator)로 실행 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |

</details>
```text
2 + 3이 5가 아니라 5.0으로 나오네요. 입력을 float로 바꾸기 때문인 것 같은데 의도한 동작인가요?
```

### 16-2. 🟧 이경희: 답글

[답글 다는 방법](#how-reply)
```text
네, 소수도 계산할 수 있게 calculator.py에서 float로 바꾸고 있어서 의도한 동작입니다.
```

### 16-3. 🟨 함선우: 승인

답글 확인 → 내 코멘트 아래 **Resolve conversation** → [**Approve**](#how-review) → PR에 코멘트 `@yhlee53 승인했습니다. 머지 부탁드립니다`

### 16-4. 🟥 이열형: 머지

[머지 방법](#how-merge)대로 머지합니다.

머지한 뒤 다음 사람에게 알립니다.

1. **Pull requests** → `feat: 계산기에 뺄셈(-) 연결`을 엽니다.
2. 아래쪽에 **This branch has conflicts that must be resolved**가 보이는지 확인합니다. 안 보이면 몇 초 뒤 새로고침합니다. 충돌이 나는 것이 정상입니다.
3. 맨 아래 **Add a comment** 칸에 적고 **Comment**를 누릅니다. 🟨 함선우에게 알림이 갑니다.

   ```text
   덧셈 연결을 머지해서 이 PR에 충돌이 생겼습니다. STEP 17 충돌 해결 부탁드립니다.
   ```

<details>
<summary>충돌은 언제 나나요?</summary>

덧셈은 첫 번째라서 **이 머지는 충돌 없이 됩니다.** 하지만 main에 덧셈 2줄이 들어가는 순간, 같은 위치를 고친 나머지 PR 3개가 충돌 상태로 바뀝니다.

| 때 | main에 있는 연산 | 충돌 |
|---|---|---|
| 16-4 덧셈 머지 | `+` | 없음. 남은 뺄셈·곱셈·나눗셈 PR이 충돌 상태로 바뀜 |
| STEP 17 | `+ -` | 함선우가 자기 브랜치에서 해결한 뒤 머지 |
| STEP 18 | `+ - *` | 손희진이 자기 브랜치에서 해결한 뒤 머지 |
| STEP 19 | `+ - * /` | 우광택이 자기 브랜치에서 해결한 뒤 머지 |

PR 화면 아래쪽에 **This branch has conflicts that must be resolved**가 나오면 충돌 상태입니다. 여기서는 정상이니 **Resolve conflicts** 버튼을 누르지 말고 STEP 17~19의 명령어로 해결합니다.

</details>

---

<a id="step17"></a>
## STEP 17 · 🟨 함선우 ↔ 🟩 손희진 — 충돌 #1 해결 📸 → 뺄셈 연결 PR 머지(🟥 이열형)

⏳ **시작 조건:** 이경희의 덧셈 연결 PR이 머지되어 내 뺄셈 연결 PR에 충돌이 생기고, 이열형이 "STEP 17 충돌 해결 부탁드립니다" 코멘트를 달면


### 17-1. 🟨 함선우: main을 합쳐 충돌 내기

```bash
cd ~/codyssey_b2_2
export N=18
git switch feature/subtraction-calculator
git fetch origin
git merge origin/main
```
`CONFLICT` 또는 `충돌`이라는 말이 나오면 **정상**입니다. `Already up to date`가 나오면 앞 PR이 아직 머지되지 않은 것이니 멈추고 기다립니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `git fetch origin` | GitHub(`origin`)의 최신 정보를 받아옴 |
| `git merge origin/main` | GitHub의 최신 main을 **내 브랜치로** 가져와 합침. 이열형이 하는 PR 머지(내 브랜치 → main)와 방향이 반대이고, main은 바뀌지 않음. 같은 위치를 서로 다르게 고쳤으면 충돌이 남 |

</details>

<details>
<summary>git merge origin/main은 어디에 합쳐지나요? 강제로 합치나요?</summary>

**지금 있는 브랜치에 합쳐집니다.** 바로 앞에서 `git switch feature/subtraction-calculator`로 이동했으므로 이 브랜치에 합쳐집니다.

| 이름 | 무엇인가 | 위 명령을 실행하면 |
|---|---|---|
| GitHub의 `main` | 서버에 있는 진짜 main | 그대로 |
| `origin/main` | 마지막으로 `fetch`한 때의 서버 main을 내 컴퓨터에 적어 둔 것 | `git fetch origin`을 하면 최신으로 바뀜 |
| `main` | 내 컴퓨터의 main | 그대로 |
| `feature/subtraction-calculator` | 내 작업 브랜치 | **여기에 합쳐짐** |

**강제로 합치지 않습니다.** 서로 다른 곳을 고쳤으면 자동으로 합치고, 같은 곳을 다르게 고쳤으면 멈추고 사람에게 물어봅니다. 이것이 충돌(CONFLICT)이며, 어느 쪽 내용도 마음대로 지우지 않습니다.

**그만두고 싶으면** 충돌을 해결해 커밋하기 전에 `git merge --abort`를 실행합니다. 합치기 전 상태로 돌아갑니다.

</details>

### 17-2. 🟨 함선우: 충돌 표시 보기

```bash
echo "===== 충돌 표시 =====" && sed -n '/^<<<<<<< /,/^>>>>>>> /p' src/calculator.py
export CONFLICT="$(sed -n '/^<<<<<<< /,/^>>>>>>> /p' src/calculator.py)"
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `echo "===== … ====="` | 화면에 글자를 출력. 캡처할 때 구분하기 쉽게 하는 제목 |
| `sed -n '/A/,/B/p' 파일` | 파일에서 A가 있는 줄부터 B가 있는 줄까지만 출력. `-n` = 나머지는 출력하지 않음, `p` = print(출력), `^` = 줄의 맨 앞 |
| `export CONFLICT="$(명령)"` | 충돌 내용을 기억해 두었다가 기록에 넣음 |

Git이 `src/calculator.py` 안에 써 넣은 표시의 뜻:

| 표시 | 뜻 |
|---|---|
| `<<<<<<< HEAD` | 충돌 시작. 여기부터 **내 브랜치** 내용 (뺄셈) |
| `=======` | 내 내용과 상대 내용의 경계 |
| `>>>>>>> origin/main` | 충돌 끝. 여기까지 **main** 내용 (덧셈(+)) |

</details>

📸 **캡처할 화면: 방금 명령어를 실행한 터미널 창** — CONFLICT 메시지와 충돌 표시가 모두 보이게

- Mac: `Cmd + Shift + 4` 후 드래그
- Windows: `Win + Shift + S` 후 드래그하고 저장

⚠️ **Mac은 화면 오른쪽 아래의 작은 미리보기 이미지가 사라진 뒤(약 5초)** 아래 명령을 실행합니다. 사라져야 바탕화면에 저장됩니다.

캡처하고 **10분 안에** 실행:
```bash
cd ~/codyssey_b2_2
mkdir -p docs/images
SHOT="$(find ~/Desktop ~/Pictures ~/OneDrive -maxdepth 3 -name '*.png' -mmin -10 -exec ls -t {} + 2>/dev/null | head -1)"
echo "복사할 파일: $SHOT"
cp "$SHOT" docs/images/conflict-1.png
ls docs/images/conflict-1.png
```
- **성공:** `복사할 파일:` 뒤에 방금 캡처한 파일 이름이 나오고, 마지막 줄에 `docs/images/conflict-1.png`이 나옵니다.
- **다른 파일 이름이 나오거나 `No such file`이 나오면:** 다시 캡처하고 한 번 더 실행합니다. 새 캡처로 덮어써집니다.
- **Mac에서 폴더 접근을 허용할지 물으면:** **허용**을 누릅니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `mkdir -p docs/images` | 캡처를 넣을 폴더 만들기. 지금 있는 폴더가 기준이라 실제 위치는 `~/codyssey_b2_2/docs/images`. `-p` = 이미 있어도 오류 내지 않음 |
| `SHOT="$(…)"` | 괄호 안 명령의 결과(파일 이름)를 `SHOT`이라는 이름으로 기억 |
| `find … -name '*.png' -mmin -10` | 바탕화면·사진 폴더에서 최근 10분 안에 생긴 png 파일 찾기. `-maxdepth 3` = 3단계 하위 폴더까지만 |
| `-exec ls -t {} +` | 찾은 파일을 최신순으로 정렬. `-t` = time(시간순) |
| `2>/dev/null` | 없는 폴더에 대한 오류 메시지는 숨김 |
| `\| head -1` | 맨 위 1개, 즉 가장 최근 캡처만 고름 |
| `cp A B` | A 파일을 B라는 이름으로 복사. `cp` = copy. 원본 캡처는 바탕화면에 그대로 남음 |
| `ls 파일` | 파일이 있는지 확인. `ls` = list |

</details>

### 17-3. 🟨 함선우: 해결하기

서로 다른 연산이므로 둘 다 남기고 표시 3줄만 지웁니다.
```bash
python3 - << 'EOF'
p = 'src/calculator.py'
lines = open(p, encoding='utf-8').readlines()
lines = [l for l in lines if not l.startswith(('<<<<<<< ', '=======', '>>>>>>> '))]
open(p, 'w', encoding='utf-8').writelines(lines)
EOF
cat src/calculator.py
printf '5\n-\n3\n' | python3 -m src.calculator
```
표시 기호가 없고 마지막에 `2.0`이 나오면 커밋합니다.
```bash
git add src/calculator.py
git commit --no-edit
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `l.startswith((…))` | 충돌 표시로 시작하는 줄인지 확인. 그런 줄만 빼고 나머지는 모두 남김 |
| `cat 파일` | 파일 내용을 화면에 출력 |
| `printf '…\n' \| python3 -m src.calculator` | 키보드 대신 값을 자동으로 입력해 계산기를 실행. `\n` = 엔터, `\|` = 앞의 출력을 뒤 프로그램에 전달, `-m` = 모듈(src 폴더의 calculator)로 실행 |
| `git add src/calculator.py` | "이 파일의 충돌을 해결했다"고 Git에 알림 |
| `git commit --no-edit` | 합치기를 마무리하는 커밋. Git이 만든 기본 메시지를 그대로 사용 |

</details>

### 17-4. 🟨 함선우: 📝 기록 자동 작성 → push

(통째로 복사)
````bash
python3 - << 'EOF'
import os
p = 'docs/conflict-resolution.md'
s = open(p, encoding='utf-8').read()
s = s.replace('(함선우 작성 예정)', f"""- 해결: 함선우 / 상대: 이경희
- 상황: `src/calculator.py`의 "연산 등록" 줄 바로 아래에 나는 뺄셈(-), main에는 덧셈(+) 등록이 먼저 들어가 **같은 위치**를 서로 다르게 수정 → 충돌
- 충돌 내용:

```txt
{os.environ['CONFLICT']}
```

- 증거: ![conflict-1](images/conflict-1.png)
- 해결 방법: 서로 다른 연산이라 둘 다 남김. `git merge origin/main` → 충돌 표시 3줄 삭제 → 실행 확인 → `git add` → `git commit --no-edit` → `git push`
- 결과: 계산기에서 덧셈(+), 뺄셈(-) 모두 동작
- 배운 점: 같은 줄을 여러 명이 고칠 때는 머지 순서를 정하고, 뒤 순서 사람이 최신 main을 합쳐서 해결한다""")
open(p, 'w', encoding='utf-8').write(s)
EOF
git add docs/conflict-resolution.md docs/images/conflict-1.png
git commit -m "docs: 충돌 1번 해결 기록 (#$N)"
git push
````
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `s.replace('(… 작성 예정)', …)` | 기록 문서에서 내 자리 표시를 찾아 실제 기록으로 바꿈 |
| `os.environ['이름']` | 위에서 `export`로 기억해 둔 값을 꺼내 기록에 넣음 |
| `git add 파일` | 커밋에 넣을 파일을 고름 (스테이징) |
| `git commit -m "메시지"` | 고른 파일을 하나의 기록으로 저장. `-m` = message(메시지) |
| `git push` | 새 커밋을 GitHub에 올림. 이미 만든 PR에 자동으로 추가됨 |

</details>

내 연결 PR에 코멘트: `충돌 해결했습니다. 리뷰 부탁드립니다`

### 17-5. 🟩 손희진: 실행해 보고 리뷰

```bash
cd ~/codyssey_b2_2
git fetch
git switch feature/subtraction-calculator
git pull
printf '5\n-\n3\n' | python3 -m src.calculator
git switch main
```
마지막에 `2.0`이 나오면 `OPERATIONS['-'] = subtract` 줄에 [코멘트](#how-review):

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `git fetch` | GitHub의 최신 정보를 받아오기만 함 (내 파일에는 아직 합치지 않음) |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `printf '…\n' \| python3 -m src.calculator` | 키보드 대신 값을 자동으로 입력해 계산기를 실행. `\n` = 엔터, `\|` = 앞의 출력을 뒤 프로그램에 전달, `-m` = 모듈(src 폴더의 calculator)로 실행 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |

</details>
```text
충돌 해결할 때 덧셈과 뺄셈 중 하나를 고르지 않고 둘 다 남긴 이유가 있나요?
```

### 17-6. 🟨 함선우: 답글

[답글 다는 방법](#how-reply)
```text
서로 다른 기호를 등록하는 줄이라 하나라도 지우면 그 연산을 쓸 수 없어서 둘 다 남겼습니다.
```

### 17-7. 🟩 손희진: 승인

답글 확인 → 내 코멘트 아래 **Resolve conversation** → [**Approve**](#how-review) → PR에 코멘트 `@yhlee53 승인했습니다. 머지 부탁드립니다`

### 17-8. 🟥 이열형: 머지

[머지 방법](#how-merge)대로 머지합니다.

머지한 뒤 다음 사람에게 알립니다.

1. **Pull requests** → `feat: 계산기에 곱셈(*) 연결`을 엽니다.
2. 아래쪽에 **This branch has conflicts that must be resolved**가 보이는지 확인합니다. 안 보이면 몇 초 뒤 새로고침합니다. 충돌이 나는 것이 정상입니다.
3. 맨 아래 **Add a comment** 칸에 적고 **Comment**를 누릅니다. 🟩 손희진에게 알림이 갑니다.

   ```text
   뺄셈 연결을 머지해서 이 PR에 충돌이 생겼습니다. STEP 18 충돌 해결 부탁드립니다.
   ```

---

<a id="step18"></a>
## STEP 18 · 🟩 손희진 ↔ 🟦 우광택 — 충돌 #2 해결 📸 → 곱셈 연결 PR 머지(🟥 이열형)

⏳ **시작 조건:** 함선우의 뺄셈 연결 PR이 머지되어 내 곱셈 연결 PR에 충돌이 생기고, 이열형이 "STEP 18 충돌 해결 부탁드립니다" 코멘트를 달면


### 18-1. 🟩 손희진: main을 합쳐 충돌 내기

```bash
cd ~/codyssey_b2_2
export N=20
git switch feature/multiplication-calculator
git fetch origin
git merge origin/main
```
`CONFLICT` 또는 `충돌`이라는 말이 나오면 **정상**입니다. `Already up to date`가 나오면 앞 PR이 아직 머지되지 않은 것이니 멈추고 기다립니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `git fetch origin` | GitHub(`origin`)의 최신 정보를 받아옴 |
| `git merge origin/main` | GitHub의 최신 main을 **내 브랜치로** 가져와 합침. 이열형이 하는 PR 머지(내 브랜치 → main)와 방향이 반대이고, main은 바뀌지 않음. 같은 위치를 서로 다르게 고쳤으면 충돌이 남 |

</details>

<details>
<summary>git merge origin/main은 어디에 합쳐지나요? 강제로 합치나요?</summary>

**지금 있는 브랜치에 합쳐집니다.** 바로 앞에서 `git switch feature/multiplication-calculator`로 이동했으므로 이 브랜치에 합쳐집니다.

| 이름 | 무엇인가 | 위 명령을 실행하면 |
|---|---|---|
| GitHub의 `main` | 서버에 있는 진짜 main | 그대로 |
| `origin/main` | 마지막으로 `fetch`한 때의 서버 main을 내 컴퓨터에 적어 둔 것 | `git fetch origin`을 하면 최신으로 바뀜 |
| `main` | 내 컴퓨터의 main | 그대로 |
| `feature/multiplication-calculator` | 내 작업 브랜치 | **여기에 합쳐짐** |

**강제로 합치지 않습니다.** 서로 다른 곳을 고쳤으면 자동으로 합치고, 같은 곳을 다르게 고쳤으면 멈추고 사람에게 물어봅니다. 이것이 충돌(CONFLICT)이며, 어느 쪽 내용도 마음대로 지우지 않습니다.

**그만두고 싶으면** 충돌을 해결해 커밋하기 전에 `git merge --abort`를 실행합니다. 합치기 전 상태로 돌아갑니다.

</details>

### 18-2. 🟩 손희진: 충돌 표시 보기

```bash
echo "===== 충돌 표시 =====" && sed -n '/^<<<<<<< /,/^>>>>>>> /p' src/calculator.py
export CONFLICT="$(sed -n '/^<<<<<<< /,/^>>>>>>> /p' src/calculator.py)"
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `echo "===== … ====="` | 화면에 글자를 출력. 캡처할 때 구분하기 쉽게 하는 제목 |
| `sed -n '/A/,/B/p' 파일` | 파일에서 A가 있는 줄부터 B가 있는 줄까지만 출력. `-n` = 나머지는 출력하지 않음, `p` = print(출력), `^` = 줄의 맨 앞 |
| `export CONFLICT="$(명령)"` | 충돌 내용을 기억해 두었다가 기록에 넣음 |

Git이 `src/calculator.py` 안에 써 넣은 표시의 뜻:

| 표시 | 뜻 |
|---|---|
| `<<<<<<< HEAD` | 충돌 시작. 여기부터 **내 브랜치** 내용 (곱셈) |
| `=======` | 내 내용과 상대 내용의 경계 |
| `>>>>>>> origin/main` | 충돌 끝. 여기까지 **main** 내용 (덧셈(+)·뺄셈(-)) |

</details>

📸 **캡처할 화면: 방금 명령어를 실행한 터미널 창** — CONFLICT 메시지와 충돌 표시가 모두 보이게

- Mac: `Cmd + Shift + 4` 후 드래그
- Windows: `Win + Shift + S` 후 드래그하고 저장

⚠️ **Mac은 화면 오른쪽 아래의 작은 미리보기 이미지가 사라진 뒤(약 5초)** 아래 명령을 실행합니다. 사라져야 바탕화면에 저장됩니다.

캡처하고 **10분 안에** 실행:
```bash
cd ~/codyssey_b2_2
mkdir -p docs/images
SHOT="$(find ~/Desktop ~/Pictures ~/OneDrive -maxdepth 3 -name '*.png' -mmin -10 -exec ls -t {} + 2>/dev/null | head -1)"
echo "복사할 파일: $SHOT"
cp "$SHOT" docs/images/conflict-2.png
ls docs/images/conflict-2.png
```
- **성공:** `복사할 파일:` 뒤에 방금 캡처한 파일 이름이 나오고, 마지막 줄에 `docs/images/conflict-2.png`이 나옵니다.
- **다른 파일 이름이 나오거나 `No such file`이 나오면:** 다시 캡처하고 한 번 더 실행합니다. 새 캡처로 덮어써집니다.
- **Mac에서 폴더 접근을 허용할지 물으면:** **허용**을 누릅니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `mkdir -p docs/images` | 캡처를 넣을 폴더 만들기. 지금 있는 폴더가 기준이라 실제 위치는 `~/codyssey_b2_2/docs/images`. `-p` = 이미 있어도 오류 내지 않음 |
| `SHOT="$(…)"` | 괄호 안 명령의 결과(파일 이름)를 `SHOT`이라는 이름으로 기억 |
| `find … -name '*.png' -mmin -10` | 바탕화면·사진 폴더에서 최근 10분 안에 생긴 png 파일 찾기. `-maxdepth 3` = 3단계 하위 폴더까지만 |
| `-exec ls -t {} +` | 찾은 파일을 최신순으로 정렬. `-t` = time(시간순) |
| `2>/dev/null` | 없는 폴더에 대한 오류 메시지는 숨김 |
| `\| head -1` | 맨 위 1개, 즉 가장 최근 캡처만 고름 |
| `cp A B` | A 파일을 B라는 이름으로 복사. `cp` = copy. 원본 캡처는 바탕화면에 그대로 남음 |
| `ls 파일` | 파일이 있는지 확인. `ls` = list |

</details>

### 18-3. 🟩 손희진: 해결하기

서로 다른 연산이므로 둘 다 남기고 표시 3줄만 지웁니다.
```bash
python3 - << 'EOF'
p = 'src/calculator.py'
lines = open(p, encoding='utf-8').readlines()
lines = [l for l in lines if not l.startswith(('<<<<<<< ', '=======', '>>>>>>> '))]
open(p, 'w', encoding='utf-8').writelines(lines)
EOF
cat src/calculator.py
printf '3\n*\n4\n' | python3 -m src.calculator
```
표시 기호가 없고 마지막에 `12.0`이 나오면 커밋합니다.
```bash
git add src/calculator.py
git commit --no-edit
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `l.startswith((…))` | 충돌 표시로 시작하는 줄인지 확인. 그런 줄만 빼고 나머지는 모두 남김 |
| `cat 파일` | 파일 내용을 화면에 출력 |
| `printf '…\n' \| python3 -m src.calculator` | 키보드 대신 값을 자동으로 입력해 계산기를 실행. `\n` = 엔터, `\|` = 앞의 출력을 뒤 프로그램에 전달, `-m` = 모듈(src 폴더의 calculator)로 실행 |
| `git add src/calculator.py` | "이 파일의 충돌을 해결했다"고 Git에 알림 |
| `git commit --no-edit` | 합치기를 마무리하는 커밋. Git이 만든 기본 메시지를 그대로 사용 |

</details>

### 18-4. 🟩 손희진: 📝 기록 자동 작성 → push

(통째로 복사)
````bash
python3 - << 'EOF'
import os
p = 'docs/conflict-resolution.md'
s = open(p, encoding='utf-8').read()
s = s.replace('(손희진 작성 예정)', f"""- 해결: 손희진 / 상대: 함선우
- 상황: `src/calculator.py`의 "연산 등록" 줄 바로 아래에 나는 곱셈(*), main에는 덧셈(+)·뺄셈(-) 등록이 먼저 들어가 **같은 위치**를 서로 다르게 수정 → 충돌
- 충돌 내용:

```txt
{os.environ['CONFLICT']}
```

- 증거: ![conflict-2](images/conflict-2.png)
- 해결 방법: 서로 다른 연산이라 둘 다 남김. `git merge origin/main` → 충돌 표시 3줄 삭제 → 실행 확인 → `git add` → `git commit --no-edit` → `git push`
- 결과: 계산기에서 덧셈(+)·뺄셈(-), 곱셈(*) 모두 동작
- 배운 점: 같은 줄을 여러 명이 고칠 때는 머지 순서를 정하고, 뒤 순서 사람이 최신 main을 합쳐서 해결한다""")
open(p, 'w', encoding='utf-8').write(s)
EOF
git add docs/conflict-resolution.md docs/images/conflict-2.png
git commit -m "docs: 충돌 2번 해결 기록 (#$N)"
git push
````
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `s.replace('(… 작성 예정)', …)` | 기록 문서에서 내 자리 표시를 찾아 실제 기록으로 바꿈 |
| `os.environ['이름']` | 위에서 `export`로 기억해 둔 값을 꺼내 기록에 넣음 |
| `git add 파일` | 커밋에 넣을 파일을 고름 (스테이징) |
| `git commit -m "메시지"` | 고른 파일을 하나의 기록으로 저장. `-m` = message(메시지) |
| `git push` | 새 커밋을 GitHub에 올림. 이미 만든 PR에 자동으로 추가됨 |

</details>

내 연결 PR에 코멘트: `충돌 해결했습니다. 리뷰 부탁드립니다`

### 18-5. 🟦 우광택: 실행해 보고 리뷰

```bash
cd ~/codyssey_b2_2
git fetch
git switch feature/multiplication-calculator
git pull
printf '3\n*\n4\n' | python3 -m src.calculator
git switch main
```
마지막에 `12.0`이 나오면 `OPERATIONS['*'] = multiply` 줄에 [코멘트](#how-review):

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `git fetch` | GitHub의 최신 정보를 받아오기만 함 (내 파일에는 아직 합치지 않음) |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `printf '…\n' \| python3 -m src.calculator` | 키보드 대신 값을 자동으로 입력해 계산기를 실행. `\n` = 엔터, `\|` = 앞의 출력을 뒤 프로그램에 전달, `-m` = 모듈(src 폴더의 calculator)로 실행 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |

</details>
```text
등록 순서가 덧셈, 뺄셈, 곱셈 순이 아닌데 계산 결과에 영향은 없나요?
```

### 18-6. 🟩 손희진: 답글

[답글 다는 방법](#how-reply)
```text
OPERATIONS는 기호로 함수를 찾는 사전이라 등록 순서는 결과에 영향을 주지 않습니다.
```

### 18-7. 🟦 우광택: 승인

답글 확인 → 내 코멘트 아래 **Resolve conversation** → [**Approve**](#how-review) → PR에 코멘트 `@yhlee53 승인했습니다. 머지 부탁드립니다`

### 18-8. 🟥 이열형: 머지

[머지 방법](#how-merge)대로 머지합니다.

머지한 뒤 다음 사람에게 알립니다.

1. **Pull requests** → `feat: 계산기에 나눗셈(/) 연결`을 엽니다.
2. 아래쪽에 **This branch has conflicts that must be resolved**가 보이는지 확인합니다. 안 보이면 몇 초 뒤 새로고침합니다. 충돌이 나는 것이 정상입니다.
3. 맨 아래 **Add a comment** 칸에 적고 **Comment**를 누릅니다. 🟦 우광택에게 알림이 갑니다.

   ```text
   곱셈 연결을 머지해서 이 PR에 충돌이 생겼습니다. STEP 19 충돌 해결 부탁드립니다.
   ```

---

<a id="step19"></a>
## STEP 19 · 🟦 우광택 ↔ 🟥 이열형 — 충돌 #3 해결 📸 → 나눗셈 연결 PR 머지(🟥 이열형)

⏳ **시작 조건:** 손희진의 곱셈 연결 PR이 머지되어 내 나눗셈 연결 PR에 충돌이 생기고, 이열형이 "STEP 19 충돌 해결 부탁드립니다" 코멘트를 달면


### 19-1. 🟦 우광택: main을 합쳐 충돌 내기

```bash
cd ~/codyssey_b2_2
export N=22
git switch feature/division-calculator
git fetch origin
git merge origin/main
```
`CONFLICT` 또는 `충돌`이라는 말이 나오면 **정상**입니다. `Already up to date`가 나오면 앞 PR이 아직 머지되지 않은 것이니 멈추고 기다립니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `git fetch origin` | GitHub(`origin`)의 최신 정보를 받아옴 |
| `git merge origin/main` | GitHub의 최신 main을 **내 브랜치로** 가져와 합침. 이열형이 하는 PR 머지(내 브랜치 → main)와 방향이 반대이고, main은 바뀌지 않음. 같은 위치를 서로 다르게 고쳤으면 충돌이 남 |

</details>

<details>
<summary>git merge origin/main은 어디에 합쳐지나요? 강제로 합치나요?</summary>

**지금 있는 브랜치에 합쳐집니다.** 바로 앞에서 `git switch feature/division-calculator`로 이동했으므로 이 브랜치에 합쳐집니다.

| 이름 | 무엇인가 | 위 명령을 실행하면 |
|---|---|---|
| GitHub의 `main` | 서버에 있는 진짜 main | 그대로 |
| `origin/main` | 마지막으로 `fetch`한 때의 서버 main을 내 컴퓨터에 적어 둔 것 | `git fetch origin`을 하면 최신으로 바뀜 |
| `main` | 내 컴퓨터의 main | 그대로 |
| `feature/division-calculator` | 내 작업 브랜치 | **여기에 합쳐짐** |

**강제로 합치지 않습니다.** 서로 다른 곳을 고쳤으면 자동으로 합치고, 같은 곳을 다르게 고쳤으면 멈추고 사람에게 물어봅니다. 이것이 충돌(CONFLICT)이며, 어느 쪽 내용도 마음대로 지우지 않습니다.

**그만두고 싶으면** 충돌을 해결해 커밋하기 전에 `git merge --abort`를 실행합니다. 합치기 전 상태로 돌아갑니다.

</details>

### 19-2. 🟦 우광택: 충돌 표시 보기

```bash
echo "===== 충돌 표시 =====" && sed -n '/^<<<<<<< /,/^>>>>>>> /p' src/calculator.py
export CONFLICT="$(sed -n '/^<<<<<<< /,/^>>>>>>> /p' src/calculator.py)"
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `echo "===== … ====="` | 화면에 글자를 출력. 캡처할 때 구분하기 쉽게 하는 제목 |
| `sed -n '/A/,/B/p' 파일` | 파일에서 A가 있는 줄부터 B가 있는 줄까지만 출력. `-n` = 나머지는 출력하지 않음, `p` = print(출력), `^` = 줄의 맨 앞 |
| `export CONFLICT="$(명령)"` | 충돌 내용을 기억해 두었다가 기록에 넣음 |

Git이 `src/calculator.py` 안에 써 넣은 표시의 뜻:

| 표시 | 뜻 |
|---|---|
| `<<<<<<< HEAD` | 충돌 시작. 여기부터 **내 브랜치** 내용 (나눗셈) |
| `=======` | 내 내용과 상대 내용의 경계 |
| `>>>>>>> origin/main` | 충돌 끝. 여기까지 **main** 내용 (덧셈(+)·뺄셈(-)·곱셈(*)) |

</details>

📸 **캡처할 화면: 방금 명령어를 실행한 터미널 창** — CONFLICT 메시지와 충돌 표시가 모두 보이게

- Mac: `Cmd + Shift + 4` 후 드래그
- Windows: `Win + Shift + S` 후 드래그하고 저장

⚠️ **Mac은 화면 오른쪽 아래의 작은 미리보기 이미지가 사라진 뒤(약 5초)** 아래 명령을 실행합니다. 사라져야 바탕화면에 저장됩니다.

캡처하고 **10분 안에** 실행:
```bash
cd ~/codyssey_b2_2
mkdir -p docs/images
SHOT="$(find ~/Desktop ~/Pictures ~/OneDrive -maxdepth 3 -name '*.png' -mmin -10 -exec ls -t {} + 2>/dev/null | head -1)"
echo "복사할 파일: $SHOT"
cp "$SHOT" docs/images/conflict-3.png
ls docs/images/conflict-3.png
```
- **성공:** `복사할 파일:` 뒤에 방금 캡처한 파일 이름이 나오고, 마지막 줄에 `docs/images/conflict-3.png`이 나옵니다.
- **다른 파일 이름이 나오거나 `No such file`이 나오면:** 다시 캡처하고 한 번 더 실행합니다. 새 캡처로 덮어써집니다.
- **Mac에서 폴더 접근을 허용할지 물으면:** **허용**을 누릅니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `mkdir -p docs/images` | 캡처를 넣을 폴더 만들기. 지금 있는 폴더가 기준이라 실제 위치는 `~/codyssey_b2_2/docs/images`. `-p` = 이미 있어도 오류 내지 않음 |
| `SHOT="$(…)"` | 괄호 안 명령의 결과(파일 이름)를 `SHOT`이라는 이름으로 기억 |
| `find … -name '*.png' -mmin -10` | 바탕화면·사진 폴더에서 최근 10분 안에 생긴 png 파일 찾기. `-maxdepth 3` = 3단계 하위 폴더까지만 |
| `-exec ls -t {} +` | 찾은 파일을 최신순으로 정렬. `-t` = time(시간순) |
| `2>/dev/null` | 없는 폴더에 대한 오류 메시지는 숨김 |
| `\| head -1` | 맨 위 1개, 즉 가장 최근 캡처만 고름 |
| `cp A B` | A 파일을 B라는 이름으로 복사. `cp` = copy. 원본 캡처는 바탕화면에 그대로 남음 |
| `ls 파일` | 파일이 있는지 확인. `ls` = list |

</details>

### 19-3. 🟦 우광택: 해결하기

서로 다른 연산이므로 둘 다 남기고 표시 3줄만 지웁니다.
```bash
python3 - << 'EOF'
p = 'src/calculator.py'
lines = open(p, encoding='utf-8').readlines()
lines = [l for l in lines if not l.startswith(('<<<<<<< ', '=======', '>>>>>>> '))]
open(p, 'w', encoding='utf-8').writelines(lines)
EOF
cat src/calculator.py
printf '10\n/\n4\n' | python3 -m src.calculator
```
표시 기호가 없고 마지막에 `2.5`가 나오면 커밋합니다.
```bash
git add src/calculator.py
git commit --no-edit
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `l.startswith((…))` | 충돌 표시로 시작하는 줄인지 확인. 그런 줄만 빼고 나머지는 모두 남김 |
| `cat 파일` | 파일 내용을 화면에 출력 |
| `printf '…\n' \| python3 -m src.calculator` | 키보드 대신 값을 자동으로 입력해 계산기를 실행. `\n` = 엔터, `\|` = 앞의 출력을 뒤 프로그램에 전달, `-m` = 모듈(src 폴더의 calculator)로 실행 |
| `git add src/calculator.py` | "이 파일의 충돌을 해결했다"고 Git에 알림 |
| `git commit --no-edit` | 합치기를 마무리하는 커밋. Git이 만든 기본 메시지를 그대로 사용 |

</details>

### 19-4. 🟦 우광택: 📝 기록 자동 작성 → push

(통째로 복사)
````bash
python3 - << 'EOF'
import os
p = 'docs/conflict-resolution.md'
s = open(p, encoding='utf-8').read()
s = s.replace('(우광택 작성 예정)', f"""- 해결: 우광택 / 상대: 손희진
- 상황: `src/calculator.py`의 "연산 등록" 줄 바로 아래에 나는 나눗셈(/), main에는 덧셈(+)·뺄셈(-)·곱셈(*) 등록이 먼저 들어가 **같은 위치**를 서로 다르게 수정 → 충돌
- 충돌 내용:

```txt
{os.environ['CONFLICT']}
```

- 증거: ![conflict-3](images/conflict-3.png)
- 해결 방법: 서로 다른 연산이라 둘 다 남김. `git merge origin/main` → 충돌 표시 3줄 삭제 → 실행 확인 → `git add` → `git commit --no-edit` → `git push`
- 결과: 계산기에서 덧셈(+)·뺄셈(-)·곱셈(*), 나눗셈(/) 모두 동작
- 배운 점: 같은 줄을 여러 명이 고칠 때는 머지 순서를 정하고, 뒤 순서 사람이 최신 main을 합쳐서 해결한다""")
open(p, 'w', encoding='utf-8').write(s)
EOF
git add docs/conflict-resolution.md docs/images/conflict-3.png
git commit -m "docs: 충돌 3번 해결 기록 (#$N)"
git push
````
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `s.replace('(… 작성 예정)', …)` | 기록 문서에서 내 자리 표시를 찾아 실제 기록으로 바꿈 |
| `os.environ['이름']` | 위에서 `export`로 기억해 둔 값을 꺼내 기록에 넣음 |
| `git add 파일` | 커밋에 넣을 파일을 고름 (스테이징) |
| `git commit -m "메시지"` | 고른 파일을 하나의 기록으로 저장. `-m` = message(메시지) |
| `git push` | 새 커밋을 GitHub에 올림. 이미 만든 PR에 자동으로 추가됨 |

</details>

내 연결 PR에 코멘트: `충돌 해결했습니다. 리뷰 부탁드립니다`

### 19-5. 🟥 이열형: 실행해 보고 리뷰

```bash
cd ~/codyssey_b2_2
git fetch
git switch feature/division-calculator
git pull
printf '10\n/\n4\n' | python3 -m src.calculator
git switch main
```
마지막에 `2.5`가 나오면 `OPERATIONS['/'] = divide` 줄에 [코멘트](#how-review):

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `git fetch` | GitHub의 최신 정보를 받아오기만 함 (내 파일에는 아직 합치지 않음) |
| `git switch 브랜치이름` | 이미 있는 브랜치로 이동 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `printf '…\n' \| python3 -m src.calculator` | 키보드 대신 값을 자동으로 입력해 계산기를 실행. `\n` = 엔터, `\|` = 앞의 출력을 뒤 프로그램에 전달, `-m` = 모듈(src 폴더의 calculator)로 실행 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |

</details>
```text
10 / 0을 입력하면 ZeroDivisionError로 프로그램이 멈출 것 같은데, 지금은 그대로 두는 건가요?
```

### 19-6. 🟦 우광택: 답글

[답글 다는 방법](#how-reply)
```text
네, 이번 과제는 Git 협업이 목적이라 기능은 간단히 두었습니다. 필요하면 별도 이슈로 추가하겠습니다.
```

### 19-7. 🟥 이열형: 승인

답글 확인 → 내 코멘트 아래 **Resolve conversation** → [**Approve**](#how-review)

### 19-8. 🟥 이열형: 머지

[머지 방법](#how-merge)대로 머지합니다.

---

<a id="step20"></a>
## STEP 20 · 🟥 이열형 — 제출 정리 PR 올리기

⏳ **시작 조건:** 나눗셈 연결 PR(STEP 19)이 머지되면


### 20-1. 팀 이름 정하기

따옴표 안만 우리 팀 이름으로 바꿉니다.
```bash
export TEAM="우리팀이름"
```

### 20-2. 브랜치와 git log 증거 만들기

```bash
cd ~/codyssey_b2_2
export N=13
git switch main
git pull
git switch -c feature/calculator-submission
git log --oneline --graph --all > docs/git-log.txt
head -20 docs/git-log.txt
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `cd ~/codyssey_b2_2` | 작업 폴더로 이동. `cd` = change directory(폴더 이동), `~` = 내 홈 폴더 |
| `export N=번호` | 이슈 번호를 `N`이라는 이름으로 기억. 아래 커밋 메시지의 `$N` 자리에 이 번호가 들어감. 터미널을 닫으면 사라짐 |
| `git switch main` | `main` 브랜치로 이동. `switch` = 브랜치 바꾸기 |
| `git pull` | GitHub의 최신 내용을 내 컴퓨터로 받아와 합침 |
| `git switch -c 브랜치이름` | 새 브랜치를 만들고 바로 이동. `-c` = create(만들기) |
| `git log --oneline --graph --all > 파일` | 전체 커밋 기록을 파일로 저장. `--graph` = 브랜치 갈라짐을 선으로 표시, `--all` = 모든 브랜치 포함, `>` = 화면 대신 파일에 쓰기 |
| `head -20 파일` | 파일의 앞 20줄만 보기 |

</details>

### 20-3. 제출 문서 만들기

```bash
cat > SUBMISSION.md << 'EOF'
# Submission Index

## Team
- 팀명: @팀명@
- 저장소: https://github.com/yhlee53/codyssey_b2_2
- 결과물: (A) 유틸 함수 모음 — 4칙연산 계산기 (`python3 -m src.calculator`)

## Member PRs
| 이름 | 담당 | 만든 이슈 | 만든 PR | 리뷰한 PR | Git 실습 |
|---|---|---|---|---|---|
| 이열형 | 계산기·팀장 | [#11](https://github.com/yhlee53/codyssey_b2_2/issues/11) [#12](https://github.com/yhlee53/codyssey_b2_2/issues/12) [#13](https://github.com/yhlee53/codyssey_b2_2/issues/13) | @calculator-setup@ @calculator-submission@ | @division-function@ @division-calculator@ | [revert 확인](docs/troubleshooting-log.md#ts-revert) |
| 이경희 | 덧셈 | [#15](https://github.com/yhlee53/codyssey_b2_2/issues/15) [#16](https://github.com/yhlee53/codyssey_b2_2/issues/16) | @addition-function@ @addition-calculator@ | @calculator-setup@ @calculator-submission@ | [amend](docs/troubleshooting-log.md#ts-amend) |
| 함선우 | 뺄셈 | [#17](https://github.com/yhlee53/codyssey_b2_2/issues/17) [#18](https://github.com/yhlee53/codyssey_b2_2/issues/18) | @subtraction-function@ @subtraction-calculator@ | @addition-function@ @addition-calculator@ | [reset](docs/troubleshooting-log.md#ts-reset), [충돌 1](docs/conflict-resolution.md#conflict-1) |
| 손희진 | 곱셈 | [#19](https://github.com/yhlee53/codyssey_b2_2/issues/19) [#20](https://github.com/yhlee53/codyssey_b2_2/issues/20) | @multiplication-function@ @multiplication-calculator@ | @subtraction-function@ @subtraction-calculator@ | [stash](docs/troubleshooting-log.md#ts-stash), [충돌 2](docs/conflict-resolution.md#conflict-2) |
| 우광택 | 나눗셈 | [#21](https://github.com/yhlee53/codyssey_b2_2/issues/21) [#22](https://github.com/yhlee53/codyssey_b2_2/issues/22) | @division-function@ @division-calculator@ | @multiplication-function@ @multiplication-calculator@ | [revert](docs/troubleshooting-log.md#ts-revert), [충돌 3](docs/conflict-resolution.md#conflict-3) |

## Key Docs
- [CONTRIBUTING](docs/CONTRIBUTING.md) · [충돌 기록](docs/conflict-resolution.md) · [트러블슈팅](docs/troubleshooting-log.md)

## Evidence
- git log: [docs/git-log.txt](docs/git-log.txt)
- main 보호 설정: ![branch protection](docs/images/branch-protection.png)
EOF
```

### 20-4. PR 번호 자동으로 채우기

```bash
curl -s "https://api.github.com/repos/yhlee53/codyssey_b2_2/pulls?state=all&per_page=100" > ~/prs.json
python3 - << 'EOF'
import json, os, re
base = 'https://github.com/yhlee53/codyssey_b2_2/pull/'
prs = json.load(open(os.path.expanduser('~/prs.json'), encoding='utf-8'))
num = {}
for x in prs:
    if x['merged_at']:
        num[x['head']['ref'].replace('feature/', '')] = x['number']
num['calculator-submission'] = max(x['number'] for x in prs) + 1
s = open('SUBMISSION.md', encoding='utf-8').read().replace('@팀명@', os.environ['TEAM'])
s = re.sub('@([a-z-]+)@', lambda m: f"[#{num[m[1]]}]({base}{num[m[1]]})" if m[1] in num else m[0], s)
open('SUBMISSION.md', 'w', encoding='utf-8').write(s)
print('못 채운 칸:', re.findall('@[a-z-]+@', s) or '없음')
EOF
rm ~/prs.json
cat SUBMISSION.md
```
`못 채운 칸: 없음`이 나오면 성공입니다.

<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `curl -s "주소" > ~/prs.json` | GitHub에서 우리 저장소의 PR 목록을 받아 파일로 저장. `-s` = silent(진행 표시 숨김) |
| `python3 - << 'EOF' … EOF` | 두 `EOF` 사이의 파이썬 코드를 실행. `-` = 파일 대신 이어지는 글을 코드로 읽으라는 뜻 |
| `num[…] = x['number']` | 브랜치 이름과 PR 번호를 짝지음 (예: `addition-function` → 23) |
| `max(…) + 1` | 지금 만들 제출 PR은 아직 번호가 없으므로 마지막 PR 번호 + 1로 계산 |
| `re.sub('@…@', …)` | 문서의 `@addition-function@` 같은 자리를 실제 PR 링크로 바꿈 |
| `rm ~/prs.json` | 다 쓴 임시 파일 삭제 |

</details>

### 20-5. 커밋하고 올리기

```bash
git add SUBMISSION.md docs/git-log.txt
git commit -m "docs: SUBMISSION 인덱스와 git log 증빙 추가 (#$N)"
git push -u origin feature/calculator-submission
```
<details>
<summary>명령어 뜻 보기</summary>

| 명령어 | 뜻 |
|---|---|
| `git add 파일` | 커밋에 넣을 파일을 고름 (스테이징) |
| `git commit -m "메시지"` | 고른 파일을 하나의 기록으로 저장. `-m` = message(메시지) |
| `git push -u origin 브랜치이름` | 내 브랜치를 GitHub에 올림. `origin` = GitHub 저장소의 별명, `-u` = 연결을 기억해 다음부터 `git push`만 쳐도 되게 함 |

</details>

### 20-6. PR 만들기

([방법](#how-pr)) · Reviewers: **🟧 이경희**

제목:
```text
docs: SUBMISSION 인덱스와 git log 증빙 추가
```

본문:
```text
Closes #13

## What
- SUBMISSION.md에 팀원별 이슈·PR·증빙 링크 정리, docs/git-log.txt 추가
## Why
- 평가자가 팀원별 기여와 증빙을 한 곳에서 확인할 수 있게 하기 위해
## How
- 문서의 링크를 직접 눌러 모두 열리는지 확인
```

---

<a id="step21"></a>
## STEP 21 · 🟧 이경희 ↔ 🟥 이열형 — 마지막 확인 → 머지 → 제출 🎉

⏳ **시작 조건:** 이열형이 제출 정리 PR을 올리면


### 21-1. 🟧 이경희: 리뷰

PR의 **Files changed**에서 `SUBMISSION.md`를 열고(**⋯ → View file**) 링크를 하나씩 눌러 봅니다. 발견한 점이나 질문을 [코멘트](#how-review)로 남깁니다. 예:
```text
git-log.txt에는 이 제출 PR의 머지 기록이 빠져 있는데, 머지 전에 만든 파일이라 그런 건가요?
```

### 21-2. 🟥 이열형: 답글

[답글 다는 방법](#how-reply) (고칠 것이 있으면 고쳐서 push)
```text
네, 머지 전에 저장한 기록이라 이 PR의 머지 커밋은 포함되지 않습니다.
```

### 21-3. 🟧 이경희: 승인

답글 확인 → 내 코멘트 아래 **Resolve conversation** → [**Approve**](#how-review)

### 21-4. 🟥 이열형: 머지

[머지 방법](#how-merge)대로 머지합니다.

### 21-5. 🟥 이열형: 제출

저장소 주소 `https://github.com/yhlee53/codyssey_b2_2` 제출
