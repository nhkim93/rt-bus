# RT-BUS 코딩 규칙 (Sprint 1)

## 1) 공통 설정 파일

- Editor 규칙: [/.editorconfig](d:\77.project\2026\003.RT-BUS\.editorconfig)
- Git 줄바꿈 규칙: [/.gitattributes](d:\77.project\2026\003.RT-BUS\.gitattributes)
- Ignore 규칙: [/.gitignore](d:\77.project\2026\003.RT-BUS\.gitignore)
- 스타일 검사/포맷 스크립트: [/scripts/code-style.ps1](d:\77.project\2026\003.RT-BUS\scripts\code-style.ps1)

## 2) 기본 규칙

1. 텍스트 파일 인코딩은 UTF-8을 사용한다.
2. 줄바꿈은 LF를 기본으로 사용한다.
3. Markdown을 제외한 텍스트 파일의 라인 끝 공백은 제거한다.
4. 파일 끝에는 개행 1개를 유지한다.
5. 시크릿은 저장소에 커밋하지 않는다(`.env`, 인증서/키 파일 등).

## 3) 실행 명령

체크:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\code-style.ps1 -Mode check
```

자동 수정:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\code-style.ps1 -Mode fix
```

## 4) 운영 규칙

1. PR 전 `check` 실행을 기본으로 한다.
2. CI에서는 `check` 실패 시 머지를 차단한다.
3. 규칙 변경 시 본 문서와 설정 파일을 동시에 갱신한다.
