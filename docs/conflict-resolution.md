# Conflict Resolution Log

모든 충돌은 `src/calculator.py`의 "연산 등록" 위치(같은 줄)를 여러 명이 동시에 수정해서 생겼다.

| # | 해결한 사람 | 상대 | 바로가기 |
|---|---|---|---|
| 1 | 함선우 | 이경희 | [보기](#conflict-1) |
| 2 | 손희진 | 함선우 | [보기](#conflict-2) |
| 3 | 우광택 | 손희진 | [보기](#conflict-3) |

<a id="conflict-1"></a>
## 충돌 #1 — 함선우

- 해결: 함선우 / 상대: 이경희
- 상황: `src/calculator.py`의 "연산 등록" 줄 바로 아래에 나는 뺄셈(-), main에는 덧셈(+) 등록이 먼저 들어가 **같은 위치**를 서로 다르게 수정 → 충돌
- 충돌 내용:

```txt
<<<<<<< HEAD
from src.subtraction_utils import subtract
OPERATIONS['-'] = subtract
=======
from src.addition_utils import add
OPERATIONS['+'] = add
>>>>>>> origin/main
```

- 증거: ![conflict-1](images/conflict-1.png)
- 해결 방법: 서로 다른 연산이라 둘 다 남김. `git merge origin/main` → 충돌 표시 3줄 삭제 → 실행 확인 → `git add` → `git commit --no-edit` → `git push`
- 결과: 계산기에서 덧셈(+), 뺄셈(-) 모두 동작
- 배운 점: 같은 줄을 여러 명이 고칠 때는 머지 순서를 정하고, 뒤 순서 사람이 최신 main을 합쳐서 해결한다

<a id="conflict-2"></a>
## 충돌 #2 — 손희진

- 해결: 손희진 / 상대: 함선우
- 상황: `src/calculator.py`의 "연산 등록" 줄 바로 아래에 나는 곱셈(*), main에는 덧셈(+)·뺄셈(-) 등록이 먼저 들어가 **같은 위치**를 서로 다르게 수정 → 충돌
- 충돌 내용:

```txt
<<<<<<< HEAD
from src.multiplication_utils import multiply
OPERATIONS['*'] = multiply
=======
from src.subtraction_utils import subtract
OPERATIONS['-'] = subtract
from src.addition_utils import add
OPERATIONS['+'] = add
>>>>>>> origin/main
```

- 증거: ![conflict-2](images/conflict-2.png)
- 해결 방법: 서로 다른 연산이라 둘 다 남김. `git merge origin/main` → 충돌 표시 3줄 삭제 → 실행 확인 → `git add` → `git commit --no-edit` → `git push`
- 결과: 계산기에서 덧셈(+)·뺄셈(-), 곱셈(*) 모두 동작
- 배운 점: 같은 줄을 여러 명이 고칠 때는 머지 순서를 정하고, 뒤 순서 사람이 최신 main을 합쳐서 해결한다

<a id="conflict-3"></a>
## 충돌 #3 — 우광택

- 해결: 우광택 / 상대: 손희진
- 상황: `src/calculator.py`의 "연산 등록" 줄 바로 아래에 나는 나눗셈(/), main에는 덧셈(+)·뺄셈(-)·곱셈(*) 등록이 먼저 들어가 **같은 위치**를 서로 다르게 수정 → 충돌
- 충돌 내용:

```txt
<<<<<<< HEAD
from src.division_utils import divide
OPERATIONS['/'] = divide
=======
from src.multiplication_utils import multiply
OPERATIONS['*'] = multiply
from src.subtraction_utils import subtract
OPERATIONS['-'] = subtract
from src.addition_utils import add
OPERATIONS['+'] = add
>>>>>>> origin/main
```

- 증거: ![conflict-3](images/conflict-3.png)
- 해결 방법: 서로 다른 연산이라 둘 다 남김. `git merge origin/main` → 충돌 표시 3줄 삭제 → 실행 확인 → `git add` → `git commit --no-edit` → `git push`
- 결과: 계산기에서 덧셈(+)·뺄셈(-)·곱셈(*), 나눗셈(/) 모두 동작
- 배운 점: 같은 줄을 여러 명이 고칠 때는 머지 순서를 정하고, 뒤 순서 사람이 최신 main을 합쳐서 해결한다

## 충돌 마커 읽는 법과 판단 기준
- `<<<<<<< HEAD`: 현재 내가 체크아웃한 브랜치의 내용
- `=======`: 양쪽 내용의 경계
- `>>>>>>> 브랜치명`: 합치려는 상대 브랜치의 내용
- 마커는 한쪽을 무조건 선택하라는 의미가 아니라, 양쪽 의도와 최종 실행 결과를 비교해서 하나의 올바른 결과로 통합하라는 표시다.

### 비자명 충돌 판단 기준
- 각 충돌은 서로 다른 연산 함수처럼 기능 의도와 둘 다 필요한지 확인해야 한다.
- 다음 중 하나라도 있으면 비자명 충돌로 본다: 같은 줄에 서로 다른 의미의 코드가 추가됨, 한쪽 삭제와 다른쪽 수정이 겹침, 실행 순서나 import 이름이 변함.
- 단순 줄 위치만 겹치고 양쪽 구현을 그대로 합칠 수 있으면 일반 충돌로 본다.
- 비자명 충돌은 작성자와 상대 팀원이 함께 의도를 확인한 뒤 해결한다.

## 파일별 담당과 예방 규칙
| 파일 | 주 담당 | 공통 변경 방지 규칙 |
|---|---|---|
| `src/calculator.py` | 이열형 | 연산 추가 전에 최신 main을 받고, 큰 블록을 한 번에 수정한다. 여러 연산은 순서를 미리 정해 순차 머지한다. |
| `src/addition_utils.py` | 이경희 | 담당 구역 밖은 수정하지 않고 리뷰 요청한다. |
| `src/subtraction_utils.py` | 함선우 | 담당 구역 밖은 수정하지 않고 리뷰 요청한다. |
| `src/multiplication_utils.py` | 손희진 | 담당 구역 밖은 수정하지 않고 리뷰 요청한다. |
| `src/division_utils.py` | 우광택 | 담당 구역 밖은 수정하지 않고 리뷰 요청한다. |
| `docs/` | 작업 담당자 | 문서 충돌은 변경 위치와 머지 순서를 명시한다. |

예방 절차:
1. 작업 시작 전에 `git switch main && git pull --ff-only`를 실행한다.
2. feature 브랜치에서 짧은 단위로 작업하고 자주 최신 main을 merge 방식으로 합친다.
3. `src/calculator.py`처럼 공용 파일은 작업 순서를 이슈와 PR에서 명확히 한다.
4. 충돌이 예상되면 팀장이 먼저 해결 책임자와 짝을 지정한다.

## 문서 관계
- 협업 규칙: [CONTRIBUTING.md](CONTRIBUTING.md)
- 제출 증빙: [SUBMISSION.md](../SUBMISSION.md)
- 실수 복구 기록: [troubleshooting-log.md](troubleshooting-log.md)
