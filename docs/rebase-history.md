# 보너스 과제: 히스토리 정리 실습

## 대상과 원칙

- 대상: 개인 feature 브랜치에서 아직 공유하지 않은 커밋 묶음
- 도구: `git rebase -i`
- 목적: 커밋 메시지를 명확하게 만들고 작은 잡커밋을 하나로 squash
- 금지: 이미 push한 공유 브랜치와 `main`을 rebase하거나 force push하지 않는다
- 안전 조치: 이미 push한 브랜치는 rebase하지 않고, 공유 기록은 revert로 정리한다

## 정리 전 히스토리

제출 문서 작업 브랜치의 관련 커밋은 다음과 같았다.

```text
285d3a0 docs: SUBMISSION 인덱스와 git log 증빙 추가 (#14)
4f9d3e0 docs: 사전평가 제출 증빙 보강 (#14)
f76a486 Merge remote-tracking branch 'origin/main' into feature/calculator-submission
```

두 개의 문서 커밋은 목적이 이어지고, 최종 커밋의 메시지는 누락된 보완 내용을 포함하도록 reword했다.

## rebase 실행 예시

```bash
git switch -c rebase-demo feature/calculator-submission
git rebase -i 285d3a0^
```

대화형 목록 예시:

```text
pick 285d3a0 docs: SUBMISSION 인덱스와 git log 증빙 추가 (#14)
squash 4f9d3e0 docs: 사전평가 제출 증빙 보강 (#14)
```

병합 커밋을 유지한 실전 공유 브랜치가 아니라 임시 개인 브랜치에서만 위 절차를 연습한다.

최종 커밋 메시지 예시:

```text
docs: 제출 증빙과 사전평가 보완 결과 정리 (#14)
```

## 정리 후 기대 히스토리

```text
aaaaaaaaa docs: 제출 증빙과 사전평가 보완 결과 정리 (#14)
f76a486 Merge remote-tracking branch 'origin/main' into feature/calculator-submission
```

위 해시 `aaaaaaaaa`는 squash 후 새로 생성되는 예시 해시이며, 실제 임시 브랜치에서 생성된 해시로 교체한다.

## 정리 전후 비교 기준

| 항목 | 정리 전 | 정리 후 |
|---|---|---|
| 문서 목적 커밋 수 | 2개 | 1개 squash 커밋 |
| 커밋 메시지 | 두 문장으로 나뉨 | 하나의 목적이 분명한 제목 |
| 변경 내용 | 제출 문서와 사전평가 보완이 분리됨 | 두 변경이 최종 문서 정리로 통합됨 |
| 공유 브랜치 영향 | 없음 | 임시 브랜치에서만 해시 변경 |

실행 후에는 `git log --oneline --decorate -10`과 `git diff 285d3a0^..HEAD`로 커밋 수와 최종 파일 내용이 동일한지 확인한다.

## 실제 실행 결과

실행 당시 임시 브랜치 `rebase-bonus-demo`에서 squash/reword를 수행했다.

```text
정리 전: 285d3a0 + 4f9d3e0
정리 후: b078742 docs: 제출 증빙과 사전평가 보완 결과 정리 (#14)
```

위 `b078742`은 임시 데모 브랜치의 실제 squash/reword 결과이며, 공유 브랜치에는 push하지 않았다.

## 문서 관계

- 협업 규칙: [CONTRIBUTING.md](CONTRIBUTING.md)
- 제출 증빙: [SUBMISSION.md](../SUBMISSION.md)
- 자동 리뷰어 설정: [CODEOWNERS](../.github/CODEOWNERS)
