# adapters

## 목적
- 외부 시스템/레거시/메시지 브로커 연계를 분리 구현한다.
- 프로토콜/포맷 변환 책임을 한곳에 모은다.

## 소유 역할
- Integration Team (`Backend-2`)

## 포함 범위
- Gov/Map/Payment/Legacy 어댑터
- MQ Producer/Consumer 어댑터

## 제외 범위
- 도메인 유스케이스 조합 로직 (`services`)
- 배포/운영 스크립트 (`infra`, `scripts`)
