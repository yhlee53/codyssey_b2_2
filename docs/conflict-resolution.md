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
