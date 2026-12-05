(() => {
  const study = document.getElementById("interviewStudy");
  const source = document.getElementById("lifeon-interview-data");
  if (!study || !source) return;
  const data = JSON.parse(source.textContent);

  function node(tag, text, className) {
    const item = document.createElement(tag);
    if (text !== undefined && text !== null) item.textContent = text;
    if (className) item.className = className;
    return item;
  }

  function link(label, url) {
    const anchor = node("a", label);
    anchor.href = url;
    return anchor;
  }

  function makeFigure(art) {
    const figure = node("figure", null, "is-figure");
    const image = node("img");
    image.loading = "lazy";
    image.decoding = "async";
    image.alt = art.alt;
    if (art.width && art.height) {
      image.width = art.width;
      image.height = art.height;
    }
    image.src = art.src;
    figure.append(image);
    if (art.caption) figure.append(node("figcaption", art.caption));
    return figure;
  }

  const head = node("header", null, "is-head");
  const time = node("time", data.date, "is-date");
  time.dateTime = data.date;
  const title = node("h2", data.title);
  title.id = "interviewStudyTitle";
  head.append(time, title, node("p", data.intro, "is-intro"));
  if (data.scope) head.append(node("p", data.scope, "is-scope"));
  study.append(head);

  if (data.coverage.length) {
    const coverage = node("dl", null, "is-coverage");
    coverage.setAttribute("aria-label", "분석 범위");
    for (const metric of data.coverage) {
      const group = node("div");
      const value = node("dd");
      value.append(node("strong", metric.value));
      if (metric.note) value.append(node("span", metric.note));
      group.append(node("dt", metric.label), value);
      coverage.append(group);
    }
    study.append(coverage);
  }

  const explorer = node("section", null, "is-explorer");
  const explorerTitle = node("h3", "이용 경로별 분석");
  explorerTitle.id = "interviewExplorerTitle";
  explorer.setAttribute("aria-labelledby", explorerTitle.id);
  const tabList = node("div", null, "is-tabs");
  tabList.setAttribute("role", "tablist");
  tabList.setAttribute("aria-labelledby", explorerTitle.id);
  const tabs = [];
  const panels = [];

  function activate(index, moveFocus = false) {
    tabs.forEach((tab, idx) => {
      const active = idx === index;
      tab.setAttribute("aria-selected", String(active));
      tab.tabIndex = active ? 0 : -1;
      panels[idx].hidden = !active;
    });
    if (moveFocus) tabs[index].focus();
  }

  data.journeys.forEach((journey, index) => {
    const tab = node("button", journey.label);
    tab.type = "button";
    tab.id = "interviewTab-" + journey.id;
    tab.setAttribute("role", "tab");
    tab.addEventListener("click", () => activate(index));
    tab.addEventListener("keydown", event => {
      const last = tabs.length - 1;
      const destination = {
        ArrowLeft: index === 0 ? last : index - 1,
        ArrowRight: index === last ? 0 : index + 1,
        Home: 0,
        End: last
      }[event.key];
      if (destination !== undefined) {
        event.preventDefault();
        activate(destination, true);
      }
    });
    const panel = node("article", null, "is-panel");
    panel.id = "interviewPanel-" + journey.id;
    panel.setAttribute("role", "tabpanel");
    panel.setAttribute("aria-labelledby", tab.id);
    panel.tabIndex = 0;
    tab.setAttribute("aria-controls", panel.id);
    panel.append(node("h4", journey.question, "is-question"));
    const body = node("div", null, "is-body");
    const analysis = node("dl", null, "is-analysis");
    for (const [field, label] of [["observed", "공개 화면에서 확인한 점"], ["interpretation", "이용자 관점의 해석"], ["verify", "이용자에게 확인할 점"]]) {
      const group = node("div", null, "is-" + field);
      group.append(node("dt", label), node("dd", journey[field]));
      analysis.append(group);
    }
    body.append(analysis);
    if (journey.image) {
      body.classList.add("is-with-figure");
      body.append(makeFigure(journey.image));
    }
    panel.append(body);
    if (journey.sources.length) {
      const sources = node("ul", null, "is-links");
      sources.setAttribute("aria-label", "근거 자료");
      for (const evidence of journey.sources) {
        const item = node("li");
        item.append(link(evidence.label, evidence.url));
        sources.append(item);
      }
      panel.append(sources);
    }
    tabs.push(tab);
    panels.push(panel);
    tabList.append(tab);
  });
  explorer.append(explorerTitle, tabList, ...panels);
  if (tabs.length) activate(0);
  study.append(explorer);

  const notes = node("div", null, "is-notes");
  if (data.review.length) {
    const details = node("details");
    details.append(node("summary", "분석에 참여한 에이전트와 검토 항목"));
    const roles = node("dl");
    for (const reviewer of data.review) {
      const group = node("div");
      group.append(node("dt", reviewer.role), node("dd", reviewer.task));
      roles.append(group);
    }
    details.append(roles);
    notes.append(details);
  }
  if (data.sourceStatus) {
    const status = node("aside", null, "is-source-status");
    status.append(node("strong", data.sourceStatus.title), node("p", data.sourceStatus.body));
    if (data.sourceStatus.sourceLabel && data.sourceStatus.sourceUrl) {
      status.append(link(data.sourceStatus.sourceLabel, data.sourceStatus.sourceUrl));
    }
    notes.append(status);
  }
  study.append(notes);
})();
