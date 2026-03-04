# RT-BUS CI 파이프라인 (S1-007)

## 1) 목적

- PR 머지 전 계약 테스트 게이트를 자동 실행한다.
- 실패/성공 로그를 아티팩트로 남겨 추적 가능성을 확보한다.

## 2) 워크플로우 파일

- GitHub Actions: [ci-contract-gate.yml](d:\77.project\2026\003.RT-BUS\.github\workflows\ci-contract-gate.yml)

주요 정책:

1. 트리거: `pull_request`, `push`
2. 잡 이름: `contract-gate`
3. 제한시간: `timeout-minutes: 5`
4. 실행 내용:
   - 코드 스타일 체크
   - 계약 테스트
   - 전체 단위 테스트
5. 로그 아티팩트 업로드: `.ci-logs/*`

## 3) 로컬 재현 명령

```powershell
powershell -ExecutionPolicy Bypass -File scripts\run-ci-gate.ps1 -LogDir ".ci-logs"
```

로그 파일:

- `.ci-logs/code-style-check.log`
- `.ci-logs/contract-tests.log`
- `.ci-logs/unit-tests.log`
- `.ci-logs/summary.log`

## 4) PR 머지 차단 설정 (필수 수동 작업)

저장소 관리자 권한으로 GitHub 브랜치 보호 규칙에 아래를 설정한다.

1. `Settings -> Branches -> Branch protection rules`
2. 대상 브랜치(예: `main`)에 규칙 추가
3. `Require status checks to pass before merging` 활성화
4. 필수 체크에 `contract-gate` 추가

주의:

- 이 설정은 코드 파일만으로 강제할 수 없고 저장소 설정에서 반드시 활성화해야 한다.

## 5) 장애 대응

1. 게이트 실패 시 아티팩트 로그를 먼저 확인한다.
2. `summary.log`에서 실패 단계 확인 후 해당 로그 파일을 분석한다.
3. 실패 원인 수정 후 재실행한다.
