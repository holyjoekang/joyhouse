"""Generate the LifeOn synthetic interview study. Run with stock Python 3.11+."""
import csv
import json
import random
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SEED = 20261205
REGIONS = {"seoul": "서울", "outside": "서울 외"}
AGE_LABELS = ("50~59세", "60~69세", "70세 이상")
# Ministry of the Interior and Safety, Nov 2026: nationals, registered population.
POPULATION = {"seoul": (1455752, 1310870, 1310039), "outside": (7116118, 6695502, 6067611)}
REGION_QUOTA = {"seoul": 800, "outside": 200}
SEGMENTS = {
    "course": "배움·정기 강좌", "work": "경력·사회참여",
    "culture": "문화·일일 체험", "group": "동행·소모임",
}
QUESTIONS = {
    "purpose": ("이번 방문에서 한 가지를 고른다면 무엇인가요?", list(SEGMENTS.values())),
    "criterion": ("후보를 줄일 때 가장 먼저 확인할 조건은 무엇인가요?", ["요일·시간", "거리·교통", "비용", "자격·준비물"]),
    "login": ("동네지도에서 로그인을 요청하면 어떻게 하겠나요?", ["로그인 진행", "공개 목록으로 이동", "탐색 보류"]),
    "device": ("저장한 후보를 어떤 기기에서 다시 볼 예정인가요?", ["같은 기기", "다른 기기", "가족에게 공유"]),
    "confirm": ("외부 신청처로 이동했을 때 가장 필요한 안내는 무엇인가요?", ["접수 완료 여부", "신청 절차", "준비물·장소"]),
    "trigger": ("다시 찾을 이유를 하나 고른다면 무엇인가요?", ["다음 모집일", "이번 주 빈 시간", "동행 약속", "당분간 없음"]),
    "slot": ("활동할 수 있는 시간을 어떻게 정하나요?", ["평일 낮", "주말·저녁", "요일마다 다름"]),
    "support": ("신청 도중 막히면 어떤 도움을 먼저 쓰겠나요?", ["스스로 다시 시도", "기관에 문의", "가족·지인 도움"]),
}
STAGES = {
    "fit": ("적합 후보 발견", "첫 방문에 내 시간·거리·자격에 맞는 후보를 한 건 이상 고른 설정"),
    "saved": ("관심 후보 저장", "적합 후보 중 한 건을 저장한 설정"),
    "applied": ("원기관 신청 완료", "적합 후보의 원기관 접수를 마친 설정. 관심 저장을 거치지 않아도 가능"),
    "attended": ("활동 참석", "원기관 접수 후 한 차례 실제 활동에 간 것으로 모의 처리한 상태"),
    "returned": ("4주차 자발적 재사용", "22~28일 사이 알림 링크 없이 다시 열어 저장·일정 추가·신청 상태 확인 중 하나를 한 설정"),
}
FEATURES = {
    "conditions": ("조건 먼저 보기", (1, 0, 0)),
    "handoff": ("저장·기기 이어보기", (0, 1, 0)),
    "followup": ("신청 상태·다음 일정", (0, 0, 1)),
}
SOURCE = "https://jumin.mois.go.kr/ageStatMonth.do"


