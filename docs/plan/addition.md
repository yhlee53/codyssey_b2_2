# 이경희 — 덧셈 (Addition)

- 내 파일: `src/addition_utils.py`
- 내가 PR을 올리면 → **함선우**가 리뷰·승인
- 나는 → **이열형**이 올린 PR을 리뷰·승인
- 머지는 내가 하지 않음 → 승인 받으면 팀장(이열형)에게 머지 요청
- Git 실습: `git commit --amend`
- 📸 내 증거자료: `docs/images/amend.png` → 📝 [troubleshooting-log.md#ts-amend](../troubleshooting-log.md#ts-amend) (명령어가 자동 작성)

## 체크리스트 (순서대로)
- [ ] STEP 0 내 컴퓨터 준비
- [ ] STEP 1 이열형 준비 PR 리뷰 → 승인
- [ ] STEP 2 덧셈 함수 PR + amend 실습 📸 → 머지 요청
- [ ] STEP 3 계산기 연결 PR → 머지 요청 (머지 1번째, 충돌 없음)
- [ ] STEP 4 이열형 제출 정리 PR 리뷰 → 승인

## 웹에서 자주 하는 일 (필요할 때 여기 보기)

### 📝 A. PR 만드는 방법
1. `git push` 후 저장소에 노란 줄 **Compare & pull request** 클릭
   (안 보이면 **Pull requests → New pull request** → compare에서 내 브랜치 선택)
2. 제목 · 본문 입력 (각 STEP에 있음)
3. 오른쪽 **Reviewers** ⚙️ → **함선우** 선택 → **Create pull request**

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
git config user.name "이경희"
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

## STEP 1. 이열형 준비 PR 리뷰 (⏳ 이열형이 PR을 올리고 나를 리뷰어로 지정하면)

1. **👀 B** 방법으로 `docs/CONTRIBUTING.md`의 `` `feat:` 기능 추가 / ... `` 줄에 코멘트:
   ```
   커밋 타입에 테스트 추가용 test: 도 넣으면 좋겠습니다.
   ```
2. 이열형이 반영하고 답글을 달면 → **Approve**

## STEP 2. 덧셈 함수 PR + amend 실습 📸 (⏳ 📢 진행 공지에 "2단계 시작"이 올라오면)

### 2-1. 이슈 2개 만들기 (⏳ 📢 진행 공지에 "2단계 시작"이 올라오면 바로)
> 이슈 번호를 미리 정해 두었기 때문에 **반드시 순서대로** 만듭니다: 이경희(#13, #14) → 함선우(#15, #16) → 손희진(#17, #18) → 우광택(#19, #20)

1. **Issues → New issue** → 제목 `[Addition] 덧셈 함수 add 추가` → **Submit new issue**
   → 주소창 끝 숫자가 **13** 인지 확인 (`.../issues/13`)
2. 다시 **New issue** → 제목 `[Addition] 계산기에 + 연결` → **Submit new issue**
   → 주소창 끝 숫자가 **14** 인지 확인 (3단계 연결 PR에서 사용)
3. **📢 진행 공지**에 코멘트: `이슈 #13, #14 만들었습니다. 함선우님 차례입니다.`

> ⚠️ 번호가 다르면 아래 명령어의 `export N=`와 PR 본문의 `Closes #`에 **실제 번호**를 쓰고, 📢 진행 공지에 "제 이슈 번호가 #○○로 바뀌었습니다"라고 알립니다.

### 2-2. 브랜치 만들고 함수 파일 만들기
```bash
cd ~/codyssey_b2_2
export N=13        # ← 함수 이슈 번호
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
마지막에 `5`가 나오면 OK

### 2-3. 🔧 amend 실습 (일부러 틀린 커밋 메시지 → 고치기)
```bash
git add src/addition_utils.py
git commit -m "update"
echo "===== amend 전 =====" && git log --oneline -1
export BEFORE="$(git log --oneline -1)"
git commit --amend -m "feat: 덧셈 함수 add 추가 (#$N)"
echo "===== amend 후 =====" && git log --oneline -1
export AFTER="$(git log --oneline -1)"
```
📸 **지금 터미널 화면 캡처** ("amend 전 / amend 후"가 보이게) → 바로 실행:
```bash
mkdir -p docs/images
mv "$(ls -t ~/Desktop/*.png | head -1)" docs/images/amend.png
# Windows는 위 줄 대신: mv "$(ls -t ~/Pictures/Screenshots/*.png | head -1)" docs/images/amend.png
```

### 2-4. 📝 기록 자동 작성 → push (통째로 복사)
```bash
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
```

### 2-5. PR 만들기 (**📝 A**)
> ⏳ PR은 우광택이 📢 진행 공지에 "이슈 만들기 끝" 코멘트를 단 **뒤에** 만듭니다 (이슈 번호 순서 보호). push까지는 먼저 해도 됩니다.

- 제목: `feat: 덧셈 함수 add 추가`
- 본문:
```
Closes #13

## What
- src/addition_utils.py에 add 함수 추가, amend 실습 기록
## Why
- 계산기 덧셈 담당
## How
- python3 -c "from src.addition_utils import add; print(add(2, 3))" → 5
```

### 2-6. 리뷰 반영 (⏳ 함선우가 "소수 예시도 넣어 주세요" 코멘트를 달면)
```bash
cd ~/codyssey_b2_2
export N=13        # ← 함수 이슈 번호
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
마지막 줄 앞 7글자(커밋 해시)로 **💬 C** 답글 → 함선우 승인 후 **💬 C** 머지 요청

## STEP 3. 계산기 연결 PR (⏳ 📢 진행 공지에 "3단계 시작"이 올라오면 바로)

> 나는 머지 **1번째**라 충돌이 없습니다.

연결 이슈 **#14** 는 2단계에서 이미 만들었습니다. 바로 아래를 실행:
```bash
cd ~/codyssey_b2_2
export N=14        # ← 연결 이슈 번호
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
printf '2\n+\n3\n' | python3 -m src.calculator
git commit -am "feat: 계산기에 덧셈(+) 연결 (#$N)"
git push -u origin feature/addition-calculator
```
- 위 python 명령은 `src/calculator.py`의 "연산 등록" 줄 바로 아래에 2줄을 넣어 줍니다. 계산 결과 `5.0`이 나오면 OK
- PR (**📝 A**): 제목 `feat: 계산기에 덧셈(+) 연결`, 본문:
```
Closes #14

## What
- calculator.py에 덧셈(+) 연산 등록
## Why
- 계산기에서 덧셈을 쓸 수 있게 하기 위해
## How
- printf '2\n+\n3\n' | python3 -m src.calculator → 5.0
```
- 함선우 리뷰 코멘트에 답글 → 승인 후 **💬 C** 머지 요청

## STEP 4. 이열형 제출 정리 PR 리뷰 (⏳ 이열형이 PR을 올리면, 마지막)

1. PR → **Files changed** → `SUBMISSION.md`의 링크를 직접 눌러 열리는지 확인
2. **👀 B**로 코멘트 예: `덧셈 PR 번호가 실제 PR과 맞는지 확인했습니다. 팀명 칸이 비어 있어요.`
3. 반영 확인 → **Approve**
