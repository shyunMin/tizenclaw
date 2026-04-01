# TizenClaw Result Beautifier Agent Implementation Plan

이 문서는 TizenClaw에 동작 결과를 미려하게 가공하여 사용자에게 전달하는 `result_beautifier` 에이전트를 추가하는 계획을 기술합니다.

## 1. 개요
TizenClaw의 기존 Orchestrator는 여러 Specialist 에이전트로부터 결과를 수집하여 사용자에게 직접 응답합니다. 본 계획은 결과의 가독성과 미적 완성도를 높이기 위해, 모든 최종 응답이 `result_beautifier` 에이전트를 거쳐 나가도록 구조를 변경합니다.

## 2. 구현 전략
### 2.1 Multi-Agent Workflow 변경
1.  **Orchestrator Role 변경**: Orchestrator는 더 이상 사용자에게 직접 최종 응답을 작성하지 않습니다. 대신 모든 정보를 수집한 후 `result_beautifier`에게 전달합니다.
2.  **Result Beautifier 에이전트 추가**: 수집된 원시 데이터(JSON, 로그, HTML UI 등)를 분석하여 사용자 친화적이고 시각적으로 우수한 Markdown 및 HTML 응답을 생성합니다.

### 2.2 제약 사항 및 대응
-   **No Rebuild (빌드 금지)**: TizenClaw 바이너리(C++)를 수정하거나 다시 빌드하지 않습니다.
-   **Config-based Extension**: `data/config/agent_roles.json` 설정을 수정하고 데몬을 재시작하여 런타임에 에이전트를 추가합니다.
-   **Custom Skill 활용 (추후)**: 복잡한 포맷팅 로직이 필요한 경우 Python 기반의 Custom Skill을 개발하여 `result_beautifier`에게 부여할 수 있습니다.

## 3. 구현 단계
### 단계 1: Mock 구현 (현재 진행 중)
-   `agent_roles.json`에 `result_beautifier` 에이전트 정의 추가.
-   `orchestrator`의 System Prompt를 수정하여 최종 응답 전 `result_beautifier` 호출을 강제함.

### 단계 2: 포맷팅 고도화
-   전용 스타일 시트나 HTML 템플릿을 포함하도록 `result_beautifier`의 프롬프트 강화.
-   Tizen WebView에 최적화된 Generative UI 코드 생성 로직 추가.

## 4. 동작 확인 방법 (테스트 플랜)
1.  `data/config/agent_roles.json` 수정: `result_beautifier` 추가 및 `orchestrator` 프롬프트 업데이트.
2.  `./deploy.sh -s` 실행: 설정 업데이트 및 서비스 재시작.
3.  `sdb shell tizenclaw-cli "오늘 배터리 상태는 어때?"` 실행.
4.  내부적으로 `orchestrator`가 `device_monitor`로부터 데이터를 수집한 뒤, `result_beautifier`를 호출하여 최종 응답을 반환하는지 확인.
5.  응답의 마지막에 "Formatted by Result Beautifier"와 같은 문구가 포함되는지 확인하여 경로 통과 여부 검증.
