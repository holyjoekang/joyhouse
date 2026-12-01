"""Build the data-driven flagship portfolio. Run from any directory."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
projects = [
    dict(id='keep50plus', name='Keep50+', tagline='경험을 다음 일로 연결합니다.', category='CAREER · AI LEARNING', image='ideas-retirement-gpt', status='시제품 · 실사용 검증 전', buyer='기업 인사·전직지원 운영기관, 50플러스센터', problem='경력, 교육, 창업지원 정보가 흩어져 있어 개인의 다음 행동을 정하기 어렵습니다.', scope='중장년 참여자 5명 내외의 경력 정리와 30일 실행계획 작성 워크숍', available='8개 서비스 영역을 살펴볼 수 있는 웹 시제품과 사업 캔버스가 공개되어 있습니다. 실제 AI 연동·기관 매칭 성과는 확인하지 않았습니다.', unknown='반복 사용 의향, 기관의 구매 조건, 개인화 결과의 품질과 전문가 검토 비용', deliverables=['경력 자산 지도: 경험 → 강점 → 적용 가능한 역할', '30일 실행계획: 할 일·기한·필요한 지원', '기관용 운영 보고서: 익명화한 피드백과 개선 과제'], criteria=['참여자 5명 중 4명이 실행계획을 완성하는지 확인', '2주 후 첫 행동의 실행 여부를 인터뷰로 확인', '기관 담당자와 도입 조건·검토 예산을 문서로 정리'], safeguards='이력·연금·소득 등 민감한 원자료는 수집 범위를 먼저 합의합니다. 재무·법률 판단은 해당 전문가 검토가 필요합니다.', links=[['사업 캔버스','idea.html?id=keep50plus'],['웹 시제품 보기','keep50plus.html']], question='참여자가 스스로 실행할 수 있는 다음 행동을 만들 수 있을까요?'),
    dict(id='keep121', name='Keep121', tagline='함께 이동할 때, 한 사람도 빠짐없이.', category='GROUP SAFETY · OPERATIONS', image='tour-bus', status='서비스 구상 · 현장 검증 필요', buyer='단체여행 운영사, 행사 운영기관, 복지기관', problem='이동과 집결이 반복될 때 인원 확인, 미확인자 대응, 인솔자 간 인수인계가 분산됩니다.', scope='단체 이동 1개 시나리오를 대상으로 점호·미확인자 대응 절차를 모의 운영', available='Joyhouse 비전 페이지에 단체 여행·행사 안전 플랫폼 구상이 소개되어 있고 별도의 브랜드 사이트로 연결됩니다. 현장 성능과 운영 실적은 검증 자료가 필요합니다.', unknown='실제 점호 소요시간, 통신 불가 시 대응, 오탐·누락, 운영자 부담 및 참여자 동의 절차', deliverables=['집결·출발·도착 단계별 인솔자 체크리스트', '미확인자 대응표: 확인 → 연락 → 현장 대응 → 종료', '운영 기록 양식: 시각·담당·조치·결과'], criteria=['모의 상황의 모든 미확인 건에 담당자와 대응 기록이 남는지 확인', '기존 방식과 시범 방식의 점호 소요시간을 같은 조건에서 비교', '통신 불가 상황에서도 수기 명단으로 확인 절차를 완료'], safeguards='실증 전 동의·정보 보관기간·접근권한을 정합니다. 모의 운영은 기존 현장 안전 절차를 대체하지 않습니다.', links=[['사업 배경 보기','vision.html#labs'],['Keep121 브랜드 사이트 ↗','https://keep121.co.kr/']], question='인솔자가 누락 없이 확인하고, 예외 상황에 일관되게 대응할 수 있을까요?'),
    dict(id='ieum-bridge', name='이음브릿지', tagline='기술의 가치를 고객의 언어로.', category='B2B GROWTH · GO-TO-MARKET', image='ideas-ieum-bridge', status='공동 창업 검토 · 사업 계획', buyer='창업지원기관·대학·테크노파크, B2B 기술기업', problem='제품 설명은 있지만 목표 고객과 구매 이유가 선명하지 않아 고객 검증과 영업 실행이 이어지지 않습니다.', scope='제조·물류·기업용 IT 기업 1곳의 고객 가설과 초기 영업 자료를 함께 설계', available='대상 고객, 프로그램, 단계별 사업 구상을 정리한 소개 페이지와 사업 캔버스가 공개되어 있습니다. 수주·매출·고객 성과를 입증하는 자료는 별도 확인이 필요합니다.', unknown='기관별 발주 조건, 기업의 참여 의향, 프로그램 운영 원가, 고객 접점 확보 가능성', deliverables=['고객 가설표: 산업·담당 역할·문제·구매 계기', '고객 인터뷰 질문지와 가설별 증거 기록표', '1페이지 제안서와 후속 영업 실행 목록'], criteria=['기업 담당자가 우선 공략할 고객군과 제외 대상을 합의', '인터뷰 3건을 목표로 가설의 지지·반박 근거를 기록', '제안서의 고객 문제·제공 범위·다음 행동이 명확한지 검토'], safeguards='기관·기업·참여자의 자료 사용 범위와 비밀유지 조건을 먼저 정합니다. 인터뷰 연결·수주·매출은 보장하지 않습니다.', links=[['사업 캔버스','idea.html?id=ieum-bridge'],['프로그램 구상 보기','ieum.html']], question='고객이 구매를 검토할 만큼 구체적인 문제와 제안을 만들 수 있을까요?')
]
data = dict(title='경험이 쓰임이 되는 세 가지 프로젝트', intro='경력 전환, 단체 이동 안전, B2B 사업화. 공개된 시제품과 사업 구상을 바탕으로, 누구의 문제를 어떻게 검증할지 구체적으로 제안합니다.', evidenceNote='공개 자료의 존재와 사업 성과는 다릅니다. 아래 실증 범위·산출물·성공 기준은 협의를 위한 제안이며, 달성 실적이 아닙니다. 사진은 주제 이해를 돕는 참고 이미지입니다.', projects=projects)
(ROOT/'content/projects.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
html='''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>대표 프로젝트 — Joyhouse</title><meta name="description" content="Keep50+, Keep121, 이음브릿지의 대상 고객, 공개 시제품, 제안 실증과 검증 과제를 살펴보세요.">
<link rel="icon" href="assets/site/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/site/site.css"><link rel="stylesheet" href="assets/site/projects.css">
<link rel="canonical" href="https://holyjoekang.github.io/joyhouse/projects.html"></head><body>
<main id="main" class="pf-page"><div id="pf-root" aria-busy="true"><p class="wrap" role="status">대표 프로젝트를 불러오는 중입니다.</p></div><noscript><p class="wrap">프로젝트 비교와 실증 초안 작성에는 JavaScript가 필요합니다. <a href="ideas.html">사업 아이디어 보기</a></p></noscript></main>
<script type="module" src="assets/site/site.js"></script><script type="module" src="assets/site/projects.js"></script></body></html>
'''
(ROOT/'projects.html').write_text(html,encoding='utf-8')
print('Built projects.html and content/projects.json')
