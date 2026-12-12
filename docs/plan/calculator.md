# 이열형 — 팀장 (모든 PR 머지) + 계산기 본체

- 내 파일: `src/calculator.py`
- 내가 PR을 올리면 → **이경희**가 리뷰·승인
- 나는 → **우광택**이 올린 PR을 리뷰·승인
- 나는 팀원 PR을 **머지**하는 사람입니다
- 📸 내 증거자료: `docs/images/branch-protection.png`, `docs/git-log.txt` → [SUBMISSION.md](../../SUBMISSION.md)에 링크

## 체크리스트 (순서대로)
- [ ] STEP 0 내 컴퓨터 준비
- [ ] STEP 1 계획 문서 PR 머지
- [ ] STEP 2 main 보호 설정 + 📸 캡처
- [ ] STEP 3 📢 진행 공지 이슈 만들기
- [ ] STEP 4 준비 PR 올리기 → 리뷰 반영 → 머지
- [ ] STEP 5 📢 "2단계 시작" 공지
- [ ] STEP 6 우광택 함수 PR 리뷰 (revert 요청)
- [ ] STEP 7 함수 PR 4개 머지 → 📢 "3단계 시작" 공지
- [ ] STEP 8 연결 PR 4개를 순서대로 머지 (우광택 연결 PR 리뷰 포함)
- [ ] STEP 9 📢 "계산기 완성" 공지 → 제출 정리 PR → 머지 → 제출

---

## 웹에서 자주 하는 일 (필요할 때 여기 보기)

### 🔀 A. 팀원 PR 머지하는 방법
1. 저장소 → **Pull requests** 탭 → 머지할 PR 클릭
2. 확인할 것 3가지
   - 오른쪽 **Reviewers**에 초록색 체크 ✅ (승인됨)
   - 본문에 `Closes #번호`가 있음
   - 아래쪽에 "This branch has no conflicts" (충돌 없음)
3. 초록색 **Merge pull request** 버튼 옆 ▼ → **Create a merge commit** 선택
4. **Merge pull request** → **Confirm merge** 클릭
5. **Delete branch** 클릭

### 👀 B. 리뷰하는 방법
1. PR 클릭 → 위쪽 **Files changed** 탭
2. 코드 줄에 마우스를 올리면 왼쪽에 파란 **+** 가 보임 → 클릭
3. 코멘트 작성 → **Start a review**
4. 오른쪽 위 **Review changes**(또는 **Submit review**) → **Comment** 선택 → **Submit review**
5. 작성자가 고치고 답글을 달면 → 다시 **Review changes** → **Approve** → **Submit review**

### 📸 C. 캡처해서 저장하는 방법
- Mac: `Cmd + Shift + 4` → 마우스로 영역 드래그 → 바탕화면에 저장됨
- Windows: `Win + Shift + S` → 영역 드래그 → 오른쪽 아래 알림 클릭 → 저장 (그림 폴더 > 스크린샷)

캡처 직후 아래 명령으로 **가장 최근 캡처**를 저장소로 옮깁니다. (파일 이름은 각 STEP에 적힘)
```bash
# Mac
mv "$(ls -t ~/Desktop/*.png | head -1)" docs/images/파일이름.png
# Windows (Git Bash)
mv "$(ls -t ~/Pictures/Screenshots/*.png | head -1)" docs/images/파일이름.png
```

---

## STEP 0. 내 컴퓨터 준비 (처음 한 번)

> Mac은 **터미널**, Windows는 **Git Bash**를 열어서 아래를 한 줄씩 붙여넣습니다.

