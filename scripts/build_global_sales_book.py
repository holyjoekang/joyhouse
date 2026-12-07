"""《AI 플러스 해외영업》 출간 준비 원고 요약 + 실습 섹션을 만든다.

원천: holyjoekang/ai-global-bd-book (비공개 저장소)
  - outputs/version4.0/V4_서술형 개정본 (2026-08 서술형 원고, 11장)
  - outputs/version4.0/개정계획_v2_20260826/06_simulation_v2/01_prompts (실습 프롬프트 원본)
원고 원문은 싣지 않는다. 요약과, 독자 회사 정보로 바꿔 쓸 수 있게 일반화한 실습만 공개한다.

생성물
  global-sales-book.html          섹션 첫 페이지(허브)
  global-sales-chapter.html?id=   장별 하위 페이지
  content/global-sales-book.json  내용 데이터 (페이지는 JS로 렌더)
  assets/site/global-sales-book.js / .css
연결: site-registry(메뉴), sitemap.json, guide.json(검색), upgrade_site_discovery.py(sitemap.xml)
실행: python scripts/build_global_sales_book.py && python scripts/build_living_lab.py && python scripts/upgrade_site_discovery.py
다시 돌려도 같은 결과.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://holyjoekang.github.io/joyhouse/"
HUB, CHAPTER = "global-sales-book.html", "global-sales-chapter.html"

# ── 실습 프롬프트 공통 골격 ({company} 등은 독자가 입력한 값으로 바뀐다)
def frame(track, context, request, limits, fmt):
    return "\n".join([
        f"[트랙] {track} · {{team}} 체제",
        "[내 제약] 해외사업 담당 인원: {team} · 이번 주 가용 시간: ___시간",
        f"[맥락] {context}",
        f"[요청] {request}",
        "[제약]",
        *[f"  - {x}" for x in limits],
        "  - 확인되지 않은 수치는 [추정], 모르는 고유명사는 [미확인]으로 남기고 지어내지 말 것",
        f"[출력형식] {fmt}",
    ])

def ex(title, minutes, goal, prompt, output, checks):
    return dict(title=title, minutes=minutes, goal=goal, prompt=prompt, output=output, checks=checks)

PARTS = [
    dict(id="ready", name="PART 1 · 준비", text="AI를 검색창이 아니라 일하는 동료로 앉힌다."),
    dict(id="field", name="PART 2 · 현장", text="막연한 고통을 하나의 케이스로 쓴다."),
    dict(id="explore", name="PART 3 · 탐색", text="감 대신 데이터로 시장·경쟁·파트너를 읽는다."),
    dict(id="build", name="PART 4 · 설계와 실행", text="기회·채널·가격·계약을 정책으로 설계하고 방어한다."),
    dict(id="scale", name="PART 5 · 확장", text="혼자서 AI 팀을 운영하고 90일 과제를 끝낸다."),
]

CHAPTERS = [
 dict(id="ch01", no=1, part="ready", title="30년, 그리고 어느 날의 챗GPT",
  oneLine="AI는 도깨비방망이가 아니라, 가끔 태연하게 틀리는 유능한 신입사원이다.",
  summary=["2023년 초여름 밤 11시, 다음 날 경영진 보고에 넣을 인도 시장 자료가 3년 묵은 슬라이드뿐이던 저자는 처음으로 챗GPT에 일을 맡긴다. 몇 초 만에 그럴듯한 얼개가 나왔지만, 그 안에는 이미 이름이 바뀐 인증기관이 지금도 유효한 것처럼 적혀 있었다.",
           "1999년 '매일 아침 세계 뉴스를 모아 주는 프로그램'을 기획했다가 기술이 없어 접었던 기억, 중국 주재 시절 가격보다 '이 회사가 5년 뒤에도 남아 있을까'를 먼저 묻던 대리상과의 협상이 겹친다. 30년 현장 감각과 AI의 속도를 어떻게 결합할 것인가, 책 전체의 질문이 여기서 시작된다."],
  lessons=["AI 초안은 얼개로 쓰고, 고유명사·수치·제도는 반드시 다시 확인한다.", "현장 경험은 AI가 대신할 수 없는 검증 장치다. 이상한 문장을 알아보는 감각이 경험이다.", "'AI는 이건 못 해'라는 단정은 빨리 낡는다. 의심하되 지레짐작하지 않는다."],
  exercises=[
   ex("신입사원 테스트: 얼개를 받고 검증하기", 25, "AI가 만든 시장 얼개에서 틀린 곳을 직접 찾아 본다.",
      frame("진입 검토", "우리는 {company}이고 {product}을(를) 만든다.", "{market} 시장에서 {product} 수요가 커지고 있는지, 성장 요인 3가지, 한국 제조사가 진입할 때 걸림돌이 되는 규제·인증·관세를 정리하라.", ["기관명·제도명·수치마다 출처를 붙일 것"], "표 1개 + 요약 5줄"),
      "시장 얼개 1쪽과 '다시 확인할 것' 목록", ["기관명·제도명 3개를 공식 사이트에서 직접 확인했다", "수치 2개의 출처를 끝까지 따라가 봤다", "틀린 곳이 있으면 유형(옛 정보·없는 출처·과장)을 기록했다"]),
   ex("경험을 검증 질문으로 바꾸기", 15, "AI가 모르는 내 현장 경험을 앞으로 쓸 질문으로 만든다.",
      "아래는 내가 해외영업 현장에서 겪은 일 세 가지다. 각 경험을 '앞으로 AI의 답이나 파트너의 제안을 검증할 때 던질 질문'으로 바꿔라.\n예: 대리상은 가격보다 회사의 지속성을 먼저 본다 → 이 파트너가 우리에게 기대하는 장기 약속은 무엇인가?\n1) \n2) \n3) ",
      "나만의 검증 질문 3개", ["경험마다 실제 장면(언제·누구와)을 한 줄 적었다", "질문을 메모해 두고 다음 실습에서 다시 썼다"]),
  ]),
 dict(id="ch02", no=2, part="ready", title="나의 첫 AI 작업대",
  oneLine="이어 갈 일은 프로젝트로, 끝낼 일은 프롬프트로, 반복되는 일은 에이전트로.",
  summary=["같은 대리상 설명을 매번 처음부터 다시 쓰던 저자는 어느 날 '화동'이라는 공간을 만들어 회사 개요와 대리상 이력, 최근 클레임을 넣어 둔다. 다음 날 '화동 건인데' 한마디로 대화가 이어지자, 매번 새로 만나는 사람이 아니라 어제 만난 동료와 이야기하는 느낌으로 바뀐다.",
           "메일 초안처럼 그 자리에서 끝나는 일은 새 창의 프롬프트로, 매일 아침 온라인 최저가를 눈으로 훑던 일은 밤사이 알아서 돌아가는 지시서로 옮긴다. 잘된 질문은 따로 모아 나만의 질문 목록이 된다. 혼자인 담당자일수록 일을 세 갈래로 나누는 일이 절실하다."],
  lessons=["같은 설명을 세 번 반복했다면 프로젝트를 만들 때다.", "회사·파트너·정책 같은 기본 맥락은 컨텍스트 파일 한 장으로 고정한다.", "매일 눈으로 확인하는 반복 업무는 에이전트로 넘길 첫 후보다.", "영업 비밀과 개인정보는 넣기 전에 익명화한다."],
  exercises=[
   ex("내 회사 컨텍스트 파일 만들기", 30, "AI 프로젝트에 넣어 둘 회사 소개 한 장을 만든다.",
      "[요청] 아래 메모로 AI 프로젝트에 넣을 '회사 컨텍스트 파일'을 1쪽으로 정리하라.\n항목: 회사 개요, 주력 제품, 진출 시장과 채널 구조, 주요 파트너(실명 대신 A·B·C), 올해 목표, 지금 가장 큰 문제 3가지, AI에게 맡기지 않을 일.\n[제약] 내가 주지 않은 사실은 더하지 말고 빈칸은 [기입 필요]로 남겨라.\n[메모] 회사: {company} / 제품: {product} / 주력 시장: {market} / 담당 인원: {team} / 기타: ",
      "컨텍스트 파일 1쪽 (프로젝트 지식으로 업로드)", ["파트너 실명·연락처·계약 금액을 익명화했다", "프로젝트에 올린 뒤 '우리 회사의 문제 3가지가 뭐지?'로 기억을 확인했다"]),
   ex("내 업무 세 갈래로 나누기", 20, "지난주 업무에서 프로젝트·프롬프트·에이전트 후보를 가른다.",
      "아래는 내 지난주 업무 목록이다. 각 업무를 (A) 그 자리에서 끝나는 프롬프트, (B) 맥락을 이어 가야 하는 프로젝트, (C) 정기적으로 자동 실행할 에이전트 후보로 분류하라. C에는 실행 주기와 사람이 검수할 지점을 적어라. 표로 정리하라.\n업무: ",
      "업무 분류표와 에이전트 후보 1개", ["에이전트 후보마다 '사람이 확인할 지점'을 정했다", "B로 분류한 일마다 프로젝트 이름을 붙였다"]),
  ]),
 dict(id="ch03", no=3, part="field", title="세 통의 메일, 그 뒤",
  oneLine="따로따로 그럴듯했던 세 개의 답, 사실은 한 뿌리에서 나온 세 개의 문제였다.",
  summary=["2016년 어느 월요일, 화동에서는 '온라인 최저가가 공급가보다 낮다', 화남에서는 '다른 권역 대리상이 우리 지역 프로젝트에 견적을 넣었다', 화북에서는 '인센티브가 큰 대리상에게만 유리하다'는 메일이 왔다. 저자는 세 통에 서로 다른 논리로 답했다.",
           "15년 동안 지리 권역, 제품·기술 예외, 누구나 입찰할 수 있는 건설사 프로젝트라는 세 기준이 기록 없이 겹쳐 쌓였다. 2015년 온라인 쇼핑몰이 가격을 투명하게 만들면서 '정보의 벽'으로 버티던 권역이 무너졌고, 가격을 무너뜨린 쪽은 계약 관계조차 없는 2급 리셀러였다. 저자는 답하지 못한 질문 목록을 들고 AI에게 다시 묻기로 한다."],
  lessons=["증상이 여러 곳에서 동시에 오면 구조를 의심한다.", "기록되지 않은 예외가 쌓이면 원칙이 무너진다. F1, 목표가 원칙을 이긴다.", "문제를 케이스로 써야 AI에게도, 동료에게도 물을 수 있다."],
  exercises=[
   ex("나의 케이스 시트 쓰기", 40, "막연한 고통을 AI와 함께 볼 수 있는 케이스 한 장으로 만든다.",
      "[요청] 아래 메모로 '나의 케이스 시트'를 작성하라.\n항목: 배경(언제·어디서·누구와), 구조(채널·권역·거래조건이 어떻게 쌓였나), 최근 증상(불만·클레임 3건), 그동안의 대응, 아직 답하지 못한 질문 5개.\n[제약] 비난이나 결론은 넣지 말고 사실과 질문만 쓴다. 추측은 [추정]으로 표시한다. 파트너 이름은 A·B·C로 바꾼다.\n[맥락] {company} · {product} · {market}\n[메모] ",
      "케이스 시트 1쪽", ["사실과 해석을 구분해 적었다", "답하지 못한 질문 5개를 우선순위로 정렬했다"]),
   ex("세 통의 메일 연결하기", 20, "서로 다른 불만 뒤의 공통 구조를 가설로 세운다.",
      "최근 받은 불만 메일 세 통을 붙여 넣는다(이름·회사명은 지웠다). 세 메일의 공통 원인이 될 수 있는 구조적 요인을 가설 3개로 제시하고, 각 가설을 확인하려면 어떤 데이터가 필요한지 적어라. 아직 해결책은 제시하지 마라.\n\n메일 1: \n메일 2: \n메일 3: ",
      "구조 가설 3개와 확인할 데이터 목록", ["가설마다 반대 증거가 될 수 있는 것을 하나씩 적었다", "아래 F1~F6 가운데 우리 조직에 해당하는 것을 골랐다"]),
  ]),
 dict(id="ch04", no=4, part="explore", title="중국을 다시 읽다",
  oneLine="'왜?'라고 물으면 가장 무난한 답이 온다. '무엇을 확인해야 판단할 수 있나'부터 설계시켜라.",
  summary=["6년의 주재원 생활을 마치고 돌아온 저자는 '대리상이 덜 뛴다, 짝퉁이 많다' 같은 통념을 그대로 AI에게 물었다가 어느 회사에나 붙일 수 있는 답을 받는다. 질문을 바꿔 조사 목차부터 설계시키자 시장 성장률, 수출 추이, 현지 브랜드 점유율, 대리상 커버리지, 소비자 리뷰 같은 확인 항목과 출처가 나왔다.",
           "관세청 무역통계는 HS코드 하위 세번까지 나눠 '우리만의 문제인가, 업계 전체의 문제인가'를 가른다. 확인되지 않는 값은 빈칸으로 남기게 하자 오히려 믿을 수 있었다. 대리상 교체·추가·온라인 직판·기존 신뢰 강화 네 옵션을 저자가 정한 가중치로 비교하자, 가장 밋밋해 보이던 '기존 대리상 신뢰 강화'가 1위였고, 이 재활성화 전략이 이후 매출 성장으로 이어졌다."],
  lessons=["조사는 질문의 화려함보다 목차의 정직함이 중요하다.", "데이터는 하위 분류까지 좁혀야 비교가 된다(예: HS코드 세번).", "AI가 지나치게 매끄럽게 답하면 출처를 끝까지 따라가 본다.", "가중치는 AI가 아니라 내가 정한다."],
  exercises=[
   ex("리서치 목차부터 설계하기", 20, "조사를 시키기 전에 '무엇을 확인할지'를 먼저 승인한다.",
      frame("기존시장 재활성화", "회사 컨텍스트 파일(2장 실습) — 이전 산출물 없음", "우리는 {company}이고 {product}을(를) 판다. {market} 사업이 정체 상태다.\n1) '{market} 사업 성장 정체 원인 진단' 리서치 목차를 8~10개 항목으로 설계하라.\n2) 항목마다 데이터 소스를 함께 제시하라.\n3) 아직 조사는 하지 마라.", ["항목마다 {team} 체제 기준 예상 소요 시간을 한 줄로 표시"], "표 우선, 200줄 이내"),
      "승인된 리서치 목차", ["내부 자료가 필요한 항목에 '익명화해서 넣을 것' 메모를 붙였다", "목차를 직접 고친 뒤 다음 실습으로 넘어갔다"]),
   ex("무역 데이터로 1차 가설 세우기", 30, "우리만의 문제인지 업계 전체의 문제인지 가른다.",
      frame("기존시장 재활성화", "앞 실습에서 승인한 리서치 목차", "관세청 수출입 통계, KOSIS, 공공데이터포털, KOTRA 해외시장뉴스에서 {product}의 대({market}) 수출 추이(최근 5년)와 시장 동향을 정리하라. HS코드는 [HS코드 기입] 계열을 하위 세번까지 나눠 세번별로 표를 따로 만들어라.", ["웹검색이 꺼져 있으면 결과 대신 '[웹검색 필요 — 미실행]'만 표시", "HS 세번을 뭉뚱그리면 스스로 다시 나눌 것"], "세번별 표 + 마지막에 1차 가설 3줄"),
      "세번별 수출 추이 표와 1차 가설 3줄", ["관세청 화면에서 수치 2개를 직접 대조했다", "[미확인]·[추정] 표시가 붙은 칸을 따로 목록으로 만들었다"]),
   ex("개입 옵션 스코어카드", 30, "가장 화려한 안이 아니라 가장 근거 있는 안을 고른다.",
      frame("기존시장 재활성화", "앞 실습의 1차 가설", "{market} 사업을 살릴 개입 옵션 4개(① 기존 파트너 신뢰 강화 ② 커버리지 지역 확대 ③ 온라인 직판 병행 ④ 파트너 교체)를 매출 회복 속도, 투자 규모, 관계 리스크, {team} 체제 실행 가능성, 데이터 확실성 5개 지표로 0~100점 평가하라. 가중치는 내가 정한다: 지표별 [__%].", ["점수마다 근거 한 줄, 근거가 약하면 [추정]", "1위와 2위의 차이가 작으면 그 사실을 먼저 말할 것"], "스코어카드 표 + 경영진용 결론 3줄"),
      "옵션 스코어카드와 결론 3줄", ["가중치를 AI에게 맡기지 않고 직접 정했다", "가중치를 바꿔도 1위가 유지되는지 한 번 더 돌려 봤다"]),
  ]),
 dict(id="ch05", no=5, part="explore", title="경쟁자와 대리상의 마음",
  oneLine="진짜 경쟁자는 다른 브랜드가 아니라 '고르지 않아도 되는 구조'일 수 있다.",
  summary=["가격순으로 브랜드를 늘어놓은 깔끔한 경쟁 지도는 틀렸다. 신축 단지에서 건설사가 저가 제품을 표준 시공해 버리자 소비자에게는 고를 기회조차 없었다. 저자는 경쟁을 직접(같은 제품), 간접(다른 방식으로 같은 문제를 해결), 잠재(대기업의 스마트홈 확장) 세 겹으로 다시 보고, 건설사와의 B2B 관계에 시간을 옮긴다.",
           "대리상은 매출 숫자가 아니라 '손익을 한 번도 물어본 적 없는 사람'으로 다시 본다. 공개 정보로 파트너 손익을 역산했다가 창고 임대료와 재고 금융비용을 빠뜨려 신뢰를 잃은 뒤로, 역산 결과는 내부 판단에만 쓰고 파트너 앞에는 숫자 대신 질문을 들고 간다."],
  lessons=["경쟁자는 직접·간접·잠재 세 겹으로 본다. 가장 위험한 쪽은 대개 간접 경쟁이다.", "B2B 구매자는 납기·하자보수·표준 단가로 판단한다.", "파트너 손익 역산은 내부 판단용이다. 파트너 앞에서는 질문으로 바꾼다.", "'판단 불가'라는 결론도 10년간 몰랐던 상태보다는 진전이다. F2, 보이지 않는 현장."],
  exercises=[
   ex("경쟁 3겹 지도 그리기", 30, "같은 제품만이 아니라 고객이 택할 수 있는 모든 대안을 본다.",
      frame("기존시장 재활성화", "회사 컨텍스트 파일, 4장 리서치 결과", "{market}에서 {product}의 경쟁을 ① 직접(같은 제품 브랜드) ② 간접(다른 방식으로 같은 문제를 해결하는 대안, 예: 건설사 표준 시공) ③ 잠재(인접 산업 대기업의 진입) 세 겹으로 정리하라. 각 경쟁자의 국적·주요 채널·가격대와, 우리 고객이 그쪽을 택하는 이유를 적어라.", ["출처 없는 브랜드·점유율은 [미확인]", "가장 위협적인 겹을 하나 고르고 이유를 3줄로"], "3겹 표 + 위협 요약 3줄"),
      "경쟁 3겹 지도", ["간접 경쟁에서 최소 1개 이상을 찾았다", "현장 영업 담당이나 파트너에게 표를 보여 주고 빠진 것을 물었다"]),
   ex("파트너 손익 역산과 확인 질문", 30, "파트너의 사정을 숫자로 짐작하고, 무례하지 않은 질문으로 확인한다.",
      "[요청] 공개 정보(매장 수, 직원 수, 추정 판매량, 지역 임대료·인건비 수준)로 파트너 A의 연간 손익 구조를 '범위'로 추정하라. 빠지기 쉬운 비용(창고 임대료, 재고 금융비용, 설치 인건비, 반품)을 반드시 포함하라.\n[제약] 모든 가정에 [추정]과 근거를 단다. 결과는 내부 판단용이다.\n[추가] 마지막에 파트너에게 무례하지 않게 확인할 질문 3개를 제안하라.\n[맥락] {company} · {product} · {market}\n[공개 정보] ",
      "파트너 손익 범위표와 확인 질문 3개", ["역산 숫자를 파트너 앞에 들이밀지 않기로 했다", "다음 미팅에서 확인 질문 1개를 실제로 썼다"]),
  ]),
 dict(id="ch06", no=6, part="build", title="기회를 사업으로 옮기다",
  oneLine="'대리상이 AS 인력이 부족하다'는 정보, 'AS 부담을 함께 지는 체계'는 사업기회다.",
  summary=["AS 지원 강화, 2·3선 도시 확장, 온라인 채널 개설 세 후보를 '검증된 고통이 있는가, 우리가 해결할 능력이 있는가, 돈을 낼 사람이 있는가'로 따지자, 혼자인 담당자가 지금 가진 자원으로 시작할 수 있는 것은 AS 지원 강화 하나였다. 나머지 둘은 버리지 않고 다시 꺼낼 날짜를 적어 미뤄 둔다.",
           "느린 AS라는 표면 원인 아래에는 'AS를 잘할수록 대리상이 손해 보는' 인센티브 구조가 있었다. AI에게 '이 근본 원인이 틀렸다면?'이라는 반대 시나리오를 요구해 결론을 흔들어 보고, 비관 시나리오를 기본값으로 손익분기와 '언제 다시 검토할지'라는 철수 기준까지 미리 못 박았다."],
  lessons=["후보는 고통·역량·지불 의사 세 조건 중 하나라도 없으면 지금은 아니다.", "미룬 후보에는 다시 꺼낼 날짜를 적는다.", "근본 원인은 대개 인센티브 구조에 숨어 있다.", "손익분기점은 시작할 근거이자 접을 기준이다."],
  exercises=[
   ex("사업기회 후보 3개 비교", 30, "가장 화끈한 안이 아니라 지금 해낼 수 있는 안을 고른다.",
      frame("기존시장 재활성화", "4·5장 산출물(스코어카드, 경쟁 지도)", "아래 사업기회 후보 3개를 ① 검증된 고객 고통이 있는가 ② 우리가 지금 해결할 역량이 있는가 ③ 돈을 낼 사람이 있는가로 평가하라. 역량이 낮은 후보는 '왜 지금은 아닌지'와 다시 검토할 시점을 함께 적어라.\n후보: 1) \n2) \n3) ", ["{team} 체제에서 추가 채용 없이 가능한지 표시"], "비교표 + 지금 할 것 1개와 미룰 것의 재검토 날짜"),
      "후보 비교표와 재검토 날짜", ["미룬 후보의 재검토 날짜를 캘린더에 넣었다"]),
   ex("반대 시나리오로 결론 흔들기", 20, "AI를 악역으로 세워 내 결론의 약점을 먼저 본다.",
      "내가 지목한 근본 원인은 다음과 같다: [기입]. 이 근본 원인이 틀렸다고 가정하고, 같은 증상이 나타날 수 있는 다른 시나리오 3가지를 제시하라. 시나리오마다 우리 계획이 왜 효과가 없을지, 그리고 어떤 데이터로 어느 쪽이 맞는지 가릴 수 있는지 적어라.\n[맥락] {company} · {product} · {market}",
      "대안 시나리오 3개와 판별 데이터", ["가장 그럴듯한 반대 시나리오를 확인할 데이터를 하나 요청했다"]),
   ex("비관 시나리오 손익분기와 철수 기준", 30, "흑자 시점보다 현금이 바닥나는 시점을 먼저 본다.",
      frame("기존시장 재활성화", "선택한 사업기회 1개", "선택한 사업기회의 3개년 손익을 비관·기준·낙관 3개 시나리오로 계산하라. 가격·원가·마진·반복매출 가정을 표로 먼저 보여 주고, 손익분기 시점과 누적 현금 최저점을 구하라. 마지막으로 '12개월 안에 [지표]가 [값] 미만이면 다시 검토한다' 형식의 철수 기준 2개를 제안하라.", ["비관 시나리오를 기본값으로 둘 것", "모든 가정은 바꿀 수 있게 따로 표시"], "가정표 + 시나리오별 손익표 + 철수 기준 2개"),
      "3개년 시나리오와 철수 기준", ["비관 시나리오에서도 버틸 수 있는지 확인했다", "철수 기준을 승인자와 미리 합의했다"]),
  ]),
 dict(id="ch07", no=7, part="build", title="도면 없이 지은 집을 고치다",
  oneLine="15년간 합리적인 결정이 쌓여 만든 채널 구조를, 처음으로 한 장의 도면에 그린다.",
  summary=["지리 권역, 제품·기술 예외, 권역이 없는 프로젝트 채널, 어느새 커진 온라인 채널을 네 겹의 도면으로 그리자 분쟁이 날 자리가 한눈에 보였다. 첫 만남의 호감만으로 5년 독점 총판 계약에 가서명했다가 위약금을 물고 회수했던 오래전 상처는 '초기 계약은 성과 조건부·비독점'이라는 원칙으로 남았다.",
           "연 1회 발표하면 되돌릴 수 없는 인센티브 정책(F6)은 발표 전에 작년 실적에 대안을 대입해 대리상별 수령액과 마진율, 예상 반응을 시뮬레이션했다. 왜 이 안을 골랐는지, 다른 안은 왜 배제했는지, 예상되는 반발과 답, 정책의 한계를 문서로 남기자 발표 당일의 말이 '정책이니 이해해 달라'에서 '이렇게 검토해 이렇게 결정했다'로 바뀌었다."],
  lessons=["채널 구조는 겹으로 그려야 충돌 지점이 보인다.", "첫 미팅의 호감은 데이터가 아니다. 초기 계약은 성과 조건부·비독점으로.", "F6, 되돌릴 수 없는 연 1회 결정은 시뮬레이션 비용이 거의 0이다.", "전원을 만족시키는 정책은 없다. 누가 불만을 가질지 발표 전에 아는 것이 핵심이다."],
  exercises=[
   ex("채널 4겹 도면과 충돌 지점", 30, "우리 채널 구조를 한 장에 그리고 분쟁이 날 자리를 미리 찾는다.",
      frame("기존시장 재활성화", "케이스 시트(3장), 파트너 목록(익명)", "{market}의 우리 채널 구조를 ① 지리 권역 ② 제품·기술 예외 ③ 권역이 없는 프로젝트 채널 ④ 온라인 채널 네 겹으로 나눠 도면처럼 정리하라. 네 겹이 겹치는 지점, 곧 분쟁이 날 만한 자리를 모두 찾고, 자리마다 지금 적용되는 규칙과 비어 있는 규칙을 적어라.", ["규칙이 문서로 없으면 '[관행]'으로 표시"], "겹별 표 + 충돌 지점 목록"),
      "채널 도면과 충돌 지점 목록", ["충돌 지점마다 '누가 억울해하는가'를 적었다", "비어 있는 규칙 중 이번 분기에 정할 것 1개를 골랐다"]),
   ex("파트너 스코어카드 (정량 60 / 정성 40)", 30, "첫인상이 아니라 같은 잣대로 파트너를 평가한다.",
      frame("기존시장 재활성화", "파트너 손익 역산(5장)", "파트너 A·B·C를 정량 60점(매출 추세, 결제 이행, 재고 회전, 커버리지, 클레임 비율)과 정성 40점(전담 인력, 기술지원 역량, 경쟁사 제품 취급, 정책 준수, 관계 신뢰)으로 평가하라. 파트너마다 유지·지원 강화·조건 재협상·교체 검토 중 하나를 근거와 함께 제안하라.", ["정성 점수는 근거가 된 사건 한 줄을 반드시 붙일 것", "교체 검토는 '근거 부족'이면 보류로"], "스코어카드 표 + 파트너별 조치 제안"),
      "파트너 스코어카드", ["경쟁사 제품 취급 여부를 확인했다", "독점권을 주고 있다면 성과 조건이 있는지 계약서를 다시 봤다"]),
   ex("인센티브 발표 전 시뮬레이션", 40, "되돌릴 수 없는 결정을 발표 전에 미리 돌려 본다.",
      frame("기존시장 재활성화", "작년 파트너별 실적(익명), 현행 인센티브 규칙", "작년 실적에 현행안과 대안 3개(예: 등급 기준 변경, 기여도 가중, 소형 파트너 보호 구간)를 대입해 파트너별 수령액·마진율 변화를 계산하라. 파트너별로 예상 반응(수용·불만·이탈 위험)과 그 이유를 적고, 최종 추천안의 선택 이유·배제한 안의 이유·예상 반발과 답·정책의 한계를 한 장으로 정리하라.", ["계산 가정을 표로 먼저 보여 줄 것", "불만이 예상되는 파트너를 숨기지 말 것"], "시뮬레이션 표 + 발표용 결정 문서 1장"),
      "인센티브 시뮬레이션과 결정 문서", ["불만이 예상되는 파트너에게 미리 설명할 문장을 준비했다", "결정 문서를 결정 로그(10장)에 보관했다"]),
  ]),
 dict(id="ch08", no=8, part="build", title="가격은 숫자가 아니라 대화다",
  oneLine="표면 단가 순위와 실제 손에 남는 마진 순위는 전혀 다를 수 있다.",
  summary=["'온라인 최저가가 본사 공급가보다 낮다'는 메일에 답하려면 두 가지를 알아야 했다. 대리상마다 인코텀즈·결제조건·통화·클레임 비율이 달라 '공급가'가 하나의 숫자가 아니었고(F3), 이런 클레임에 답하는 표준이 없어 담당자마다 답이 달랐다(F4).",
           "조건을 정규화하자 표면 단가로는 중간이던 거래선이 실질 마진 1위, 가장 높아 보이던 거래선은 꼴찌였고, 매출이 가장 큰 거래선은 누진 리베이트 때문에 가장 적게 남는 축이었다. AI로 반박을 미리 받아 보고 양보의 조합을 그려 보고 낯선 언어의 문장을 다듬었지만, 테이블에서 마지막 신뢰를 만드는 일은 사람의 몫이었다. 화동에는 근거와 일정이 붙은 답, 할 수 없는 것까지 분명히 적은 답을 보냈다."],
  lessons=["F3, 비교 불가능한 조건: 실효 단가로 정규화해야 파트너를 비교할 수 있다.", "F4, 매뉴얼 없는 대응: 가격 클레임은 유형별 48시간 표준 대응을 둔다.", "할 수 없는 일도 일정과 함께 분명히 적는다.", "협상 준비는 AI와, 마지막 신뢰는 사람이."],
  exercises=[
   ex("실효 단가로 파트너 순위 다시 매기기", 40, "표면 단가가 아니라 실제 손에 남는 마진으로 줄 세운다.",
      frame("기존시장 재활성화", "파트너 스코어카드(7장)", "파트너별 표면 단가, 인코텀즈(FOB·CIF 등), 결제조건(선불·L/C·외상 일수), 결제 통화, 최근 2년 클레임·반품 비율, 리베이트를 아래에 붙인다. 물류비·보험료·자금 조달 비용률·환율 가정을 적용해 실효 단가와 실질 마진을 계산하고, 표면 단가 순위와 실질 마진 순위를 나란히 보여라.\n[데이터] ", ["공통 가정을 표 맨 위에 따로 밝힐 것", "순위가 크게 바뀐 파트너는 이유를 한 줄로"], "실효 단가표 + 순위 비교"),
      "실효 단가표", ["가장 매출이 큰 파트너의 실질 마진을 확인했다", "환율 ±5% 시나리오를 한 번 더 돌려 봤다"]),
   ex("가격 클레임 48시간 대응 플레이북", 30, "담당자가 바뀌어도 같은 답이 나가게 한다.",
      frame("기존시장 재활성화", "실효 단가표, 채널 도면(7장)", "온라인 가격 클레임을 유형별(권역 침범, 2급 리셀러 무단 판매, 재판매가 붕괴, 위조품 의심)로 나누고, 유형마다 0~4시간(접수·사실 확인), 4~24시간(1차 답변), 24~48시간(조치·플랫폼 협의) 단계의 표준 행동과 1차 답변 초안을 만들어라. 답변에는 할 수 있는 것, 할 수 없는 것, 다음 연락 일정을 넣어라.", ["계약 근거가 없는 조치는 약속하지 말 것", "발송 전 사람이 검수하는 지점을 표시"], "유형별 대응표 + 답변 초안 4개"),
      "48시간 대응 플레이북", ["최근 클레임 1건에 플레이북을 적용해 봤다", "발송 전 검수 담당을 정했다"]),
   ex("협상 리허설", 25, "상대의 반박을 미리 받아 보고 양보 조합을 준비한다.",
      "너는 {market}의 우리 파트너 대표다. 성격과 관심사: [기입]. 나는 {company}의 해외영업 담당으로 다음 조건을 제안한다: [제안 기입]. 현지 협상 관행대로 반박하라. 세 번 주고받은 뒤 역할에서 나와, 내가 놓친 상대의 관심사, 내가 준비할 양보 조합 2가지, 절대 양보하면 안 되는 조건 1가지를 정리하라.",
      "예상 반론 목록과 양보 조합", ["관계에 관한 질문(장기 약속, 지원)을 먼저 준비했다", "실제 협상 후 리허설과 달랐던 점을 기록했다"]),
  ]),
 dict(id="ch09", no=9, part="build", title="계약서 뒤에 남는 것들",
  oneLine="관계로 풀리지 않는 문제는 반드시 온다. 그때 남는 것은 계약서와 기록뿐이다.",
  summary=["새로 연 시장에서 처음 몇 번 결제를 정확히 지킨 파트너를 믿고 방심한 사이 미수금이 쌓였다. 계약서에는 연체 조항이 있었지만, 상대가 버틸 때 실제로 무엇을 할 수 있는지는 적혀 있지 않았다.",
           "AI는 '해지 가능합니다'라고 조항 번호까지 짚으며 자신 있게 답했지만, 변호사는 준거법이 상대국 법이라 함부로 해지를 통보하면 오히려 역공을 당할 수 있다고 짚었다. 이후 AI는 계약서의 빠진 곳을 찾는 1차 검토와 기록 정리에 쓰고, '서명해도 되는가'라는 마지막 판단은 사람과 변호사가 내린다. 현장 보고는 다섯 줄 메모로 받고 정리는 AI가 맡는다."],
  lessons=["AI의 자신감은 책임을 대신 지지 않는다. 법적 판단은 변호사에게.", "계약서는 준거법·분쟁 해결·해지·결제·독점 조항부터 본다.", "초기 신뢰가 좋을수록 채권 모니터링을 자동화한다.", "'처리했습니다'는 기록이 아니다."],
  exercises=[
   ex("계약서 레드팀 1차 검토", 30, "서명 전에 빠진 곳과 위험한 곳을 찾는다. 판단은 법무가 한다.",
      "[역할] 너는 우리 회사 편에서 계약서의 약점을 찾는 레드팀이다. 법률 자문이 아니라 1차 스크리닝이다.\n[요청] 아래 대리점 계약서(민감 정보 삭제)에서 ① 준거법·분쟁 해결 ② 해지 사유와 절차 ③ 결제·연체·담보 ④ 독점·권역·최소 구매량 ⑤ 지식재산·위조품 ⑥ 개인정보·데이터 조항을 점검하라. 조항마다 위험도(상·중·하), 이유, 변호사에게 물을 질문을 적어라.\n[제약] '가능하다/불가능하다'로 단정하지 말고 확인이 필요한 지점으로 표현하라.\n[맥락] {company} · {market}\n[계약서] ",
      "위험도 표와 변호사 질문 목록", ["위험도 '상' 조항을 법무 검토로 넘겼다", "AI의 단정적 표현을 그대로 쓰지 않았다"]),
   ex("법무 이관 요약서 한 장", 20, "법무팀이 5분 안에 상황을 파악하게 한다.",
      "[요청] 아래 상황을 사내 법무팀에 넘길 이관 요약서 1장으로 정리하라.\n항목: 상대방(익명), 계약 개요(준거법 포함), 사건 경과(날짜순), 지금까지의 조치와 기록 위치, 금액과 기한, 우리가 원하는 결과, 법무에 묻는 질문 3개.\n[제약] 해석·추측은 [추정]으로 표시하고 사실과 구분한다.\n[상황] ",
      "법무 이관 요약서 1장", ["모든 사건에 날짜와 증빙 위치를 붙였다"]),
   ex("다섯 줄 현장 보고 양식", 15, "현장은 짧게 쓰고, 정리는 AI가 맡는다.",
      "앞으로 파트너와 현장 담당이 보낼 '다섯 줄 보고' 양식을 만들어라. 1) 무슨 일(사실) 2) 언제·어디서 3) 금액·수량 4) 지금까지 한 조치 5) 본사에 요청하는 것. 그리고 이 다섯 줄을 받으면 주간 이슈 대장에 넣을 형태(날짜·유형·상태·다음 행동·담당)로 바꾸는 변환 규칙도 함께 제시하라.",
      "다섯 줄 보고 양식과 이슈 대장 변환 규칙", ["파트너 1곳에 양식을 실제로 공유했다"]),
  ]),
 dict(id="ch10", no=10, part="scale", title="혼자서 팀을 꾸리다",
  oneLine="여덟 명을 한 번에 뽑지 않는다. 한 명이 제 몫을 하면 다음을 세운다.",
  summary=["한 달 업무를 세어 보니 새로운 판단에 쓴 시간은 며칠뿐이었다(F5, 전략 시간의 부재). 조사·정리·초안을 넘기려고 여덟 개의 AI 담당을 한꺼번에 세웠다가, 형식이 제각각인 보고서 여덟 개를 아무도 읽지 않는 실패를 겪는다.",
           "두 개만 남기고 다시 시작했다. 밤사이 판매자 가격을 훑는 '채널 감시자'가 먼저 자리를 잡았고, 그다음 담당을 하나씩 늘렸다. 지시서는 목적·입력·절차·산출·금지·검수 여섯 항목으로 쓰고, 담당끼리 일을 넘기는 조건과 결정 로그를 정했다. 결과물 일부는 원자료까지 내려가 확인하고, 버려지는 결과가 많은 담당은 늘리지 않고 지시서를 고친다."],
  lessons=["여덟 담당: 시장 리서처, 채널 감시자, 가격·마진 분석가, 인센티브 설계자, 파트너 평가관, 클레임 대응관, 법무 스크리너, 오케스트레이터.", "효과가 눈에 보이는 담당 하나부터 세운다.", "보고서 첫 줄에는 '결정해 달라는 것'을 쓰게 한다.", "버려지는 결과가 많다면 담당을 늘릴 때가 아니라 지시서를 고칠 때다."],
  exercises=[
   ex("첫 에이전트 지시서 쓰기", 30, "가장 효과가 눈에 보이는 반복 업무 하나를 넘긴다.",
      "[요청] 아래 반복 업무를 맡길 AI 담당의 지시서를 6개 항목으로 작성하라.\n【목적】 이 담당이 존재하는 이유 한 문장\n【입력】 매번 받는 자료와 위치\n【절차】 단계별 작업 순서\n【산출】 결과물 형식(첫 줄은 '내가 결정할 것')\n【금지】 하면 안 되는 일(예: 확인 안 된 수치 단정, 외부 발송)\n【검수】 사람이 확인하는 지점과 표본 비율\n[맥락] {company} · {product} · {market} · {team} 체제\n[반복 업무] ",
      "에이전트 지시서 1개", ["【금지】에 외부 발송·개인정보 입력 금지를 넣었다", "2주 동안 결과물을 표본으로 원자료와 대조했다"]),
   ex("월요일 아침 브리핑 한 장", 20, "한 주를 한 장으로 받아 본다.",
      "[요청] 지난주 아래 자료를 '월요일 아침 브리핑' 1장으로 정리하라.\n순서: ① 이번 주 내가 결정할 것(최대 3개) ② 새로 생긴 이상 신호 ③ 미결 이슈와 담당·기한 ④ 지난주 결정의 후속 상황 ⑤ 참고 자료 링크.\n[제약] 각 항목은 3줄 이내, 출처 없는 내용은 [미확인].\n[자료] ",
      "주간 브리핑 1장", ["읽는 데 5분이 넘으면 양식을 줄였다"]),
   ex("결정 로그 만들기", 15, "목표가 원칙을 이기지 않도록 예외를 기록한다(F1).",
      "앞으로 쓸 '결정 로그' 양식을 만들어라. 항목: 날짜, 결정 내용, 대상(파트너·시장), 근거 자료, 검토한 대안과 배제 이유, 원칙에서 벗어난 예외인지 여부와 사유, 다시 볼 날짜, 결정자. 그리고 아래 최근 결정 3건을 이 양식으로 옮겨 적어라.\n최근 결정: ",
      "결정 로그와 첫 3건", ["예외 결정에 '다시 볼 날짜'를 붙였다"]),
  ]),
 dict(id="ch11", no=11, part="scale", title="90일, 그리고 그 다음",
  oneLine="가장 시끄러운 문제가 아니라 가장 값어치 큰 문제 하나에 90일을 건다.",
  summary=["매일의 불을 끄며 살면 10년이 지나도 근본은 달라지지 않는다. 저자는 '90일 뒤에는 (   )을 근거로 결정할 수 있다'는 빈칸 문장으로 목표를 세우고, 캘린더에 매주 2시간 회의 없는 시간을 반복 일정으로 먼저 박아 넣었다.",
           "0주 케이스 선택, 1~2주 기존 시장 간 자원 재배분, 3~4주 1순위 시장의 시장·경쟁 재분석, 5~6주 기존 파트너 재평가, 7~8주 실효 단가표와 인센티브안, 9~10주 재평가 상위 파트너에게 제안하고 피드백 받기, 11~13주 마스터플랜 완성과 경영진 보고로 이어진다. 에필로그는 도구 이름은 몇 번이고 바뀌겠지만, 경험을 질문으로 바꾸는 능력만은 낡지 않는다고 말한다."],
  lessons=["시끄러운 실패만 쫓다 조용한 실패를 10년 방치하지 않는다.", "캘린더에 주 2시간을 먼저 고정한다. F5를 끊는 가장 확실한 방법이다.", "제안은 재평가 상위 파트너에게 먼저 하고 피드백을 받는다.", "매 분기 90일 과제 하나가 실제로 달력에 자리 잡게 한다."],
  exercises=[
   ex("90일 문장과 케이스 선택 (0주)", 20, "무엇을 근거로 결정할 수 있게 될지 먼저 정한다.",
      "[요청] 내가 가진 문제 후보를 '시끄러운 문제'(매일 시달림)와 '조용한 문제'(문제로 느끼지 못하지만 오래 정체)로 나누고, 매출 영향·되돌릴 수 없는 정도·{team} 체제로 풀 수 있는지로 하나를 골라라. 고른 문제로 '이 문제에 대해 90일 뒤에는 (   )을 근거로 결정할 수 있다' 문장의 빈칸을 채운 안 3개를 제시하라.\n[맥락] {company} · {product} · {market}\n[문제 후보] ",
      "90일 문장과 선택한 케이스", ["캘린더에 매주 2시간 반복 일정을 만들었다", "조용한 문제 후보를 한 번 더 살펴봤다"]),
   ex("13주 로드맵 짜기", 30, "책의 순서를 내 문제에 맞춰 주차별 계획으로 바꾼다.",
      frame("90일 전략 과제", "90일 문장, 앞선 장의 산출물", "선택한 문제를 13주 로드맵으로 짜라. 기본 순서: 1~2주 시장 간 자원 재배분 → 3~4주 1순위 시장·경쟁 재분석 → 5~6주 기존 파트너 재평가 → 7~8주 실효 단가표·인센티브안 → 9~10주 상위 파트너 제안과 피드백 → 11~13주 마스터플랜과 경영진 보고. 주차마다 산출물, 사용할 실습, 사람 판단이 필요한 지점, 주 2시간 안에 끝낼 수 있는지 표시하라.", ["2시간을 넘는 주차는 쪼개거나 AI 담당에게 넘길 일을 표시"], "13주 표"),
      "13주 로드맵", ["주차별 산출물을 이 페이지의 실습과 연결했다"]),
   ex("경영진 보고 1장 마스터플랜", 30, "90일의 결론을 한 장으로 승인받는다.",
      frame("90일 전략 과제", "13주 동안의 산출물 전체", "경영진 보고용 마스터플랜 1장을 작성하라. 순서: 결론(무엇을 결정해 달라는가) → 근거 3개(데이터 출처 포함) → 검토한 대안과 배제 이유 → 실행 계획(분기별) → 필요한 자원 → 위험과 철수 기준 → 다음 90일 과제.", ["결론을 첫 문단에", "[추정]이 남은 근거는 그 사실을 숨기지 말 것"], "A4 1장"),
      "마스터플랜 1장", ["다음 분기 90일 과제를 정하고 캘린더에 넣었다"]),
  ]),
]

BOOK = {
 "schemaVersion": 1,
 "title": "AI 플러스 해외영업",
 "subtitle": "30년 해외영업이 답하지 못한 질문들 — 챗GPT·클로드·에이전트로 다시 풀다",
 "status": "출간 준비 중인 원고의 요약입니다. 원고는 계속 다듬고 있어 제목과 장 구성은 바뀔 수 있습니다.",
 "source": "2026년 8월 서술형 개정 원고(프롤로그·11장·에필로그)를 바탕으로 요약했습니다. 실습은 원고의 실행 프롬프트를 독자 회사에 맞게 일반화한 것입니다.",
 "thesis": "30년 해외사업 현장의 실제 문제를, AI 에이전트 팀으로 다시 푸는 법.",
 "lead": "중국 대리상 사업의 정체라는 한 케이스를 처음부터 끝까지 따라가며, 시장조사·경쟁·파트너·가격·계약·조직 운영을 AI와 함께 다시 설계합니다. 장마다 요약을 읽고, 내 회사 정보로 실습 프롬프트를 바로 복사해 쓸 수 있습니다.",
 "propositions": [
  ["덧붙이면 아무 일도 없다", "AI를 기존 업무에 얹는 것만으로는 성과가 나지 않습니다. 업무의 순서를 다시 짜야 합니다."],
  ["고통은 덩어리로 온다", "해외사업의 문제는 흐름이 아니라 동시에 터지는 케이스로 옵니다. 케이스로 써야 풀 수 있습니다."],
  ["개인은 팀이 될 수 있다", "반복 실행이 대부분인 해외영업 담당자는 역할을 나눈 AI 담당들로 팀을 꾸릴 수 있습니다."],
 ],
 "readers": [
  ["스타트업", "제품은 있지만 해외 레퍼런스가 없는 창업자·초기 사업개발 담당", "최소 자원으로 '될 나라 하나'를 골라내는 필터"],
  ["중소기업", "사장이 직접 챙기는 수출 담당 1~2인", "파트너 발굴·검증 자동화, 계약·인증 1차 스크리닝"],
  ["중견기업", "법인·지사를 가진 해외사업팀", "국가·파트너 우선순위, 경영진 보고 산출물, 팀 AI 운영 규칙"],
 ],
 "notThis": ["AI 도구 사용 설명서가 아닙니다.", "코드 없이 끝까지 따라올 수 있습니다.", "개론서가 아니라, 읽고 나면 실행 산출물이 손에 남습니다.", "성공 자랑보다 실패의 구조를 먼저 보여 줍니다."],
 "prologue": {"title": "프롤로그 · 그날 세 통의 메일", "text": "2016년 어느 월요일 아침, 화동·화남·화북에서 가격, 권역, 인센티브에 관한 세 통의 불만 메일이 동시에 도착합니다. 15년에 걸쳐 지리·제품·프로젝트라는 세 기준이 기록 없이 겹쳐 쌓인 구조가, 온라인 가격이 투명해지는 순간 갈등으로 터져 나옵니다. 책은 묻습니다. 이 메일이 오늘 도착한다면, AI 팀이 있다면 무엇이 달라지는가."},
 "epilogue": {"title": "에필로그 · 낡지 않는 것", "text": "도구의 이름은 몇 번이고 바뀔 것입니다. 30년이든 10년이든, 이제 막 시작한 몇 년이든 경험을 질문으로 바꾸는 법을 익혔다면 그 능력만은 다음 도구로 그대로 가지고 넘어갑니다. 매 분기 90일짜리 전략 과제 하나를 달력에 올려 두는 것에서 시작하라고 권합니다."},
 "contrast": {"loud": ["시끄러운 실패", "가격 붕괴와 영토 분쟁에 매일 시달리며 시간을 다 빼앗깁니다."], "quiet": ["조용한 실패", "아무 일도 없어 문제로 느끼지 못하다가 10년이 지나서야 정체를 압니다."], "lesson": "시끄러운 문제만 쫓다 보면 조용한 문제를 10년 동안 방치하게 됩니다."},
 "failures": [
  ["F1", "목표가 원칙을 이긴다", "분기 목표가 급할 때마다 원칙이 조금씩 바뀌고, 그 예외가 기록되지 않습니다.", "ch10"],
  ["F2", "보이지 않는 현장", "파트너의 손익과 하위 유통의 실제 판매를 오랫동안 모릅니다.", "ch05"],
  ["F3", "비교 불가능한 조건", "결제조건·인코텀즈·통화가 섞여 파트너별 실질 수익성을 줄 세우지 못합니다.", "ch08"],
  ["F4", "매뉴얼 없는 대응", "가격 클레임에 표준 대응이 없어 담당자마다 다른 답을 합니다.", "ch08"],
  ["F5", "전략 시간의 부재", "한 달의 대부분이 반복 실행이라 새로운 판단에 쓸 시간이 없습니다.", "ch11"],
  ["F6", "되돌릴 수 없는 연 1회 결정", "한 번 발표하면 1년 동안 모든 거래선에 동시에 적용되는 인센티브 정책.", "ch07"],
 ],
 "agents": [
  ["시장 리서처", "시장 규모·가격대·규제 1차 조사, 주간 시장 브리핑", "가설 설정, 출처 검증"],
  ["채널 감시자", "온라인 최저가와 판매자 계층 스캔, 판매자와 파트너 매핑", "이상 신호의 해석"],
  ["가격·마진 분석가", "거래조건별 실질 마진 정규화, 가격 시나리오", "마진 정책 결정"],
  ["인센티브 설계자", "등급·기여도 규칙 초안, 파트너별 수령액·반응 시뮬레이션", "최종 규칙 승인"],
  ["파트너 평가관", "스코어카드(정량 60 / 정성 40), 손익 역산, 유지·교체 근거", "관계 판단, 교체 결정"],
  ["클레임 대응관", "클레임 유형 분류, 표준 1차 답변 초안, 계약 근거 인용", "발송 전 검수(필수)"],
  ["법무 스크리너", "계약 쟁점 1차 정리, 대응 기록화, 법무 이관 요약서", "법무팀 판단(대체 불가)"],
  ["오케스트레이터", "주간 브리핑 취합, 미결 이슈 추적, 결정 로그 관리", "우선순위 지정"],
 ],
 "promptFrame": [["[트랙]", "기존시장 재활성화인지, 신규 진입인지"], ["[내 제약]", "담당 인원과 이번 주 가용 시간"], ["[맥락]", "회사 컨텍스트 파일과 이전 실습의 산출물"], ["[요청]", "이번에 만들 것 하나"], ["[제약]", "확인 안 된 수치는 [추정], 모르는 이름은 [미확인], 지어내지 않기"], ["[출력형식]", "표·분량·마지막 결론 줄"]],
 "appendix": "원고의 부록은 성숙시장(싱가포르·대만·홍콩·호주) 재진단과 신규시장(인도·중남미) 진입 워크스루, 실패 구조와 AI 팀 지도를 담고 있습니다. 출간 시점에 맞춰 이 섹션에 이어 붙일 예정입니다.",
 "privacy": "입력한 회사 정보와 실습 체크 표시는 이 브라우저에만 저장되며 어디에도 전송되지 않습니다. AI 도구에 붙여 넣기 전에 파트너 실명, 연락처, 계약 금액 같은 민감 정보는 익명화하세요.",
 "parts": PARTS,
 "chapters": CHAPTERS,
}

def page(name, title, desc, kind, canonical, fallback):
    return f'''<!doctype html>
<!-- Generated by scripts/build_global_sales_book.py. Content: content/global-sales-book.json -->
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{canonical}"><meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{BASE}{canonical}"><meta property="og:image" content="{BASE}assets/photos/desk-notebook.webp"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/site/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/site/site.css"><link rel="stylesheet" href="assets/site/global-sales-book.css"></head>
<body data-gs-page="{kind}"><main id="main" class="gsb" tabindex="-1"><div class="gs-wrap gs-loading" role="status">책 요약과 실습을 불러오는 중입니다.</div></main>
<noscript><div class="gs-wrap"><p>이 페이지는 JavaScript로 내용을 보여 줍니다.</p>{fallback}</div></noscript>
<script type="module" src="assets/site/site.js"></script><script type="module" src="assets/site/global-sales-book.js"></script></body></html>
'''

JS = r'''import * as wb from './global-sales-workbook.js';
const root = document.getElementById('main');
const kind = document.body.dataset.gsPage;
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const HUB = 'global-sales-book.html', CH = id => 'global-sales-chapter.html?id=' + encodeURIComponent(id);
const FIELDS = [['company','회사 또는 브랜드','예: 우리 회사(익명 가능)','[우리 회사]'],['product','제품·서비스','예: 디지털도어락','[제품]'],['market','검토하는 시장','예: 중국','[대상 시장]'],['team','해외사업 담당 인원','예: 1인','[담당 인원]']];
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch { return false; } }
};
const ctx = () => store.get('gsb-context', {});
const fill = text => { const c = ctx(); return text.replace(/\{(company|product|market|team)\}/g, (_, k) => (c[k] || '').trim() || FIELDS.find(f => f[0] === k)[3]); };
const progress = () => store.get('gsb-progress', {});
const keyOf = (ch, i, j) => `${ch}:${i}:${j}`;
const countDone = ch => { const p = progress(); return ch.exercises.reduce((n, e, i) => n + e.checks.filter((_, j) => p[keyOf(ch.id, i, j)]).length, 0); };
const countAll = ch => ch.exercises.reduce((n, e) => n + e.checks.length, 0);
const label = ch => `${ch.no}장. ${ch.title}`;

function contextForm(data) {
  const c = ctx();
  return `<section class="gs-section gs-context" aria-labelledby="gs-ctx-title"><p class="gs-eyebrow">MY CONTEXT</p><h2 id="gs-ctx-title">내 회사 정보로 실습 프롬프트 채우기</h2><p>입력하면 모든 장의 실습 프롬프트 속 <code>[우리 회사]</code> 같은 빈칸이 바뀝니다. 비워 두면 빈칸 그대로 복사됩니다.</p>
  <form id="gs-ctx" class="gs-ctx-grid">${FIELDS.map(([k, name, ph]) => `<label>${esc(name)}<input name="${k}" value="${esc(c[k] || '')}" placeholder="${esc(ph)}" autocomplete="off" maxlength="60"></label>`).join('')}
  <div class="gs-ctx-actions"><button type="submit" class="gs-btn">저장</button><button type="button" class="gs-btn ghost" id="gs-ctx-clear">지우기</button><span id="gs-ctx-status" role="status" aria-live="polite"></span></div></form>
  <p class="gs-note">${esc(data.privacy)}</p></section>`;
}
function bindContext() {
  const form = document.getElementById('gs-ctx'); if (!form) return;
  const status = document.getElementById('gs-ctx-status');
  form.addEventListener('submit', e => { e.preventDefault(); const v = Object.fromEntries(new FormData(form)); status.textContent = store.set('gsb-context', v) ? '저장했습니다. 장별 실습에 반영됩니다.' : '이 브라우저에서는 저장할 수 없습니다.'; });
  document.getElementById('gs-ctx-clear').addEventListener('click', () => { store.set('gsb-context', {}); form.reset(); form.querySelectorAll('input').forEach(i => i.value = ''); status.textContent = '지웠습니다.'; });
}

function hub(data) {
  document.title = `${data.title} · 책 준비 · Joyhouse`;
  const chapterCard = ch => { const d = countDone(ch), a = countAll(ch); return `<li><a class="gs-card" href="${CH(ch.id)}"><span class="gs-card-no">${String(ch.no).padStart(2,'0')}</span><strong>${esc(ch.title)}</strong><span>${esc(ch.oneLine)}</span><small>실습 ${ch.exercises.length}개${d ? ` · 확인 ${d}/${a}` : ''}</small></a></li>`; };
  root.innerHTML = `<header class="gs-hero"><div class="gs-wrap"><nav class="gs-crumb" aria-label="현재 위치"><a href="learn.html">배움</a> / <span aria-current="page">해외영업 책 준비</span></nav>
  <p class="gs-eyebrow">BOOK IN PROGRESS · 출간 준비</p><h1>${esc(data.title)}</h1><p class="gs-sub">${esc(data.subtitle)}</p><p class="gs-lead">${esc(data.lead)}</p>
  <p class="gs-status">${esc(data.status)}</p><div class="gs-actions"><a class="gs-btn light" href="${CH(data.chapters[0].id)}">1장부터 읽기</a><a class="gs-btn line" href="#gs-ctx-title">실습 준비하기</a><a class="gs-btn line" href="global-sales-intro.html">집필 배경과 목차</a></div></div></header>
  <div class="gs-wrap">
  <section class="gs-section gs-thesis"><p class="gs-eyebrow">ONE LINE</p><blockquote>${esc(data.thesis)}</blockquote><div class="gs-three">${data.propositions.map(([t, s]) => `<article><h3>${esc(t)}</h3><p>${esc(s)}</p></article>`).join('')}</div></section>
  <section class="gs-section"><p class="gs-eyebrow">PROLOGUE</p><h2>${esc(data.prologue.title)}</h2><p class="gs-big">${esc(data.prologue.text)}</p></section>
  <section class="gs-section" aria-labelledby="gs-toc"><p class="gs-eyebrow">CONTENTS</p><h2 id="gs-toc">장별 요약과 실습</h2>
  ${data.parts.map(p => `<div class="gs-part"><div class="gs-part-head"><h3>${esc(p.name)}</h3><p>${esc(p.text)}</p></div><ol class="gs-cards">${data.chapters.filter(c => c.part === p.id).map(chapterCard).join('')}</ol></div>`).join('')}</section>
  <section class="gs-section gs-tinted"><p class="gs-eyebrow">THE CONTRAST</p><h2>시끄러운 실패와 조용한 실패</h2><div class="gs-two"><article><h3>${esc(data.contrast.loud[0])}</h3><p>${esc(data.contrast.loud[1])}</p></article><article><h3>${esc(data.contrast.quiet[0])}</h3><p>${esc(data.contrast.quiet[1])}</p></article></div><p class="gs-big">${esc(data.contrast.lesson)}</p></section>
  <section class="gs-section"><p class="gs-eyebrow">F1 — F6</p><h2>책을 관통하는 여섯 가지 실패 구조</h2><div class="gs-table" role="region" tabindex="0" aria-label="실패 구조 표"><table><thead><tr><th scope="col">구조</th><th scope="col">무슨 일이 생기나</th><th scope="col">다루는 장</th></tr></thead><tbody>${data.failures.map(([k, t, s, ch]) => { const c = data.chapters.find(x => x.id === ch); return `<tr><th scope="row">${esc(k)} ${esc(t)}</th><td>${esc(s)}</td><td><a href="${CH(ch)}">${esc(c ? label(c) : ch)}</a></td></tr>`; }).join('')}</tbody></table></div></section>
  <section class="gs-section"><p class="gs-eyebrow">AI TEAM</p><h2>혼자서 꾸리는 여덟 명의 AI 팀</h2><p>한 번에 세우지 않고, 효과가 눈에 보이는 담당부터 하나씩 세웁니다. 사람이 판단하는 지점은 넘기지 않습니다.</p><ol class="gs-agents">${data.agents.map(([n, d, h]) => `<li><strong>${esc(n)}</strong><span>${esc(d)}</span><small>사람의 몫: ${esc(h)}</small></li>`).join('')}</ol></section>
  <section class="gs-section gs-two"><div><p class="gs-eyebrow">FOR WHOM</p><h2>이런 분께</h2><ul class="gs-readers">${data.readers.map(([t, w, g]) => `<li><strong>${esc(t)}</strong> ${esc(w)}<br><span>→ ${esc(g)}</span></li>`).join('')}</ul></div><div><p class="gs-eyebrow">WHAT IT IS NOT</p><h2>이 책이 아닌 것</h2><ul>${data.notThis.map(s => `<li>${esc(s)}</li>`).join('')}</ul></div></section>
  <section class="gs-section gs-tinted"><p class="gs-eyebrow">PROMPT FRAME</p><h2>모든 실습 프롬프트의 공통 골격</h2><dl class="gs-frame">${data.promptFrame.map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl></section>
  ${contextForm(data)}
  <section class="gs-section"><p class="gs-eyebrow">EPILOGUE</p><h2>${esc(data.epilogue.title)}</h2><p class="gs-big">${esc(data.epilogue.text)}</p><p>${esc(data.appendix)}</p><p class="gs-note">${esc(data.source)}</p>
  <div class="gs-actions"><a class="gs-btn" href="contact.html">해외·중국 사업 상담하기</a><a class="gs-btn ghost" href="casebook.html">실행 예시와 템플릿</a></div></section></div>`;
  bindContext();
}

function chapter(data, id, workbook) {
  const list = data.chapters, i = Math.max(0, list.findIndex(c => c.id === id)), ch = list[i];
  const w = workbook?.chapters?.[ch.id];
  const part = data.parts.find(p => p.id === ch.part), prev = list[i - 1], next = list[i + 1];
  document.title = `${label(ch)} · ${data.title} · Joyhouse`;
  document.querySelector('meta[name="description"]')?.setAttribute('content', ch.oneLine);
  const p = progress(), c = ctx(), empty = !FIELDS.some(([k]) => (c[k] || '').trim());
  root.innerHTML = `<header class="gs-hero gs-hero-ch"><div class="gs-wrap"><nav class="gs-crumb" aria-label="현재 위치"><a href="learn.html">배움</a> / <a href="${HUB}">${esc(data.title)}</a> / <a href="global-sales-intro.html">책 소개</a> / <span aria-current="page">${ch.no}장</span></nav>
  <p class="gs-eyebrow">${esc(part.name)} · CHAPTER ${ch.no}</p><h1>${esc(ch.title)}</h1><p class="gs-lead">${esc(ch.oneLine)}</p></div></header>
  <div class="gs-wrap"><nav class="gs-chips" aria-label="장 이동">${list.map(x => `<a href="${CH(x.id)}"${x.id === ch.id ? ' aria-current="page"' : ''}>${x.no}</a>`).join('')}</nav>
  <section class="gs-section gs-summary wb-reading"><div><p class="gs-eyebrow">SUMMARY</p><h2>이 장의 이야기</h2>${ch.summary.map(s => `<p>${esc(s)}</p>`).join('')}${wb.story(w)}</div><aside><p class="gs-eyebrow">KEY LESSONS</p><h2>가져갈 것</h2><ul class="gs-lessons">${ch.lessons.map(s => `<li>${esc(s)}</li>`).join('')}</ul></aside></section>
  ${wb.diagram(w)}${wb.calculator(ch)}${wb.project(w,ch,fill)}
  <section class="gs-section" aria-labelledby="gs-practice"><p class="gs-eyebrow">PRACTICE</p><h2 id="gs-practice">실습 ${ch.exercises.length}개</h2>
  ${workbook ? `<p class="gs-note">${esc(workbook.disclaimer)}</p>` : ''}
  ${empty ? `<p class="gs-note">프롬프트의 <code>[우리 회사]</code> 같은 빈칸을 미리 채우려면 <a href="${HUB}#gs-ctx-title">내 회사 정보</a>를 먼저 입력하세요.</p>` : ''}
  ${ch.exercises.map((e, n) => `<article class="gs-ex" aria-labelledby="ex-${n}"><header><span class="gs-ex-no">실습 ${n + 1}</span><h3 id="ex-${n}">${esc(e.title)}</h3><span class="gs-time">약 ${e.minutes}분</span></header><p><b>목표</b> ${esc(e.goal)}</p>
  ${wb.lab(w,e,n,ch)}<div class="gs-prompt"><div class="gs-prompt-bar"><span>프롬프트 · ChatGPT나 Claude에 붙여 넣기</span><button type="button" class="gs-btn small" data-copy="${n}">복사</button></div><pre tabindex="0" id="prompt-${n}">${esc(fill(e.prompt))}</pre></div>
  <p class="gs-copy-status" id="copy-${n}" role="status" aria-live="polite"></p><p><b>산출물</b> ${esc(e.output)}</p>
  <fieldset class="gs-checks"><legend>스스로 확인하기</legend>${e.checks.map((s, j) => { const k = keyOf(ch.id, n, j); return `<label><input type="checkbox" data-key="${esc(k)}"${p[k] ? ' checked' : ''}> ${esc(s)}</label>`; }).join('')}</fieldset></article>`).join('')}
  <p class="gs-note">${esc(data.privacy)}</p></section>
  <nav class="gs-pager" aria-label="이전·다음 장">${prev ? `<a href="${CH(prev.id)}">← ${esc(label(prev))}</a>` : `<a href="${HUB}">← 책 소개와 목차</a>`}${next ? `<a href="${CH(next.id)}">${esc(label(next))} →</a>` : `<a href="${HUB}">책 소개와 목차 →</a>`}</nav></div>`;
  wb.bind(w,ch,root);
  root.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', async () => {
    const n = b.dataset.copy, s = document.getElementById('copy-' + n);
    try { await navigator.clipboard.writeText(document.getElementById('prompt-' + n).textContent); s.textContent = '프롬프트를 복사했습니다.'; }
    catch { s.textContent = '자동 복사를 쓸 수 없습니다. 프롬프트를 직접 선택해 복사해 주세요.'; }
  }));
  root.querySelectorAll('input[data-key]').forEach(box => box.addEventListener('change', () => { const all = progress(); if (box.checked) all[box.dataset.key] = 1; else delete all[box.dataset.key]; store.set('gsb-progress', all); }));
}

try {
  const res = await fetch('content/global-sales-book.json', {cache: 'no-cache'});
  if (!res.ok) throw new Error('load');
  const data = await res.json();
  if (!Array.isArray(data.chapters) || !data.chapters.length) throw new Error('empty');
  const workbook = await wb.loadWorkbook();
  if (kind === 'intro') wb.intro(data, root); else if (kind === 'chapter') chapter(data, new URLSearchParams(location.search).get('id'), workbook); else hub(data);
  if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
} catch {
  root.innerHTML = `<div class="gs-wrap gs-loading"><h1>내용을 불러오지 못했습니다.</h1><p>잠시 후 다시 시도해 주세요.</p><button type="button" class="gs-btn" id="gs-retry">다시 시도</button> <a href="learn.html">배움으로 돌아가기</a></div>`;
  document.getElementById('gs-retry').addEventListener('click', () => location.reload());
}
'''

CSS = '''@import url('global-sales-workbook.css');
.gsb{--gs-ink:#14213d;--gs-gold:#9b753f;--gs-paper:#f5f3ee;--gs-line:#d9dfe6;color:var(--gs-ink);font-size:17px;line-height:1.8}
.gs-wrap{max-width:1120px;margin:0 auto;padding:0 24px}.gs-loading{padding:80px 24px;min-height:60vh}
.gs-hero{background:var(--gs-ink);color:#fff;padding:64px 0 56px}.gs-hero a{color:#fff}.gs-hero-ch{padding:48px 0 40px}
.gs-crumb{font-size:14px;color:#cdd5e0;margin-bottom:28px}.gs-crumb a{text-underline-offset:4px}
.gs-eyebrow{font-size:12px;letter-spacing:.14em;font-weight:700;color:var(--gs-gold);margin:0 0 12px}.gs-hero .gs-eyebrow{color:#dbc398}
.gs-hero h1{font-size:clamp(36px,5vw,62px);line-height:1.2;letter-spacing:-.04em;margin:0 0 14px}.gs-sub{font-size:clamp(18px,2vw,22px);color:#e9dcc3;margin:0 0 22px}
.gs-lead{font-size:19px;max-width:780px}.gs-status{border-left:3px solid #dbc398;padding-left:16px;color:#d5dce7;font-size:15px;max-width:780px}
.gs-actions{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.gs-btn{display:inline-block;font:inherit;font-weight:700;font-size:15px;background:var(--gs-ink);color:#fff;border:2px solid var(--gs-ink);border-radius:6px;padding:11px 18px;cursor:pointer;text-decoration:none}
.gs-btn.ghost{background:#fff;color:var(--gs-ink)}.gs-btn.light{background:#fff;color:var(--gs-ink);border-color:#fff}.gs-btn.line{background:transparent;border-color:#dbc398;color:#fff}.gs-btn.small{font-size:13px;padding:5px 12px;border-width:1px}
.gsb a:focus-visible,.gsb button:focus-visible,.gsb input:focus-visible,.gsb pre:focus-visible,.gs-table:focus-visible{outline:3px solid #bd8e31;outline-offset:3px}
.gs-section{padding:52px 0;border-bottom:1px solid var(--gs-line)}.gs-section h2{font-size:clamp(26px,3vw,36px);line-height:1.35;letter-spacing:-.03em;margin:0 0 18px}
.gs-section h3{font-size:20px;margin:0 0 8px}.gs-big{font-size:19px;max-width:860px}.gs-tinted{background:var(--gs-paper);padding:44px 32px;border-bottom:0;margin:32px 0;border-radius:8px}
.gs-thesis blockquote{font-size:clamp(24px,3vw,34px);font-weight:700;line-height:1.45;margin:0 0 30px;letter-spacing:-.03em}
.gs-three{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.gs-three article,.gs-two article{border-top:3px solid var(--gs-ink);padding-top:14px}
.gs-two{display:grid;grid-template-columns:1fr 1fr;gap:44px}
.gs-part{display:grid;grid-template-columns:240px 1fr;gap:28px;padding:26px 0;border-top:1px solid var(--gs-line)}.gs-part-head p{color:#4d5a6c;font-size:15px}
.gs-cards{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.gs-card{display:flex;flex-direction:column;gap:6px;height:100%;border:1px solid var(--gs-line);border-radius:8px;padding:18px;background:#fff;color:inherit;text-decoration:none;transition:border-color .15s}
.gs-card:hover{border-color:var(--gs-gold)}.gs-card-no{font-size:13px;font-weight:700;color:var(--gs-gold)}.gs-card strong{font-size:18px;line-height:1.4}.gs-card span:not(.gs-card-no){font-size:15px;color:#3f4b5c}.gs-card small{margin-top:auto;color:#5b6676}
.gs-table{overflow-x:auto}.gs-table table{width:100%;min-width:620px;border-collapse:collapse;font-size:16px}.gs-table th,.gs-table td{text-align:left;padding:14px;border-bottom:1px solid var(--gs-line);vertical-align:top}.gs-table thead th{background:var(--gs-paper)}
.gs-agents{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px;padding:0;list-style:none;counter-reset:a}
.gs-agents li{counter-increment:a;border:1px solid var(--gs-line);border-radius:8px;padding:16px;display:flex;flex-direction:column;gap:4px}.gs-agents li::before{content:counter(a);font-weight:700;color:var(--gs-gold)}.gs-agents span{font-size:15px}.gs-agents small{color:#5b6676}
.gs-readers{list-style:none;padding:0}.gs-readers li{padding:10px 0;border-bottom:1px solid var(--gs-line)}.gs-readers span{color:#4d5a6c;font-size:15px}
.gs-frame{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:10px 28px;margin:0}.gs-frame dt{font-family:ui-monospace,monospace;font-weight:700}.gs-frame dd{margin:0 0 8px}
.gs-ctx-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.gs-ctx-grid label{display:flex;flex-direction:column;font-size:14px;font-weight:700;gap:6px}
.gs-ctx-grid input{font:inherit;font-weight:400;padding:10px;border:1px solid #aab4c1;border-radius:6px}.gs-ctx-actions{grid-column:1/-1;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.gs-note{font-size:14px;color:#4d5a6c}.gsb code{background:var(--gs-paper);padding:1px 5px;border-radius:4px;font-size:.92em}
.gs-chips{display:flex;flex-wrap:wrap;gap:8px;margin:24px 0 0}.gs-chips a{min-width:40px;text-align:center;padding:6px 10px;border:1px solid var(--gs-line);border-radius:20px;text-decoration:none;color:inherit;font-weight:700}.gs-chips a[aria-current]{background:var(--gs-ink);color:#fff;border-color:var(--gs-ink)}
.gs-summary aside{background:var(--gs-paper);padding:24px;border-radius:8px}.gs-lessons{padding-left:1.2em}.gs-lessons li{margin-bottom:10px}
.gs-ex{border:1px solid var(--gs-line);border-radius:10px;padding:24px;margin:0 0 22px;background:#fff}.gs-ex header{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 14px;margin-bottom:8px}.gs-ex h3{margin:0;font-size:21px}
.gs-ex-no{font-size:13px;font-weight:700;color:var(--gs-gold)}.gs-time{font-size:13px;color:#5b6676;margin-left:auto}
.gs-prompt{border:1px solid #c9d0da;border-radius:8px;overflow:hidden;margin:14px 0 4px}.gs-prompt-bar{display:flex;justify-content:space-between;align-items:center;gap:12px;background:var(--gs-paper);padding:8px 12px;font-size:13px;color:#4d5a6c}
.gs-prompt pre{margin:0;padding:16px;white-space:pre-wrap;word-break:keep-all;overflow-wrap:anywhere;font:14px/1.75 ui-monospace,SFMono-Regular,Menlo,monospace;background:#fbfbf9;max-height:420px;overflow:auto}
.gs-copy-status{min-height:1.2em;font-size:13px;margin:0}.gs-checks{border:0;border-top:1px dashed var(--gs-line);padding:12px 0 0;margin:12px 0 0}.gs-checks legend{font-weight:700;font-size:15px;padding:0}
.gs-checks label{display:flex;gap:10px;align-items:flex-start;padding:5px 0;font-size:15px;cursor:pointer}.gs-checks input{margin-top:6px;width:18px;height:18px;flex:none}
.gs-pager{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:36px 0 64px}.gs-pager a{font-weight:700;text-underline-offset:5px}
@media(max-width:820px){.gs-three,.gs-two,.gs-part{grid-template-columns:1fr;gap:20px}.gs-ctx-grid{grid-template-columns:1fr 1fr}.gs-tinted{padding:28px 20px}.gsb{font-size:16px}.gs-hero{padding:44px 0}}
@media(max-width:520px){.gs-ctx-grid{grid-template-columns:1fr}.gs-ex{padding:18px}.gs-time{margin-left:0}}
@media print{.gs-actions,.gs-chips,.gs-prompt-bar button,.gs-context{display:none}.gs-hero{background:none;color:inherit}.gs-hero a{color:inherit}}
'''

def dump(path, obj):
    (ROOT / path).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def write(path, text):
    p = ROOT / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8", newline="\n")

def pages():
    toc = "".join(f'<li><a href="{CHAPTER}?id={c["id"]}">{c["no"]}장. {c["title"]}</a></li>' for c in CHAPTERS)
    write(HUB, page(HUB, "AI 플러스 해외영업 · 책 준비 · Joyhouse", "출간 준비 중인 《AI 플러스 해외영업》 원고 요약. 11개 장의 핵심과 내 회사에 바로 적용하는 AI 실습 프롬프트.", "hub", HUB,
                    f"<h1>{BOOK['title']}</h1><p>{BOOK['thesis']}</p><ol>{toc}</ol><p><a href=\"content/global-sales-book.json\">원본 요약 데이터 보기</a></p>"))
    write(CHAPTER, page(CHAPTER, "장별 요약과 실습 · AI 플러스 해외영업 · Joyhouse", "《AI 플러스 해외영업》 장별 요약과 AI 실습 프롬프트.", "chapter", CHAPTER,
                        f"<p><a href=\"{HUB}\">책 소개와 목차</a></p><ol>{toc}</ol>"))
    write("global-sales-intro.html", page("global-sales-intro.html", "집필 배경과 목차 · AI 플러스 해외영업 · Joyhouse", "책의 집필 배경, 목적, 독자 및 11개 장 목차와 실습 안내.", "intro", "global-sales-intro.html", f"<h1>{BOOK['title']} — 책 소개</h1><p>{BOOK['thesis']}</p><ol>{toc}</ol>"))
    write("content/global-sales-book.json", json.dumps(BOOK, ensure_ascii=False, indent=2) + "\n")
    write("assets/site/global-sales-book.js", JS)
    write("assets/site/global-sales-book.css", CSS)

def registry():
    r = load("content/site-registry.json")
    entry = {"href": HUB, "title": "AI 플러스 해외영업 · 책 준비", "group": "learn", "summary": "해외영업 수출 대리상 AI 책 요약 장별 실습 프롬프트"}
    r["pages"] = [p for p in r["pages"] if p["href"] != HUB]
    i = next(i for i, p in enumerate(r["pages"]) if p["href"] == "learn.html")
    r["pages"].insert(i + 1, entry)
    r["groups"][CHAPTER] = "learn"
    r["groups"]["global-sales-intro.html"] = "learn"
    r["pages"] = [p for p in r["pages"] if p["href"] != "global-sales-intro.html"]
    r["pages"].insert(i + 2, {"href": "global-sales-intro.html", "title": "AI 플러스 해외영업 · 집필 배경과 목차", "group": "learn", "summary": "책 집필 배경 목적 독자 목차 실습 안내"})
    sub = [s for s in r["subnavigation"]["learn.html"] if s[0] != HUB]
    sub.insert(0, [HUB, "해외영업 책 준비"])
    r["subnavigation"]["learn.html"] = sub
    dump("content/site-registry.json", r)

def discovery():
    sm = load("content/sitemap.json")
    item = {"href": HUB, "title": "AI 플러스 해외영업", "description": "출간 준비 중인 해외영업 책의 장별 요약과 AI 실습.", "art": 12}
    grp = next(g for g in sm["groups"] if any(p["href"] == "casebook.html" for p in g["pages"]))
    grp["pages"] = [p for p in grp["pages"] if p["href"] != HUB]
    grp["pages"].insert(next(i for i, p in enumerate(grp["pages"]) if p["href"] == "casebook.html"), item)
    grp["pages"] = [p for p in grp["pages"] if p["href"] != "global-sales-intro.html"]
    grp["pages"].insert(next(i for i, p in enumerate(grp["pages"]) if p["href"] == HUB) + 1, {"href": "global-sales-intro.html", "title": "해외영업 책 소개", "description": "집필 배경·목적·독자·전체 목차와 실습 안내.", "art": 12})
    dump("content/sitemap.json", sm)
    g = load("content/guide.json")
    rows = [[HUB, "AI 플러스 해외영업 · 책 준비", "tools", "공개 안내", "해외영업 책 요약과 장별 AI 실습", "해외영업 수출 대리상 중국 시장조사 가격 계약 인센티브 AI 프롬프트 실습 책"]]
    rows += [[f"{CHAPTER}?id={c['id']}", f"{c['no']}장. {c['title']} · AI 플러스 해외영업", "tools", "공개 안내", c["oneLine"], c["oneLine"] + " " + " ".join(e["title"] for e in c["exercises"])] for c in CHAPTERS]
    rows.append(["global-sales-intro.html", "AI 플러스 해외영업 · 집필 배경과 목차", "tools", "공개 안내", "책 집필 배경, 목적, 독자와 11장 목차", "해외영업 책 집필 배경 목적 목차 저자 실습 워크북"])
    targets = {x[0] for x in rows}
    g["entries"] = [e for e in g["entries"] if e[0] not in targets] + rows
    dump("content/guide.json", g)
    path = "scripts/upgrade_site_discovery.py"
    s = (ROOT / path).read_text(encoding="utf-8")
    if "'global-sales-chapter.html'" not in s:
        s = s.replace("'lesson.html'}", "'lesson.html', 'global-sales-chapter.html'}", 1)
        block = '''    # Book summary chapters (scripts/build_global_sales_book.py)
    book_path = ROOT / 'content/global-sales-book.json'
    if book_path.exists():
        for ch in json.loads(book_path.read_text(encoding='utf-8')).get('chapters', []):
            urls.append(BASE + 'global-sales-chapter.html?id=' + ch['id'])
'''
        i = s.index("    xml = ")
        s = s[:i] + block + s[i:]
        assert "'global-sales-chapter.html'}" in s
        write(path, s)

def main():
    pages(); registry(); discovery()
    n = sum(len(c["exercises"]) for c in CHAPTERS)
    print(f"Built {HUB} + {len(CHAPTERS)} chapter routes with {n} exercises; registry, sitemap and search wired.")

if __name__ == "__main__":
    main()
