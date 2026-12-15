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

- 참여자: 함선우
- 상황: `git add .`로 개인 메모(memo.txt)까지 커밋함 (push 전)
- 명령: `git reset --soft HEAD~1` → `git restore --staged memo.txt` → 다시 커밋
- 결과 (reset 전):

```txt
c97e7cb feat: 뺄셈 함수 substract 추가 (#18)

 memo.txt                 | 1 +
 src/subtraction_utils.py | 3 +++
 2 files changed, 4 insertions(+)
```

- 결과 (reset 후):

```txt
2830955 feat: 뺄셈 함수 substract 추가 (2)

 src/subtraction_utils.py | 3 +++
 1 file changed, 3 insertions(+)
```

- 증거: ![reset](images/reset.png)
- 주의: push 후에는 reset 대신 revert를 써야 한다 (force push 금지)
- 왜: --soft는 작업 내용을 잃지 않고 커밋만 취소한다 (--hard는 변경까지 지워져 위험)

<a id="ts-stash"></a>
## 3. git stash / git stash pop — 손희진

(손희진 작성 예정)

<a id="ts-revert"></a>
## 4. git revert — 우광택, 이열형

(우광택 작성 예정)
