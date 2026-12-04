# Joyhouse Living AI Lab — 운영·개발 기준

2026-12-04 · v2.0

## 목적

강신조의 경험·생활·업무 문제를 ChatGPT·Claude와 지속적으로 탐구하고, 결과와 제작 과정을 교육 자료로 축적한다. 사람이 목표와 우선순위를 정하고 최종 검증을 책임진다.

## 정보 구조

- 소개: 사람·철학·지금 하는 일
- AI 실험실: 질문·방법·결과·한계·다음 검증, 기술 관찰
- 프로젝트: 체험 경로와 제작 기록, 실행 방식과 확인 범위
- 배움: 예제·요청문·확인 기준, 강의 보기와 오프라인 자료
- 기록: 서재·여행·블로그·중국·신앙·가족 등 기존 방

기존 URL과 3D 경험은 유지한다. 서비스 목록은 고객·가족의 비공개 정보를 포함하지 않는다.

## 콘텐츠와 코드

- content/living-lab.json: 프로젝트·실험·수업·기록의 방·기술 관찰·업데이트
- content/site-registry.json: 주 메뉴·검색 페이지 목록·메뉴 그룹
- assets/site/living-lab.js: 데이터 기반 렌더링과 상호작용
- assets/site/living-lab-core.js: 검색·저장 상태·안전한 링크 처리
- scripts/build_living_lab.py: 페이지 틀·공통 메뉴·안내·내려받기 생성
- assets/site/site.js: 기존 방과 공유하는 탐색·렌더러
- downloads/: 생성한 실습 자료와 실험 양식

페이지를 직접 수정하지 말고 JSON과 생성 스크립트를 바꾼 뒤 실행한다. 빌드는 반복 실행해도 같아야 한다. 기존 Python 생성기를 다시 실행해 새 홈을 덮어쓰지 않도록 최종 단계에서 build_living_lab.py를 실행한다.

## AI 기여와 근거

- 제작에 사용한 제품·도구와 서비스가 실행 중 호출하는 AI를 구분한다.
- ChatGPT와 Claude의 실제 참여 범위를 기록한다. 이번 개편은 ChatGPT, 초기 제작은 기존 기록의 Claude Code를 구분한다.
- 정확한 모델·시간·비용·성과를 확인하지 못하면 미기록·미측정으로 남긴다.
- 준비 중인 실험에 결과나 개선율을 넣지 않는다.
- 다른 AI의 검토만으로 통과 처리하지 않는다. 실행·링크·사용자 흐름을 직접 확인한다.
- 업데이트 날짜는 실제 변경에만 갱신한다.
- 최신 기술은 관찰 → 작은 실험 → 평가 → 도입/보류로 결정한다.

## 업데이트 방법

1. 기존 기록과 사용자의 문제를 읽는다.
2. 프로젝트·실험·수업 중 바뀌는 데이터를 수정한다.
3. Python 빌드와 콘텐츠·검색 테스트를 실행한다.
4. PR에서 데스크톱·모바일 브라우저 검증을 통과한다.
5. 변경 이유와 확인 범위를 업데이트 기록에 남긴다.
6. 병합 후 Pages 배포와 주요 화면을 확인한다.

## 검증

    python scripts/build_living_lab.py
    python tests/check_living_lab.py
    node --test tests/living-lab.test.mjs
    python scripts/upgrade_site_discovery.py
    python scripts/audit_site.py
    python tests/check_idea_journeys.py
    python tests/browser_living_lab.py

브라우저 검증은 개발·CI 환경에서만 Playwright 1.56.0을 사용한다. 운영 사이트에 추가 런타임 패키지나 API 키는 없다.
실습 체크는 localStorage에만 저장한다. 서버 수집·계정 동기화는 없다.

## 후속 검증

공개 자료를 근거로 답하는 안내, 음성 기록, 모델 비교는 준비 중이다. API 기반 기능에는 별도 서버와 비용·권한·오류 처리 설계가 필요하다.
수강생 완주율·실제 사용자 사용성·실사용 비용은 아직 측정하지 않았다. 90일 로드맵의 미래 항목을 이번 출시의 완료 성과로 표시하지 않는다.

