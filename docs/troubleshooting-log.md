# Troubleshooting Log

| 시나리오 | 담당 | 바로가기 |
|---|---|---|
| git commit --amend | 이경희 | [보기](#ts-amend) |
| git reset --soft HEAD~1 | 함선우 | [보기](#ts-reset) |
| git stash / stash pop | 손희진 | [보기](#ts-stash) |
| git revert | 우광택(실행), 이열형(발견·확인) | [보기](#ts-revert) |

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

(함선우 작성 예정)

<a id="ts-stash"></a>
## 3. git stash / git stash pop — 손희진

(손희진 작성 예정)

<a id="ts-revert"></a>
## 4. git revert — 우광택, 이열형

(우광택 작성 예정)
