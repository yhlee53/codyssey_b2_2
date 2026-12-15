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

(우광택 작성 예정)