```bash
cd ~
git clone https://github.com/yhlee53/codyssey_b2_2.git
cd ~/codyssey_b2_2
git config user.name "이열형"
git config user.email "GitHub에-등록한-이메일@example.com"
git config pull.rebase false
python3 --version
```
- 마지막 줄에서 `Python 3.10` 이상이 나오면 OK
- Windows에서 `python3`가 안 되면 한 번만 실행: `echo "alias python3=python" >> ~/.bashrc && source ~/.bashrc`
- `git push` 때 비밀번호를 물으면: GitHub → 오른쪽 위 프로필 → Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token → `repo` 체크 → 생성된 토큰을 비밀번호 대신 붙여넣기
- 알림 받기 설정 (한 번만)
  1. 저장소 첫 화면 `https://github.com/yhlee53/codyssey_b2_2` 에서 저장소 이름과 같은 줄 **오른쪽 끝**의 눈 모양 **👁 Watch** 버튼 → **All Activity** 선택 (버튼 글자가 **Unwatch**로 바뀌면 완료)
  2. **Issues** 탭 → 맨 위 **📢 진행 공지** 이슈 → 오른쪽 **Notifications**의 **Subscribe** 클릭 (STEP 3에서 이슈를 만든 뒤에)
  3. 알림 확인: 화면 맨 위 오른쪽, **프로필 사진 바로 왼쪽의 받은편지함 모양 📥 아이콘** 클릭 (새 알림이 있으면 파란 점이 붙음)
     ```
     [🔍 검색] [Copilot ▾] | [+ ▾] [◎] [⇄] [📖] [📥] [👤]
                                                   ↑ 알림
     ```
     - ◎ = 이슈 목록, ⇄ = PR 목록, 📖 = 내 저장소, **📥 = 알림**, 👤 = 내 계정
     - 아이콘을 못 찾으면 주소창에 `https://github.com/notifications`
     - 같은 알림이 GitHub 가입 이메일로도 옵니다

## STEP 1. 계획 문서 PR 머지 (가장 먼저)

1. 저장소 → **Pull requests** → `feature/calculator-plan` PR(이 문서들이 들어 있는 PR) 클릭
2. 위 **🔀 A** 방법으로 머지 (아직 보호 설정 전이라 승인 없이 머지 가능)

## STEP 2. main 보호 설정 + 📸 캡처

1. 저장소 → 위쪽 **Settings** 탭 → 왼쪽 **Branches**
2. **Add branch protection rule** (또는 **Add classic branch protection rule**) 클릭
3. 아래처럼 설정
   - Branch name pattern: `main`
   - ✅ **Require a pull request before merging**
   - ✅ 그 아래 **Require approvals** → 숫자 `1`
   - ✅ **Do not allow bypassing the above settings** (팀장인 나도 직접 push 못 하게)
4. 맨 아래 **Create** 클릭
5. 📸 설정된 화면을 캡처한 뒤 터미널에서:
```bash
cd ~/codyssey_b2_2
git switch main
git pull
mkdir -p docs/images
mv "$(ls -t ~/Desktop/*.png | head -1)" docs/images/branch-protection.png
```
(Windows는 위 **📸 C**의 Windows 명령 사용) → 이 파일은 STEP 4에서 커밋됩니다.

6. **Settings → Collaborators**에서 팀원 4명이 모두 초대를 수락했는지 확인 (Pending이면 수락 요청)

## STEP 3. 📢 진행 공지 이슈 만들기 (팀 공지판, 한 번만)

1. 저장소 위쪽 **Issues** 탭 → 오른쪽 위 초록색 **New issue**
2. 제목: `📢 진행 공지`
3. 본문 (팀원 아이디는 실제 아이디로 바꿔서):
```
@aha645 @balsamncedar @jin1732 @yerihanview
진행 상황은 이 이슈에 코멘트로 공지합니다.
오른쪽 Notifications의 Subscribe를 눌러 주세요. 공지를 읽으면 👍 눌러 주세요.
```
4. **Submit new issue** 클릭 → 주소창 끝 숫자가 **9** 인지 확인 (`.../issues/9`)
5. 이슈 화면 오른쪽 아래 **Pin issue** 클릭 → Issues 목록 맨 위에 고정됨

> 앞으로 공지는: **Issues** → 맨 위 **📢 진행 공지** → 맨 아래 **Add a comment** 칸에 작성 → **Comment**

## STEP 4. 준비 PR 올리기 → 리뷰 반영 → 머지

### 4-1. 이슈 2개 미리 만들기
> 이슈 번호를 팀 전체가 미리 정해 두었습니다. **이열형이 STEP 4-4(준비 PR)까지 끝낼 때까지 팀원은 이슈·PR을 만들지 않습니다.**

