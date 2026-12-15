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

- 참여자: 우광택(실행), 이열형(리뷰에서 잘못된 커밋 발견, revert 요청 및 결과 확인)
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
