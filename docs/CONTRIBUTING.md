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
- `feat:` 기능 추가 / `fix:` 버그 수정 / `docs:` 문서 / `refactor:` 구조 개선 / `test:` 테스트
- 예) `feat: 덧셈 함수 add 추가 (#16)`
- 금지: `update`, `fix`, `temp`, `wip`, `final`, `수정` 처럼 무엇을 왜 바꿨는지 모르는 메시지

## PR 규칙
- 본문에 `Closes #이슈번호`, What(무엇을) / Why(왜) / How(어떻게 확인했나)
- 리뷰어 1명 지정 → 승인 1개 → 팀장이 Create a merge commit으로 머지

## 코드 리뷰 규칙
- "LGTM"(Looks Good To Me = "제가 보기엔 좋아요")이나 "좋아요"만 쓰지 않는다
- 특정 줄에 질문·제안·위험 지적 중 1개 이상
- 작성자는 반영한 뒤 커밋 해시와 함께 답글을 단다

## 충돌이 나면
1. 팀장이 충돌 난 PR에 "충돌 해결 부탁" 코멘트
2. PR 작성자가 `git merge origin/main` → 충돌 표시 정리 → 실행 확인 → 커밋 → push
3. `docs/conflict-resolution.md`의 내 칸에 기록, 캡처는 `docs/images/`
