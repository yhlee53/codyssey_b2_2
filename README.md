# codyssey_b2_2 — 4칙연산 계산기로 배우는 Git 협업

5명이 GitHub Flow(브랜치 → PR → 리뷰 → 머지)로 간단한 4칙연산 계산기를 만드는 과제입니다.

```bash
python3 -m src.calculator      # 숫자1, 연산자(+ - * /), 숫자2 입력
```

## 팀 & 역할

| 팀원 | 담당 | 코드 |
|---|---|---|
| 이열형 (팀장, PR 머지) | 계산기 본체 | [src/calculator.py](src/calculator.py) |
| 이경희 | 덧셈 | [src/addition_utils.py](src/addition_utils.py) |
| 함선우 | 뺄셈 | [src/subtraction_utils.py](src/subtraction_utils.py) |
| 손희진 | 곱셈 | [src/multiplication_utils.py](src/multiplication_utils.py) |
| 우광택 | 나눗셈 | [src/division_utils.py](src/division_utils.py) |

👉 **할 일은 [docs/PLAN.md](docs/PLAN.md) 하나만 보고 위에서부터 순서대로 진행합니다.**

## 📎 증빙 바로가기

| 항목 | 담당 | 바로가기 |
|---|---|---|
| 제출 인덱스 (팀원별 PR·이슈) | 이열형 | [SUBMISSION.md](SUBMISSION.md) |
| 협업 규칙 (브랜치·커밋·PR·리뷰·충돌) | 이열형 | [CONTRIBUTING.md](docs/CONTRIBUTING.md) |
| main 보호 설정 | 이열형 | [branch-protection.png](docs/images/branch-protection.png) |
| `git commit --amend` | 이경희 | [기록](docs/troubleshooting-log.md#ts-amend) |
| `git reset --soft HEAD~1` | 함선우 | [기록](docs/troubleshooting-log.md#ts-reset) |
| `git stash` / `pop` | 손희진 | [기록](docs/troubleshooting-log.md#ts-stash) |
| `git revert` | 우광택, 이열형 | [기록](docs/troubleshooting-log.md#ts-revert) |
| 충돌 #1 (덧셈 ↔ 뺄셈) | 함선우 | [기록](docs/conflict-resolution.md#conflict-1) |
| 충돌 #2 (뺄셈 ↔ 곱셈) | 손희진 | [기록](docs/conflict-resolution.md#conflict-2) |
| 충돌 #3 (곱셈 ↔ 나눗셈) | 우광택 | [기록](docs/conflict-resolution.md#conflict-3) |
| git log 히스토리 | 이열형 | [git-log.txt](docs/git-log.txt) |

> 아직 만들어지지 않은 파일·기록은 해당 단계가 끝나면 열립니다.

## 협업 문서
- [협업 규칙](docs/CONTRIBUTING.md) · [충돌 해결 기록](docs/conflict-resolution.md) · [트러블슈팅 기록](docs/troubleshooting-log.md) · [제출 인덱스](SUBMISSION.md)
- 저장소 권한과 핫픽스·rebase 안전 수칙은 [CONTRIBUTING.md](docs/CONTRIBUTING.md)에 있다.
- PR 생성 시 [.github/pull_request_template.md](.github/pull_request_template.md)를 사용한다.
