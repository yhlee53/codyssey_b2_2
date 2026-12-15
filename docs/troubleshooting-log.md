# Troubleshooting Log

| 시나리오 | 담당 | 바로가기 |
|---|---|---|
| git commit --amend | 이경희 | [보기](#ts-amend) |
| git reset --soft HEAD~1 | 함선우 | [보기](#ts-reset) |
| git stash / stash pop | 손희진 | [보기](#ts-stash) |
| git revert | 우광택(실행), 이열형(PR 승인·머지) | [보기](#ts-revert) |

## 공통 재현 순서
1. 작업 전 `git status`로 브랜치와 변경 파일을 확인한다.
2. 오류가 난 커밋 또는 공유 여부를 먼저 판별한다.
3. push 전에는 amend/reset/stash 등으로 현재 작업을 정리하고, push 후에는 revert를 사용한다.
4. 명령 실행 후 `git status`, `git log --oneline -5`로 결과를 확인한다.
5. 캡처와 최종 커밋 해시를 해당 항목에 기록한다.

## 원격 반영 후 처리 규칙
- push 전 커밋은 amend/reset으로 수정할 수 있지만 팀원과 공유하기 전이어야 한다.
- push 후 커밋은 `git revert <커밋>`으로 취소 커밋을 추가한다.
- 원격 브랜치를 강제로 덮는 `git push --force`와 `git push --force-with-lease`는 이 팀에서 금지한다.
- 원격 main에서 바로 잘못된 커밋을 발견하면 새 수정 PR 또는 revert PR로 처리한다.

## rebase 위험과 안전 수칙
- rebase는 커밋의 부모와 해시를 다시 쓰므로 이미 push한 공유 커밋을 정리할 때 다른 팀원의 기록을 어긋나게 한다.
- 이 팀의 기본값은 `git config pull.rebase false`다.
- 미공유 feature 브랜치에서만 필요한 경우 rebase를 사용하고, 중단은 `git rebase --abort`, 완료 후 강제 push는 금지한다.
- 공유 브랜치에는 rebase 대신 merge를 사용하고 충돌 해결 커밋을 남긴다.
- 원격 기록을 취소해야 할 때는 rebase가 아니라 revert를 사용한다.

<a id="ts-amend"></a>
## 1. git commit --amend — 이경희

- 참여자: 이경희
- 상황: 덧셈 함수를 커밋하면서 메시지를 `update`로 써서 커밋 규칙을 어김 (push 전)
- 명령: `git commit --amend -m "feat: 덧셈 함수 add 추가 (#16)"`
- 결과: `218e77a update` → `3c7c955 feat: 덧셈 함수 add 추가 (#16)` (커밋 해시가 새로 바뀜)
- 증거: ![amend](images/amend.png)
- 주의: push 전에만 사용한다. push 후에 amend 하면 force push가 필요해 팀원 기록과 어긋난다
- 왜: 가장 최근 커밋의 메시지만 틀렸을 때 가장 간단한 방법이라서

<a id="ts-reset"></a>
## 2. git reset --soft HEAD~1 — 함선우

- 참여자: 함선우
- 상황: `git add .`로 개인 메모(memo.txt)까지 커밋함 (push 전)
- 명령: `git reset --soft HEAD~1` → `git restore --staged memo.txt` → `rm memo.txt` → 다시 커밋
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

- 참여자: 손희진
- 상황: 곱셈 파일을 커밋하기 전에 main 최신 내용을 받으러 브랜치를 옮겨야 함
- 명령: `git stash -u` → `git switch main` → `git pull` → 다시 내 브랜치 → `git stash pop`
- 결과:

```txt
[stash 전]
?? src/multiplication_utils.py
[stash 후 - stash list]
stash@{0}: WIP on feature/multiplication-function: bdda41f Merge pull request #15 from yhlee53/feature/calculator-setup
[pop 후]
?? src/multiplication_utils.py
```

- 증거: ![stash](images/stash.png)
- 주의: 새 파일은 `-u` 없이 stash하면 보관되지 않는다. pop 중 충돌이 나면 stash가 남으니 해결 후 `git stash drop`
- 왜: `wip` 같은 의미 없는 임시 커밋 없이 작업을 잠시 보관할 수 있어서

<a id="ts-revert"></a>
## 4. git revert — 우광택, 이열형

- 참여자: 우광택(잘못된 커밋 push, revert 실행), 이열형([PR #25](https://github.com/yhlee53/codyssey_b2_2/pull/25) 승인, revert 후 머지)
- 상황: divide를 `//`(정수 나눗셈)로 바꾼 잘못된 커밋을 원격에 push함 → divide(10, 4)가 2가 됨
- 명령: `git revert HEAD --no-edit` → `git push`
- 결과 (revert 전):

```txt
8b3647f refactor: divide를 정수 나눗셈으로 변경 (#22)
e497964 feat: 나눗셈 함수 divide 추가 (#22)
```

- 결과 (revert 후, 원래 커밋과 Revert 커밋이 모두 남음):

```txt
e29b879 Revert "refactor: divide를 정수 나눗셈으로 변경 (#22)"
8b3647f refactor: divide를 정수 나눗셈으로 변경 (#22)
e497964 feat: 나눗셈 함수 divide 추가 (#22)
```

- 증거: ![revert](images/revert.png)
- 주의: 이미 push한 커밋을 reset으로 지우면 force push가 필요하고 팀원 기록과 어긋난다
- 왜: revert는 취소하는 커밋을 추가하는 방식이라 이미 공유된 브랜치에서도 안전하다

## 문서 관계
- 협업 규칙: [CONTRIBUTING.md](CONTRIBUTING.md)
- 충돌 해결: [conflict-resolution.md](conflict-resolution.md)
- 제출 증빙: [SUBMISSION.md](../SUBMISSION.md)