1. **Issues → New issue** → 제목 `[Calculator] 계산기 뼈대와 협업 문서 틀 만들기` → **Submit new issue**
   → 주소창 끝 숫자가 **10** 인지 확인
2. 다시 **New issue** → 제목 `[Docs] 제출 인덱스와 git log 정리` → **Submit new issue**
   → 주소창 끝 숫자가 **11** 인지 확인 (STEP 9에서 사용)

> ⚠️ 번호가 다르면 아래 명령어와 PR 본문에 실제 번호를 쓰고, 📢 진행 공지에 알립니다.

### 4-2. 브랜치 만들고 파일 만들기 (아래 블록을 통째로 복사해서 붙여넣기)
```bash
cd ~/codyssey_b2_2
export N=10        # ← 준비 이슈 번호
git switch main
git pull
git switch -c feature/calculator-setup
git rm -q team/member_example.md
echo "__pycache__/" > .gitignore
```

**계산기 본체 만들기** (통째로 복사)
```bash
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

**협업 규칙 문서** (통째로 복사)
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
- 예) `feat: 덧셈 함수 add 추가 (#3)`
- 금지: `update`, `fix`, `temp`, `wip`, `final`, `수정` 처럼 무엇을 왜 바꿨는지 모르는 메시지

## PR 규칙
- 본문에 `Closes #이슈번호`, What(무엇을) / Why(왜) / How(어떻게 확인했나)
- 리뷰어 1명 지정 → 승인 1개 → 팀장이 Create a merge commit으로 머지

## 코드 리뷰 규칙
- "LGTM"(Looks Good To Me = "제가 보기엔 좋아요")이나 "좋아요"만 쓰지 않는다
- 특정 줄에 질문·제안·위험 지적 중 1개 이상 (예: "음수 예시도 docstring에 넣으면 좋겠어요")
- 작성자는 반영한 뒤 커밋 해시와 함께 답글을 단다

## 충돌이 나면
1. 팀장이 충돌 난 PR에 "충돌 해결 부탁" 코멘트
2. PR 작성자가 `git merge origin/main` → 충돌 표시 정리 → 실행 확인 → 커밋 → push
3. `docs/conflict-resolution.md`의 내 칸에 기록, 캡처는 `docs/images/`
EOF
```

**트러블슈팅 기록 틀** (통째로 복사)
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

**충돌 기록 틀** (통째로 복사)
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

### 4-3. 확인 · 커밋 · push
```bash
git add -A
git status
git commit -m "feat: 계산기 뼈대와 협업 문서 틀 추가 (#$N)"
git push -u origin feature/calculator-setup
```
`git status`에 `src/calculator.py`, `docs/...`, `docs/images/branch-protection.png`, `.gitignore`가 보이면 정상입니다.

### 4-4. PR 만들기 (웹)
1. 저장소에 노란 줄 **Compare & pull request** 클릭 (안 보이면 Pull requests → New pull request → compare를 `feature/calculator-setup`)
2. 제목: `feat: 계산기 뼈대와 협업 문서 틀 추가`
3. 본문:
```
Closes #10

## What
- src/calculator.py 뼈대, CONTRIBUTING / 기록 문서 틀, .gitignore, main 보호 설정 캡처
## Why
- 연산별 파일로 계산기를 만들고, 팀원이 기록할 자리를 미리 나누기 위해
## How
- python3 -m src.calculator 실행 시 숫자 입력을 받으면 정상 (연산 등록 전이라 계산은 아직 안 됨)
```
4. 오른쪽 **Reviewers** ⚙️ → **이경희** 선택 → **Create pull request** → 이 PR이 **#12** 가 됩니다

### 4-5. 리뷰 반영 (⏳ 이경희가 "커밋 타입에 test: 추가" 코멘트를 달면)
```bash
cd ~/codyssey_b2_2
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
마지막 줄의 앞 7글자(커밋 해시)를 복사 → PR **Conversation** 탭에서 이경희 코멘트 아래 **Reply** 칸에 `반영했습니다 (커밋 abc1234)` → **Comment** → **Resolve conversation**

### 4-6. 머지 (⏳ 이경희가 Approve 하면)
위 **🔀 A** 방법으로 머지.

## STEP 5. 📢 "2단계 시작" 공지
**Issues → 📢 진행 공지 → Add a comment**:
```
준비 PR 머지 완료! 2단계 시작해 주세요.
1) 먼저 이슈를 순서대로 만들어 주세요 (번호가 미리 정해져 있습니다)
   이경희(#13, #14) → 함선우(#15, #16) → 손희진(#17, #18) → 우광택(#19, #20)
   앞 사람이 이 이슈에 "이슈 만들었습니다" 코멘트를 달면 다음 사람 차례입니다.
2) PR은 우광택님의 "이슈 만들기 끝" 코멘트 뒤에 올려 주세요.
각자 문서의 2단계 STEP을 따라 하면 됩니다.
```
→ **Comment**

## STEP 6. 우광택 함수 PR 리뷰 — revert 요청 (⏳ 우광택이 PR을 올리면)

우광택은 일부러 `a / b`를 `a // b`로 바꾼 커밋을 push합니다.
1. PR → **Files changed** → `return a // b` 줄의 **+** → 코멘트:
   ```
   divide(10, 4)가 2.5가 아니라 2가 됩니다. 이미 push된 커밋이니 git revert로 되돌려 주세요.
   ```
   → **Start a review** → **Review changes → Comment → Submit review**
2. 우광택이 revert 후 답글을 달면 확인:
```bash
cd ~/codyssey_b2_2
git fetch
git switch feature/division-function
git pull
python3 -c "from src.division_utils import divide; print(divide(10, 4))"
git switch main
```
`2.5`가 나오면 → 답글 `확인했습니다. 2.5 정상입니다` → **Review changes → Approve → Submit review**

## STEP 7. 함수 PR 4개 머지 → 📢 "3단계 시작" 공지

1. 아래 PR이 각각 승인되고 작성자가 "머지 부탁" 코멘트를 달면 **🔀 A**로 머지 (순서 상관없음)
   - 이경희 덧셈 함수 / 함선우 뺄셈 함수 / 손희진 곱셈 함수 / 우광택 나눗셈 함수
2. 4개 모두 머지되면 **📢 진행 공지**에 코멘트:
```
함수 PR 4개 모두 머지됐습니다! 3단계 시작해 주세요.
4명 모두 지금 바로 "계산기 연결 PR"을 만들어 올려 주세요.
머지 순서: 덧셈 → 뺄셈 → 곱셈 → 나눗셈 (뒤 순서는 충돌 해결 요청 코멘트를 기다려 주세요)
```

## STEP 8. 연결 PR 4개를 순서대로 머지

> 반드시 **덧셈 → 뺄셈 → 곱셈 → 나눗셈** 순서. 뒤 PR에는 앞 PR 머지 후 충돌이 생기는 것이 정상(실습)입니다.

| 순서 | 할 일 |
|---|---|
| ① | 덧셈 연결 PR: 함선우 승인 확인 → **🔀 A** 머지 → **뺄셈 연결 PR**에 코멘트 `덧셈 연결 머지했습니다. 충돌 해결 부탁드립니다 🙏` |
| ② | 뺄셈 연결 PR: 함선우가 충돌 해결 push + 손희진 승인 → "This branch has no conflicts" 확인 → 머지 → **곱셈 연결 PR**에 같은 코멘트 |
| ③ | 곱셈 연결 PR: 손희진 해결 + 우광택 승인 → 머지 → **나눗셈 연결 PR**에 같은 코멘트 |
| ④ | 나눗셈 연결 PR: 우광택 해결 → **내가 리뷰** (아래) → 승인 → 머지 |

④ 리뷰: 우광택 나눗셈 연결 PR → **Files changed** → `OPERATIONS['/'] = divide` 줄 **+** → 코멘트 `+ - * / 4개 등록이 모두 남아 있는지 확인했습니다.` → 확인 명령:
```bash
cd ~/codyssey_b2_2
git fetch
git switch feature/division-calculator
git pull
printf '10\n/\n4\n' | python3 -m src.calculator
git switch main
```
마지막에 `2.5`가 나오면 → **Approve** → 머지

## STEP 9. 📢 "계산기 완성" 공지 → 제출 정리 PR

### 9-1. 공지
**📢 진행 공지**에: `계산기 완성! 제출 정리 PR을 올립니다. 이경희님 리뷰 부탁드립니다.`

### 9-2. 이슈 · 브랜치 · git log 증거
제출 이슈 **#11** 은 STEP 4-1에서 이미 만들었습니다. 바로 아래를 실행:
```bash
cd ~/codyssey_b2_2
export N=11        # ← 제출 이슈 번호
git switch main
git pull
git switch -c feature/calculator-submission
git log --oneline --graph --all > docs/git-log.txt
head -20 docs/git-log.txt
printf '10\n/\n4\n' | python3 -m src.calculator
```

### 9-3. SUBMISSION.md 만들기 (통째로 복사)
```bash
cat > SUBMISSION.md << 'EOF'
# Submission Index

## Team
- 팀명: (팀명)
- 저장소: https://github.com/yhlee53/codyssey_b2_2
- 결과물: (A) 유틸 함수 모음 — 4칙연산 계산기 (`python3 -m src.calculator`)

## Member PRs
| 이름 | 담당 | 만든 이슈 | 만든 PR | 리뷰한 PR | Git 실습 |
|---|---|---|---|---|---|
| 이열형 | 계산기·팀장 | #9 #10 #11 | #준비 #제출 | #나눗셈함수 #나눗셈연결 | [revert 확인](docs/troubleshooting-log.md#ts-revert) |
| 이경희 | 덧셈 | #13 #14 | #함수 #연결 | #준비 #제출 | [amend](docs/troubleshooting-log.md#ts-amend) |
| 함선우 | 뺄셈 | #15 #16 | #함수 #연결 | #덧셈함수 #덧셈연결 | [reset](docs/troubleshooting-log.md#ts-reset), [충돌 #1](docs/conflict-resolution.md#conflict-1) |
| 손희진 | 곱셈 | #17 #18 | #함수 #연결 | #뺄셈함수 #뺄셈연결 | [stash](docs/troubleshooting-log.md#ts-stash), [충돌 #2](docs/conflict-resolution.md#conflict-2) |
| 우광택 | 나눗셈 | #19 #20 | #함수 #연결 | #곱셈함수 #곱셈연결 | [revert](docs/troubleshooting-log.md#ts-revert), [충돌 #3](docs/conflict-resolution.md#conflict-3) |

## Key Docs
- [CONTRIBUTING](docs/CONTRIBUTING.md) · [충돌 기록](docs/conflict-resolution.md) · [트러블슈팅](docs/troubleshooting-log.md)

## Evidence
- git log: [docs/git-log.txt](docs/git-log.txt)
- main 보호 설정: ![branch protection](docs/images/branch-protection.png)
EOF
```

### 9-4. PR 번호 채우기
1. 웹에서 **Pull requests → Closed** 탭을 열어 각 PR 번호 확인 (제목 옆 `#12` 등), **Issues → Closed**에서 이슈 번호 확인
2. 파일 열기:
```bash
open -e SUBMISSION.md        # Mac (텍스트 편집기)
# notepad SUBMISSION.md      # Windows
```
3. "만든 이슈" 칸은 미리 채워져 있습니다. "만든 PR"·"리뷰한 PR" 칸의 `#준비`, `#함수`, `#연결`, `#덧셈함수` 같은 자리를 실제 PR 번호(`#21` 등)로 바꾸고, `(팀명)`을 채우고 저장
   - GitHub는 `#12`를 자동으로 그 PR 링크로 바꿔 줍니다

### 9-5. 커밋 · PR · 머지
```bash
git add SUBMISSION.md docs/git-log.txt
git commit -m "docs: SUBMISSION 인덱스와 git log 증빙 추가 (#$N)"
git push -u origin feature/calculator-submission
```
PR 만들기(본문 `Closes #11`, What/Why/How) → 리뷰어 **이경희** → 이경희 코멘트 반영 → 승인 → **🔀 A** 머지

### 9-6. 제출 🎉
**📢 진행 공지**에 `최종 머지 완료. 저장소 URL로 제출합니다!` → 저장소 URL `https://github.com/yhlee53/codyssey_b2_2` 제출