def age_quota(region):
    counts = POPULATION[region]
    n = REGION_QUOTA[region]
    total = sum(counts)
    seats = [n * count // total for count in counts]
    remainders = [n * count % total for count in counts]
    for idx in sorted(range(len(counts)), key=lambda i: -remainders[i])[:n - sum(seats)]:
        seats[idx] += 1
    return seats


def pick(rng, question, weights):
    return rng.choices(QUESTIONS[question][1], weights, k=1)[0]


def participants():
    rng = random.Random(SEED)
    quotas = [(region, age) for region in REGIONS for age, n in zip(AGE_LABELS, age_quota(region)) for _ in range(n)]
    rng.shuffle(quotas)
    rows = []
    for index, (region, age) in enumerate(quotas, 1):
        segment = rng.choices(list(SEGMENTS), (32, 23, 25, 20))[0]
        criterion_weights = {"course": (38, 20, 18, 24), "work": (25, 19, 14, 42),
                             "culture": (34, 31, 25, 10), "group": (28, 44, 16, 12)}
        trigger_weights = {"course": (50, 26, 8, 16), "work": (42, 23, 10, 25),
                           "culture": (19, 49, 13, 19), "group": (12, 20, 56, 12)}
        answers = {
            "purpose": SEGMENTS[segment], "criterion": pick(rng, "criterion", criterion_weights[segment]),
            "login": pick(rng, "login", (39, 43, 18)), "device": pick(rng, "device", (55, 30, 15)),
            "confirm": pick(rng, "confirm", (47, 28, 25)), "trigger": pick(rng, "trigger", trigger_weights[segment]),
            "slot": pick(rng, "slot", (40, 34, 26)), "support": pick(rng, "support", (53, 28, 19)),
        }
        draws = {k: rng.random() for k in STAGES}
        rows.append({"id": f"SYN-{index:04d}", "region": region, "age": age,
                     "segment": segment, "answers": answers, "draws": draws})
    return rows


def behavior(person, features, extra_prompt=False):
    a = person["answers"]
    u = person["draws"]
    conditions, handoff, followup = features
    timing = a["slot"] != "평일 낮"
    eligible = a["criterion"] in ("자격·준비물", "요일·시간")
    reluctant = a["login"] == "탐색 보류"
    unsure = a["confirm"] == "접수 완료 여부"
    devices = a["device"] != "같은 기기"
    wants_next = a["trigger"] != "당분간 없음"
    assisted = a["support"] != "스스로 다시 시도"

    fit_p = .78 - .10 * timing - .07 * eligible - .12 * reluctant
    fit_p += conditions * (.02 + .08 * eligible + .03 * timing)
    fit_p -= extra_prompt * (.07 + .16 * reluctant)
    fit = u["fit"] < fit_p
    save_p = .59 - .13 * devices - .06 * reluctant
    save_p += handoff * (.02 + .16 * devices)
    saved = fit and u["saved"] < save_p
    apply_p = .56 - .15 * unsure - .12 * assisted
    apply_p += conditions * .025 + followup * (.03 + .12 * unsure + .04 * assisted)
    applied = fit and u["applied"] < apply_p
    attendance_p = .71 - .07 * timing + followup * (.02 + .04 * (a["confirm"] == "준비물·장소"))
    attended = applied and u["attended"] < attendance_p
    return_p = .075 + .10 * saved + .07 * applied + .045 * attended + .105 * wants_next
    return_p += handoff * .065 * devices * saved + followup * .10 * wants_next * (saved or applied)
    return_p -= extra_prompt * .03
    returned = u["returned"] < return_p
    return {stage: int(value) for stage, value in zip(STAGES, (fit, saved, applied, attended, returned))}


def compare(persons, features=(1, 1, 1), extra_prompt=False):
    return [(p, behavior(p, (0, 0, 0)), behavior(p, features, extra_prompt)) for p in persons]


def delta(before, after, n):
    return {"baseline": before, "proposal": after, "delta": after - before, "pp": round(100 * (after - before) / n, 2)}


def stage_result(rows, key):
    return delta(sum(b[key] for _, b, _ in rows), sum(a[key] for _, _, a in rows), len(rows))


def summarize(rows, label):
    n = len(rows)
    stages = [{"id": key, "label": name, "definition": meaning, **stage_result(rows, key)}
              for key, (name, meaning) in STAGES.items()]
    segments = []
    for seg, name in SEGMENTS.items():
        members = [r for r in rows if r[0]["segment"] == seg]
        segments.append({"id": seg, "label": name, "n": len(members), **stage_result(members, "returned")})
    answers = []
    for question, (prompt, choices) in QUESTIONS.items():
        counts = Counter(p["answers"][question] for p, _, _ in rows)
        answers.append({"id": question, "prompt": prompt, "choices": [{"label": opt, "n": counts[opt]} for opt in choices]})
    conditionals = {}
    for idx, name in [(1, "baseline"), (2, "proposal")]:
        engaged = [r[idx] for r in rows if r[idx]["saved"] or r[idx]["applied"]]
        conditionals[name+"Eligible"] = len(engaged)
        conditionals[name] = sum(record["returned"] for record in engaged)
    return {"label": label, "n": n, "stages": stages, "segments": segments, "answers": answers,
            "ages": [{"label": age, "n": sum(p["age"] == age for p, _, _ in rows)} for age in AGE_LABELS],
            "returnDenom": conditionals}


def describe(flags):
    used = [label for key, (label, _) in STAGES.items() if flags[key]]
    return " · ".join(used) if used else "해당 단계에 도달하지 않음"


def examples(rows):
    out = []
    for seg in SEGMENTS:
        person, base, prop = next(r for r in rows if r[0]["segment"] == seg)
        out.append({"id": person["id"], "region": REGIONS[person["region"]], "age": person["age"],
                    "segment": SEGMENTS[seg], "answers": [{"question": QUESTIONS[k][0], "answer": v} for k, v in person["answers"].items()],
                    "baseline": describe(base), "proposal": describe(prop)})
    return out


def validate(rows, scopes):
    assert len(rows) == len({p["id"] for p, _, _ in rows}) == 1000
    assert age_quota("seoul") == [286, 257, 257] and age_quota("outside") == [72, 67, 61]
    for _, base, proposal in rows:
        for condition in (base, proposal):
            assert condition["attended"] <= condition["applied"] <= condition["fit"]
            assert condition["saved"] <= condition["fit"]
    for scope in scopes.values():
        assert sum(s["n"] for s in scope["segments"]) == scope["n"]
        assert all(sum(c["n"] for c in q["choices"]) == scope["n"] for q in scope["answers"])
    for i in range(len(STAGES)):
        for key in ("baseline", "proposal", "delta"):
            assert scopes["all"]["stages"][i][key] == sum(scopes[s]["stages"][i][key] for s in REGIONS)


def generate():
    people = participants()
    rows = compare(people)
    scopes = {"all": summarize(rows, "전체")}
    for reg, label in REGIONS.items():
        scopes[reg] = summarize([r for r in rows if r[0]["region"] == reg], label)
    validate(rows, scopes)
    seoul = [p for p in people if p["region"] == "seoul"]
    sensitivity = []
    for k, name, scale, burden in [("zero", "추가 효과 없음", 0, False), ("half", "효과 절반", .5, False),
                                  ("base", "기본 가정", 1, False), ("burden", "선호 입력 부담 추가", 1, True)]:
        pairs = compare(seoul, (scale, scale, scale), burden)
        sensitivity.append({"id": k, "label": name, "strength": scale, "n": len(seoul), **stage_result(pairs, "returned")})
    assert sensitivity[0]["delta"] == 0
    interventions = []
    for key, (title, setting) in FEATURES.items():
        pairs = compare(seoul, setting)
        interventions.append({"id": key, "label": title, "n": len(seoul),
                              **{k: stage_result(pairs, k) for k in ("fit", "applied", "returned")}})
    data = {
        "meta": {"n": 1000, "seoul": 800, "outside": 200, "seed": SEED, "date": "2026-12-05",
                 "method": "시온을 처음 살펴보는 한국인 50+ 외부 이용자를 가정한 규칙 기반 가상 인터뷰. 실제 모집·면담 0명. 한 인물에게 같은 난수를 배정해 두 화면 조건을 짝지어 비교했다.",
                 "scenarios": {"baseline": "시온 공개 화면의 비회원 탐색·관심 저장·원기관 신청 구조를 참고한 기준 모형",
                               "proposal": "후보 카드의 조건 안내, 저장·기기 이어보기, 신청 상태·다음 일정 안내를 추가한 가정"},
                 "csv": "downloads/lifeon-synthetic-interviews.csv",
                 "code": "https://github.com/holyjoekang/joyhouse/blob/main/scripts/simulate_lifeon_interviews.py"},
        "scopes": scopes, "questions": [{"id": k, "prompt": v[0]} for k, v in QUESTIONS.items()],
        "sensitivity": sensitivity, "interventions": interventions, "examples": examples(rows),
        "assumptions": [
            "서울 800명·서울 외 200명은 서울을 집중해서 살피기 위한 설계 비중이다. 전체 결과는 이 8대 2 혼합에만 해당한다.",
            "2026년 11월 주민등록 내국인 50+ 인구를 지역별 세 연령대로 나눈 뒤 최대잔여법으로 할당했다. 전국에서 서울을 뺀 값을 서울 외 연령 기준으로 썼다.",
            "방문 목적 사전 비중은 강좌 32%, 경력·사회참여 23%, 문화·체험 25%, 동행·소모임 20%로 가정했다. 응답은 목적에 따라 정한 확률표에서 단일선택으로 뽑았다.",
            "나이와 거주지는 표본 구성을 정하는 데만 사용했다. 나이가 많다는 이유로 디지털 도움이나 재방문 확률에 불이익을 주지 않았다. 두 지역의 행동 차이는 개인 조합과 난수의 차이다.",
            "기준 확률과 개선 폭은 설계 가정이다. 예를 들어 접수 확인이 필요한 인물은 신청 완료 확률에 0.15를 차감하고, 상태 안내를 추가하면 기본 0.03 외에 0.12를 더한다. 모형이 부여한 개선 방향이 결과에 반영된다.",
            "4주차(22~28일) 자발적 유효 재사용은 알림 링크 없이 돌아와 저장·일정 추가·신청 확인 중 하나를 하는 설정이다. 연속 4주 사용, 알림 열람, 실측 유지율과는 구분된다.",
            "효과 절반은 모든 추가 효과 계수를 반으로 줄인다. 선호 입력 부담 조건은 기본 개선안에 첫 선택 확률 0.07 감소(로그인을 보류하는 인물은 추가 0.16), 재사용 확률 0.03 감소를 적용한다.",
            "표시 비율의 분모는 선택한 집단의 전체 인원이다. 초기 저장·신청자 중 재사용한 비율은 조건부이며 두 시나리오에서 분모가 달라진다. 인물 사례는 목적별 첫 행을 뽑은 가상 응답으로 실제 이용자 인용이 아니다.",
            "모집·면담·운영 로그를 수집하지 않았다. 표본오차, 통계적 유의성, 전국 대표성 및 실제 서비스 효과를 추정하지 않는다.",
        ],
        "agents": [{"name": "현행 사이트 관찰", "role": "비회원 탐색·관심목록·외부 원기관 안내와 동행 일정을 확인했다."},
                   {"name": "통계·표본 설계", "role": "행정안전부 주민등록 월보의 지역별 연령 인구와 할당 수를 검산했다."},
                   {"name": "가상 응답·모형 검증", "role": "8문항 선택과 행동 상태를 고정 시드로 생성하고 분모·분기·민감도를 대조했다."}],
        "sources": [{"label": "행정안전부 연령별 인구현황", "url": SOURCE, "note": "2026년 11월 · 전국 및 서울 · 주민등록 내국인 · 10세 단위 · 계"},
                    {"label": "서울AI재단 2025년 서울시민 디지털역량실태조사", "url": "https://saif.or.kr/research-report/3042?curPage=1", "note": "인쇄 172쪽. 서울 55세 이상 집단의 디지털 문제 대응을 참고해 도움 요청 문항을 설계했다. 이 조사의 비율은 시온 행동 확률로 대입하지 않았다."},
                    {"label": "시온 검색", "url": "https://www.senioronline.co.kr/search", "note": "비회원 활동 탐색"},
                    {"label": "시온 관심목록", "url": "https://www.senioronline.co.kr/favorites", "note": "저장 및 기기 이동"},
                    {"label": "시온 강좌 상세", "url": "https://www.senioronline.co.kr/contents/regular/15668", "note": "원기관 신청 전환"},
                    {"label": "시온 동행 일정", "url": "https://www.senioronline.co.kr/community/groups/1/meetups/4", "note": "다음 약속"}],
    }
    json_path = ROOT / "content/lifeon-interview-results.json"
    with json_path.open("w", encoding="utf-8", newline="\n") as stream:
        json.dump(data, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    csv_path = ROOT / data["meta"]["csv"]
    with csv_path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["가상인물ID", "지역", "나이대"] + [v[0] for v in QUESTIONS.values()]
                        + [scenario + "_" + value[0] for scenario in ("기준", "개선") for value in STAGES.values()])
        for p, before, after in rows:
            writer.writerow([p["id"], REGIONS[p["region"]], p["age"], *p["answers"].values(), *before.values(), *after.values()])
    return data


if __name__ == "__main__":
    result = generate()
    for key, scope in result["scopes"].items():
        print(key, scope["n"], [(s["id"], s["baseline"], s["proposal"]) for s in scope["stages"]])
