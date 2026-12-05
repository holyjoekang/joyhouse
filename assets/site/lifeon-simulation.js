(() => {
  const study = document.getElementById("simulationStudy");
  const payload = document.getElementById("lifeon-simulation-data");
  if (!study || !payload) return;
  const data = JSON.parse(payload.textContent);
  const { meta, scopes } = data;
  const formatter = new Intl.NumberFormat("ko-KR", { maximumFractionDigits: 2 });
  const format = value => formatter.format(value);
  const people = value => format(value) + "명";
  const rate = (value, total) => total ? value * 100 / total : 0;
  const percent = (value, total) => format(rate(value, total)) + "%";
  const point = value => (value > 0 ? "+" : "") + format(value) + "%p";
  let scope = scopes.seoul;

  function el(tag, value, className) {
    const item = document.createElement(tag);
    if (value !== null && value !== undefined) item.textContent = value;
    if (className) item.className = className;
    return item;
  }

  function anchor(label, url) {
    const item = el("a", label);
    item.href = url;
    return item;
  }

  function section(title) {
    const details = el("details", null, "ss-details");
    const body = el("div", null, "ss-detail-body");
    details.append(el("summary", title), body);
    study.append(details);
    return body;
  }

  function table(headers, caption) {
    const item = el("table", null, "ss-table");
    const head = el("thead");
    const row = el("tr");
    for (const header of headers) {
      const cell = el("th", header);
      cell.scope = "col";
      row.append(cell);
    }
    head.append(row);
    const body = el("tbody");
    item.append(el("caption", caption, "ss-sr"), head, body);
    return { item, body };
  }

  function addRow(body, title, values) {
    const row = el("tr");
    const first = el("th", title);
    first.scope = "row";
    row.append(first);
    for (const value of values) {
      const cell = el("td");
      cell.append(value);
      row.append(cell);
    }
    body.append(row);
    return row;
  }

  function bar(value, total, className) {
    const track = el("span", null, "ss-track");
    track.setAttribute("aria-hidden", "true");
    const fill = el("span", null, className);
    fill.style.width = Math.min(100, Math.max(0, rate(value, total))) + "%";
    track.append(fill);
    return track;
  }

  function outcome(value, total, className) {
    const box = el("div", null, "ss-outcome");
    box.append(el("strong", percent(value, total)), el("span", people(value)), bar(value, total, className));
    return box;
  }

  const header = el("header", null, "ss-head");
  const copy = el("div");
  const title = el("h2", "서울 50+의 선택과 재방문");
  title.id = "simulationStudyTitle";
  const label = el("p", "가상 인터뷰 시뮬레이션", "ss-kicker");
  copy.append(label, title, el("p", "같은 가상 이용자에게 현재 이용 흐름과 개선안을 각각 적용했습니다. 화면에 표시한 응답과 행동은 모형이 생성한 결과이며, 실제 사람에게 수집한 인터뷰나 이용 기록은 없습니다.", "ss-deck"));
  const total = el("div", null, "ss-total");
  total.append(el("span", "전체 가상 표본"), el("strong", people(meta.n)), el("span", "서울 " + people(scopes.seoul.n) + " · 서울 외 " + people(scopes.outside.n)));
  header.append(copy, total);
  study.append(header);

  const populationSource = data.sources.find(source => new URL(source.url).hostname === "jumin.mois.go.kr");
  const digitalSource = data.sources.find(source => new URL(source.url).hostname === "saif.or.kr");
  const main = el("div", null, "ss-main");
  const controls = el("fieldset", null, "ss-controls");
  controls.append(el("legend", "거주 지역 선택"));
  const choices = el("div", null, "ss-switch");
  for (const key of ["seoul", "outside", "all"]) {
    const choice = el("label");
    const input = el("input");
    input.type = "radio";
    input.name = "lifeon-simulation-region";
    input.value = key;
    input.checked = key === "seoul";
    input.addEventListener("change", () => {
      if (input.checked) renderScope(key);
    });
    choice.append(input, el("span", scopes[key].label));
    choices.append(choice);
  }
  controls.append(choices);
  const scopeLabel = el("p", null, "ss-active");
  scopeLabel.setAttribute("aria-live", "polite");
  scopeLabel.setAttribute("aria-atomic", "true");
  const flowTitle = el("h3", "이용 단계와 4주차 재방문");
  const stageArea = el("div");
  const returnSummary = el("p", null, "ss-reading");
  main.append(controls, flowTitle, scopeLabel, stageArea,
    returnSummary,
    el("p", "각 비율의 분모는 선택한 지역의 전체 가상 표본입니다. 관심 저장과 신청은 별도로 선택할 수 있습니다. 4주차 자발적 재방문은 참석과 별도로 집계합니다.", "ss-note"));
  study.append(main);

  const segments = section("연령 구성과 이용 유형별 재방문");
  const questions = section("인터뷰 문항별 응답 분포");
  const examples = section("가상 인물의 응답과 두 가지 이용 경로");
  const sensitivity = section("서울 표본의 기능별 효과 가정과 민감도");
  const methods = section("분석 방법 · 근거 자료 · 원자료 다운로드");
  const questionSelect = el("select");
  questionSelect.id = "simulationQuestion";
  const questionLabel = el("label", "질문 선택");
  questionLabel.htmlFor = questionSelect.id;
  const questionResults = el("div", null, "ss-answer-results");
  questions.append(questionLabel, questionSelect, questionResults);
  questionSelect.addEventListener("change", renderAnswers);

  function renderAnswers() {
    const question = scope.answers.find(item => item.id === questionSelect.value);
    questionResults.replaceChildren();
    if (!question) return;
    questionResults.append(el("p", question.prompt, "ss-subhead"),
      el("p", scope.label + " 가상 응답 " + people(scope.n) + " · 문항당 한 가지 선택", "ss-note"));
    const list = el("ul", null, "ss-distribution");
    for (const choice of question.choices) {
      const row = el("li");
      row.append(el("span", choice.label), el("strong", people(choice.n) + " · " + percent(choice.n, scope.n)), bar(choice.n, scope.n, "ss-fill-proposal"));
      list.append(row);
    }
    questionResults.append(list);
    if (digitalSource) {
      const reference = el("p", null, "ss-reference");
      reference.append("도움 요청 문항의 설계 참고 자료 · ", anchor(digitalSource.label, digitalSource.url));
      questionResults.append(reference);
    }
  }

  function renderExample(profile) {
    const box = el("div", null, "ss-profile");
    box.append(el("p", [profile.id, profile.region, profile.age, profile.segment].join(" · "), "ss-subhead"));
    const dl = el("dl", null, "ss-responses");
    for (const answer of profile.answers) {
      const entry = el("div");
      entry.append(el("dt", answer.question), el("dd", answer.answer));
      dl.append(entry);
    }
    const paths = el("div", null, "ss-paths");
    for (const [key, label] of [["baseline", "기준안 경로"], ["proposal", "개선안 경로"]]) {
      const path = el("div");
      path.append(el("strong", label), el("p", profile[key]));
      paths.append(path);
    }
    box.append(dl, paths);
    return box;
  }

  function renderScope(key) {
    scope = scopes[key];
    scopeLabel.textContent = scope.label + " 가상 프로필 " + people(scope.n) + " 기준";
    const stages = table(["이용 단계", "기준안", "개선안", "차이"], scopeLabel.textContent + "의 시나리오별 인원과 비율");
    for (const stage of scope.stages) {
      const row = addRow(stages.body, stage.label,
        [outcome(stage.baseline, scope.n, "ss-fill-base"), outcome(stage.proposal, scope.n, "ss-fill-proposal"), point(stage.pp)]);
      if (stage.id === "returned") row.classList.add("ss-return");
    }
    stageArea.replaceChildren(stages.item);
    const returned = scope.stages.find(stage => stage.id === "returned");
    returnSummary.replaceChildren(el("strong", "4주차 재방문 차이"), " 모형에서 " +
      people(returned.baseline) + " → " + people(returned.proposal) + " (" + point(returned.pp) + "). " + returned.definition + "입니다.");
    const ageList = el("ul", null, "ss-ages");
    for (const age of scope.ages) ageList.append(el("li", age.label + " · " + people(age.n)));
    const breakdown = table(["이용 유형", "표본", "기준안", "개선안", "차이"], "이용 유형별 4주차 자발적 재방문");
    for (const s of scope.segments) {
      addRow(breakdown.body, s.label, [people(s.n), percent(s.baseline, s.n), percent(s.proposal, s.n), point(s.pp)]);
    }
    segments.replaceChildren(el("p", scopeLabel.textContent, "ss-note"), ageList,
      el("h4", "이용 유형별 4주차 자발적 재방문"), breakdown.item,
      el("p", "각 행의 비율은 해당 유형의 가상 표본 수를 분모로 사용합니다.", "ss-note"));
    if (populationSource) {
      const reference = el("p", null, "ss-reference");
      reference.append("연령 구성의 근거 · ", anchor(populationSource.label, populationSource.url), " · " + populationSource.note);
      ageList.after(reference);
    }
    const first = scope.returnDenom;
    segments.append(el("h4", "첫 방문에 저장하거나 접수했던 사람만 보면"),
      el("p", "기준안은 " + people(first.baselineEligible) + " 중 " + people(first.baseline) +
        ", 개선안은 " + people(first.proposalEligible) + " 중 " + people(first.proposal) +
        "이 4주차에 다시 사용했습니다. 이 조건부 집계는 시나리오마다 출발 인원이 달라집니다."));
    const previousQuestion = questionSelect.value;
    questionSelect.replaceChildren();
    for (const question of scope.answers) {
      const option = el("option", question.prompt);
      option.value = question.id;
      questionSelect.append(option);
    }
    if (scope.answers.some(item => item.id === previousQuestion)) questionSelect.value = previousQuestion;
    renderAnswers();
    examples.replaceChildren(el("p", "선택한 지역에 속하는 가상 인물의 입력값과 모형상 행동 경로입니다.", "ss-note"));
    const matching = data.examples.filter(person => key === "all" || person.region === (key === "seoul" ? "서울" : "서울 외"));
    if (!matching.length) {
      examples.append(el("p", "이 지역에 공개한 가상 인물 예시는 없습니다."));
    } else {
      const picker = el("select");
      picker.id = "simulationProfile";
      const pickLabel = el("label", "가상 인물 선택");
      pickLabel.htmlFor = picker.id;
      matching.forEach((person, i) => {
        const option = el("option", [person.id, person.region, person.segment].join(" · "));
        option.value = i;
        picker.append(option);
      });
      const details = el("div");
      details.append(renderExample(matching[0]));
      picker.addEventListener("change", () => details.replaceChildren(renderExample(matching[Number(picker.value)])));
      examples.append(pickLabel, picker, details);
    }
  }

  const variants = table(["조건", "기준안", "개선안", "차이"], "서울 표본의 조건별 4주차 자발적 재방문");
  for (const variant of data.sensitivity) {
    addRow(variants.body, variant.label, [percent(variant.baseline, variant.n), percent(variant.proposal, variant.n), point(variant.pp)]);
  }
  const isolated = table(["개별 적용 기능", "후보 발견", "신청", "재사용"], "기능별 개선안을 단독으로 적용했을 때 기준안 대비 인원 차이");
  const signedPeople = count => (count > 0 ? "+" : "") + people(count);
  for (const change of data.interventions) {
    addRow(isolated.body, change.label, [signedPeople(change.fit.delta), signedPeople(change.applied.delta), signedPeople(change.returned.delta)]);
  }
  const leading = data.interventions.reduce((best, item) => item.returned.delta > best.returned.delta ? item : best);
  const experiment = el("div", null, "ss-experiment");
  experiment.append(el("strong", "현장에서 먼저 시험할 기능"),
    el("p", "현재 모형에서 ‘" + leading.label + "’의 4주차 재사용 차이가 가장 큽니다(" + signedPeople(leading.returned.delta) +
        "). 이 순위는 기능마다 부여한 효과 가정에 따라 달라집니다."),
    el("p", "외부 신청처에서 돌아왔을 때 접수 확인 전인 사람에게는 ‘접수 이어가기’, 신청이 확정된 사람에게는 준비물과 다음 날짜를 보여주는 실험을 제안합니다. 4주차 자발적 재사용과 잘못 보낸 안내 건수를 함께 측정합니다."));
  sensitivity.append(el("p", "이 비교는 거주 지역 선택에 관계없이 서울의 동일한 가상 표본 " + people(scopes.seoul.n) + "을 사용합니다.", "ss-note"),
    el("h4", "기능을 하나씩 적용할 때"), el("p", "각 행은 한 가지 기능만 켠 뒤 기준안과 비교한 인원 차이입니다. 여러 기능을 함께 적용한 결과는 위의 개선안에서 확인할 수 있습니다.", "ss-note"), isolated.item, experiment,
    el("h4", "가정이 달라질 때의 4주차 자발적 재방문"), variants.item);

  methods.append(el("p", meta.method));
  const rules = el("dl", null, "ss-responses");
  for (const [id, label] of [["baseline", "기준안 설정"], ["proposal", "개선안 설정"]]) {
    const row = el("div");
    row.append(el("dt", label), el("dd", meta.scenarios[id]));
    rules.append(row);
  }
  methods.append(rules, el("h4", "행동 지표의 정의"));
  const definitions = el("dl", null, "ss-definitions");
  for (const s of scopes.all.stages) {
    const entry = el("div");
    entry.append(el("dt", s.label), el("dd", s.definition));
    definitions.append(entry);
  }
  methods.append(definitions, el("h4", "모형 가정"));
  const assumptions = el("ul", null, "ss-bullets");
  for (const assumption of data.assumptions) assumptions.append(el("li", assumption));
  methods.append(assumptions);
  if (data.agents.length) {
    methods.append(el("h4", "에이전트의 역할"));
    const roles = el("dl", null, "ss-definitions");
    for (const agent of data.agents) {
      const entry = el("div");
      entry.append(el("dt", agent.name), el("dd", agent.role));
      roles.append(entry);
    }
    methods.append(roles);
  }
  if (data.sources.length) {
    methods.append(el("h4", "참조한 통계와 서비스 자료"));
    const refs = el("ul", null, "ss-sources");
    for (const source of data.sources) {
      const item = el("li");
      item.append(anchor(source.label, source.url));
      if (source.note) item.append(el("p", source.note));
      refs.append(item);
    }
    methods.append(refs);
  }
  methods.append(el("p", "재현용 난수 시드 " + String(meta.seed), "ss-note"));
  const download = anchor("가상 인터뷰 " + people(meta.n) + " 응답표 받기 (CSV)", meta.csv);
  download.download = "";
  download.className = "ss-download";
  methods.append(download);
  if (meta.code) {
    const code = anchor("모형 재현 코드 (Python)", meta.code);
    code.className = "ss-code";
    methods.append(code);
  }
  renderScope("seoul");
})();
