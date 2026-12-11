# 우광택 — 나눗셈 (Division)

- 내 파일: `src/division_utils.py`
- 내가 PR을 올리면 → **이열형**이 리뷰·승인
- 나는 → **손희진**이 올린 PR을 리뷰·승인
- 머지는 내가 하지 않음 → 승인 받으면 팀장(이열형)에게 머지 요청
- Git 실습: `git revert` + **충돌 #3 해결**
- 📸 내 증거자료
  - `docs/images/revert.png` → 📝 [troubleshooting-log.md#ts-revert](../troubleshooting-log.md#ts-revert)
  - `docs/images/conflict-3.png` → 📝 [conflict-resolution.md#conflict-3](../conflict-resolution.md#conflict-3)
  - (기록은 명령어가 자동 작성)

## 체크리스트 (순서대로)
- [ ] STEP 0 내 컴퓨터 준비
- [ ] STEP 1 나눗셈 함수 PR + revert 실습 📸 → 머지 요청
- [ ] STEP 2 손희진 곱셈 함수 PR 리뷰 → 승인
- [ ] STEP 3 계산기 연결 PR 올리기
- [ ] STEP 4 손희진 곱셈 연결 PR 리뷰 → 승인
- [ ] STEP 5 충돌 #3 해결 📸 → 머지 요청 (마지막 → 계산기 완성)

## 웹에서 자주 하는 일 (필요할 때 여기 보기)

### 📝 A. PR 만드는 방법
1. `git push` 후 저장소에 노란 줄 **Compare & pull request** 클릭
   (안 보이면 **Pull requests → New pull request** → compare에서 내 브랜치 선택)
2. 제목 · 본문 입력 (각 STEP에 있음)
3. 오른쪽 **Reviewers** ⚙️ → **이열형** 선택 → **Create pull request**

### 👀 B. 리뷰하는 방법
1. PR 클릭 → 위쪽 **Files changed** 탭
2. 코드 줄에 마우스를 올리면 왼쪽에 파란 **+** → 클릭
3. 코멘트 작성 → **Start a review**
4. 오른쪽 위 **Review changes**(또는 **Submit review**) → **Comment** → **Submit review**
5. 작성자가 고치고 답글을 달면 → **Review changes** → **Approve** → **Submit review**

> "LGTM"(Looks Good To Me = 제가 보기엔 좋아요)이나 "좋아요"만 쓰면 안 됩니다. 어느 줄의 무엇을 고치면 좋을지 구체적으로 씁니다.

### 💬 C. 리뷰 반영 답글 · 머지 요청
- 리뷰 반영 후: PR **Conversation** 탭 → 리뷰 코멘트 아래 **Reply** → `반영했습니다 (커밋 abc1234)` → **Comment** → **Resolve conversation**
- 승인(✅) 받은 후: PR 맨 아래 코멘트 칸 → `@yhlee53 승인 완료, 머지 부탁드립니다` → **Comment**
- 머지 버튼은 내가 누르지 않습니다 (팀장 이열형이 머지)

### 📸 D. 캡처해서 저장하는 방법
- Mac: `Cmd + Shift + 4` → 영역 드래그 → 바탕화면에 저장
- Windows: `Win + Shift + S` → 영역 드래그 → 알림 클릭해서 저장 (그림 > 스크린샷 폴더)
- 저장 후 각 STEP의 `mv ...` 명령으로 저장소의 `docs/images/`로 옮깁니다

> ⚠️ 터미널을 새로 열었다면 먼저 `cd ~/codyssey_b2_2` 를 실행하고, 그 STEP의 `export N=...` 줄도 다시 실행하세요.

---

## STEP 0. 내 컴퓨터 준비 (처음 한 번, 지금 바로)

> Mac은 **터미널**, Windows는 **Git Bash**를 열고 한 줄씩 붙여넣습니다.

```bash
cd ~
git clone https://github.com/yhlee53/codyssey_b2_2.git
cd ~/codyssey_b2_2
git config user.name "우광택"
git config user.email "GitHub에-등록한-이메일@example.com"
git config pull.rebase false
python3 --version
```
- `Python 3.10` 이상이 나오면 OK
- Windows에서 `python3`가 안 되면 한 번만: `echo "alias python3=python" >> ~/.bashrc && source ~/.bashrc`
- `git push` 때 비밀번호를 물으면: GitHub → 프로필 → Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token → `repo` 체크 → 생성된 토큰을 비밀번호 대신 붙여넣기
- 알림 받기 설정 (한 번만)
  1. 저장소 첫 화면 `https://github.com/yhlee53/codyssey_b2_2` 에서 저장소 이름과 같은 줄 **오른쪽 끝**의 눈 모양 **👁 Watch** 버튼 → **All Activity** 선택 (버튼 글자가 **Unwatch**로 바뀌면 완료)
  2. **Issues** 탭 → 맨 위 **📢 진행 공지** 이슈 → 오른쪽 **Notifications**의 **Subscribe** 클릭 (이슈가 아직 없으면 이열형이 만든 뒤에)
  3. 알림 확인: 화면 맨 위 오른쪽, **프로필 사진 바로 왼쪽의 받은편지함 모양 📥 아이콘** 클릭 (새 알림이 있으면 파란 점이 붙음)
     ```
     [🔍 검색] [Copilot ▾] | [+ ▾] [◎] [⇄] [📖] [📥] [👤]
                                                   ↑ 알림
     ```
     - ◎ = 이슈 목록, ⇄ = PR 목록, 📖 = 내 저장소, **📥 = 알림**, 👤 = 내 계정
     - 아이콘을 못 찾으면 주소창에 `https://github.com/notifications`
     - 같은 알림이 GitHub 가입 이메일로도 옵니다

## STEP 1. 나눗셈 함수 PR + revert 실습 📸 (⏳ 📢 진행 공지에 "2단계 시작"이 올라오면)

### 1-1. 이슈 2개 만들기 (⏳ 손희진이 📢 진행 공지에 "이슈 만들었습니다" 코멘트를 달면)
> 이슈 번호를 미리 정해 두었기 때문에 **반드시 순서대로** 만듭니다: 이경희(#13, #14) → 함선우(#15, #16) → 손희진(#17, #18) → 우광택(#19, #20)

1. **Issues → New issue** → 제목 `[Division] 나눗셈 함수 divide 추가` → **Submit new issue**
   → 주소창 끝 숫자가 **19** 인지 확인 (`.../issues/19`)
2. 다시 **New issue** → 제목 `[Division] 계산기에 / 연결` → **Submit new issue**
   → 주소창 끝 숫자가 **20** 인지 확인 (3단계 연결 PR에서 사용)
3. **📢 진행 공지**에 코멘트: `이슈 #19, #20 만들었습니다. 이슈 만들기 끝! 모두 PR 진행해 주세요.`

> ⚠️ 번호가 다르면 아래 명령어의 `export N=`와 PR 본문의 `Closes #`에 **실제 번호**를 쓰고, 📢 진행 공지에 "제 이슈 번호가 #○○로 바뀌었습니다"라고 알립니다.

### 1-2. 브랜치 만들고 함수 파일 만들기 → push
```bash
cd ~/codyssey_b2_2
export N=19        # ← 함수 이슈 번호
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
`2.5`가 나오면 OK

### 1-3. PR 만들기 (**📝 A**)
> ⏳ PR은 내가 📢 진행 공지에 "이슈 만들기 끝" 코멘트를 단 **뒤에** 만듭니다 (이슈 번호 순서 보호). push까지는 먼저 해도 됩니다.

- 제목: `feat: 나눗셈 함수 divide 추가`
- 본문:
```
Closes #19

## What
- src/division_utils.py에 divide 함수 추가, revert 실습 기록
## Why
- 계산기 나눗셈 담당
## How
- python3 -c "from src.division_utils import divide; print(divide(10, 4))" → 2.5
```

### 1-4. 🔧 revert 실습 ① — 일부러 잘못된 커밋을 push
```bash
cat > src/division_utils.py << 'EOF'
def divide(a, b):
    """나눗셈. 예) divide(10, 4) -> 2.5"""
    return a // b
EOF
git commit -am "refactor: divide를 정수 나눗셈(//)으로 변경 (#$N)"
git push
```
→ PR에 코멘트: `@yhlee53 리뷰 부탁드립니다`

### 1-5. 🔧 revert 실습 ② — 되돌리기 (⏳ 이열형이 "git revert로 되돌려 주세요" 코멘트를 달면)
```bash
cd ~/codyssey_b2_2
export N=19        # ← 함수 이슈 번호
git switch feature/division-function
echo "===== revert 전 =====" && git log --oneline -2 && python3 -c "from src.division_utils import divide; print('divide(10, 4) =', divide(10, 4))"
export BEFORE="$(git log --oneline -2)"
git revert HEAD --no-edit
echo "===== revert 후 =====" && git log --oneline -3 && python3 -c "from src.division_utils import divide; print('divide(10, 4) =', divide(10, 4))"
export AFTER="$(git log --oneline -3)"
git push
```
- revert 전 `2`, revert 후 `2.5`가 나오고, 로그에 `Revert "refactor: ..."` 커밋이 새로 생기면 성공
- `--force` 없이 그냥 `git push`가 됩니다 (이게 revert를 쓰는 이유)

📸 **지금 터미널 화면 캡처** ("revert 전 / revert 후"가 보이게) → 바로 실행:
```bash
mkdir -p docs/images
mv "$(ls -t ~/Desktop/*.png | head -1)" docs/images/revert.png
# Windows는 위 줄 대신: mv "$(ls -t ~/Pictures/Screenshots/*.png | head -1)" docs/images/revert.png
```

### 1-6. 📝 기록 자동 작성 → push (통째로 복사)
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
- 왜: revert는 취소하는 커밋을 '추가'하는 방식이라 이미 공유된 브랜치에서도 안전하다""")
open(p, 'w', encoding='utf-8').write(s)
EOF
git add docs/troubleshooting-log.md docs/images/revert.png
git commit -m "docs: revert 실습 기록 (#$N)"
git push
git log --oneline -3
````
- 이열형 코멘트에 **💬 C** 답글: `revert 했습니다 (커밋 xxxxxxx)` ← 위 결과에서 `Revert "refactor..."` 줄 앞 7글자
- 이열형 승인 후 **💬 C** 머지 요청

## STEP 2. 손희진 곱셈 함수 PR 리뷰 (⏳ 손희진이 PR을 올리면)

1. **👀 B**로 `src/multiplication_utils.py`의 docstring 줄에 코멘트:
   ```
   0을 곱하는 예시(multiply(5, 0) -> 0)도 넣으면 경계값 동작이 잘 보일 것 같아요.
   ```
2. 손희진이 반영하고 답글을 달면 → **Approve**

## STEP 3. 계산기 연결 PR 올리기 (⏳ 📢 진행 공지에 "3단계 시작"이 올라오면 바로)

연결 이슈 **#20** 는 2단계에서 이미 만들었습니다. 바로 아래를 실행:
```bash
cd ~/codyssey_b2_2
export N=20        # ← 연결 이슈 번호 (STEP 5에서도 씀)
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
- 위 python 명령은 `src/calculator.py`의 "연산 등록" 줄 바로 아래에 2줄을 넣어 줍니다
- PR (**📝 A**): 제목 `feat: 계산기에 나눗셈(/) 연결`, 본문:
```
Closes #20

## What
- calculator.py에 나눗셈(/) 연산 등록
## Why
- 계산기에서 나눗셈을 쓸 수 있게 하기 위해
## How
- 충돌 해결 후 python3 -m src.calculator 로 확인 예정
```
- 이 PR은 **앞 순서 PR이 머지될 때까지 기다립니다** (그 뒤 충돌이 나는 것이 정상)

## STEP 4. 손희진 곱셈 연결 PR 리뷰 (⏳ 손희진이 충돌 해결 후 "리뷰 부탁" 코멘트를 달면, 빨리!)

> 이 PR이 먼저 머지되어야 내 충돌 실습이 시작됩니다.

1. **👀 B**로 `OPERATIONS['*'] = multiply` 줄에 코멘트:
   ```
   + - * 세 개 등록이 모두 남아 있고 3 * 4 = 12.0 나오는 것 확인했습니다.
   ```
2. 손희진이 답글을 달면 → **Approve**

## STEP 5. ⚔️ 충돌 #3 해결 📸 (⏳ 이열형이 내 연결 PR에 "충돌 해결 부탁" 코멘트를 달면)

### 5-1. main을 합쳐서 충돌 만들기
```bash
cd ~/codyssey_b2_2
export N=20        # ← 연결 이슈 번호
git switch feature/division-calculator
git fetch origin
git merge origin/main
```
`CONFLICT (content): Merge conflict in src/calculator.py` (또는 `충돌 (내용)`)이 나오면 **정상**입니다.

### 5-2. 충돌 표시 보기 + 📸 캡처
```bash
echo "===== 충돌 표시 =====" && sed -n '/^<<<<<<< /,/^>>>>>>> /p' src/calculator.py
export CONFLICT="$(sed -n '/^<<<<<<< /,/^>>>>>>> /p' src/calculator.py)"
```
- `<<<<<<< HEAD` ~ `=======` : **내 브랜치** 내용 (나눗셈(/))
- `=======` ~ `>>>>>>> origin/main` : **main**에 먼저 들어간 내용 (덧셈(+)·뺄셈(-)·곱셈(*))

📸 **지금 터미널 화면 캡처** (CONFLICT 메시지와 충돌 표시가 보이게) → 바로 실행:
```bash
mkdir -p docs/images
mv "$(ls -t ~/Desktop/*.png | head -1)" docs/images/conflict-3.png
# Windows는 위 줄 대신: mv "$(ls -t ~/Pictures/Screenshots/*.png | head -1)" docs/images/conflict-3.png
```

### 5-3. 해결: 둘 다 남기고 표시 3줄 지우기
```bash
python3 - << 'EOF'
p = 'src/calculator.py'
lines = open(p, encoding='utf-8').readlines()
lines = [l for l in lines if not l.startswith(('<<<<<<< ', '=======', '>>>>>>> '))]
open(p, 'w', encoding='utf-8').writelines(lines)
EOF
cat src/calculator.py
printf '10\n/\n4\n' | python3 -m src.calculator
git add src/calculator.py
git commit --no-edit
```
- 위 python 명령은 `<<<<<<<`, `=======`, `>>>>>>>` 표시 줄만 지워서 **양쪽 내용을 모두 남깁니다**
- `cat` 결과에 표시 기호가 없고, 계산 결과 `2.5`이 나오면 성공

### 5-4. 📝 기록 자동 작성 (통째로 복사)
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
- 해결 방법: 둘 다 남김(keep both). `git merge origin/main` → 충돌 표시 3줄 삭제 → 실행 확인 → `git add` → `git commit --no-edit` → `git push`
- 결과: 계산기에서 덧셈(+)·뺄셈(-)·곱셈(*), 나눗셈(/) 모두 동작
- 배운 점: 같은 줄을 여러 명이 고칠 때는 머지 순서를 정하고, 뒤 순서 사람이 최신 main을 합쳐서 해결한다""")
open(p, 'w', encoding='utf-8').write(s)
EOF
git add docs/conflict-resolution.md docs/images/conflict-3.png
git commit -m "docs: 충돌 #3 해결 기록 (#$N)"
git push
````

### 5-5. 알리기
내 연결 PR 맨 아래 코멘트: `충돌 해결하고 push했습니다. 리뷰 부탁드립니다` → 리뷰어 승인 후 **💬 C** 머지 요청

나눗셈 연결이 머지되면 계산기 완성입니다 🎉
