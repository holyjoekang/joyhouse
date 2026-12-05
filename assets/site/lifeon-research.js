(() => {
  const panel = document.getElementById("researchView");
  const data = JSON.parse(document.getElementById("lifeon-research-data").textContent);

  function element(tag, value, className) {
    const node = document.createElement(tag);
    if (value) node.textContent = value;
    if (className) node.className = className;
    return node;
  }

  panel.querySelector("h1").textContent = data.title;
  panel.querySelector(".research-intro").textContent = data.summary;
  panel.querySelector("time").textContent = data.date.replaceAll("-", ".");
  panel.querySelector("time").dateTime = data.date;
  for (const button of panel.querySelectorAll("[data-research-jump]")) {
    button.addEventListener("click", () => {
      const section = document.getElementById(button.dataset.researchJump);
      section.focus({preventScroll: true});
      section.scrollIntoView({block: "start"});
    });
  }

  function link(label, url, className) {
    const anchor = element("a", label, className);
    anchor.href = url;
    return anchor;
  }

  const stories = panel.querySelector(".research-stories");
  for (const story of data.stories) {
    const art = story.art;
    const article = element("article", "", "research-story");
    const figure = element("figure");
    const image = element("img");
    image.alt = art.alt;
    image.width = art.width;
    image.height = art.height;
    image.loading = "lazy";
    image.decoding = "async";
    image.src = art.src;
    const caption = element("figcaption");
    caption.append(element("cite", "《" + art.title + "》"), " · " + art.artist + ", " + art.year,
      link(art.credit, art.url), element("p", story.reading, "research-reading"));
    figure.append(image, caption);

    const body = element("div", "", "research-story-text");
    body.append(element("blockquote", story.question));
    for (const [field, label] of [["evidence", "공개 화면에서 확인한 점"], ["example", "이용자 상황 예시"], ["proposal", "라이프온에 적용한다면"]]) {
      const paragraph = element("p");
      paragraph.append(element("strong", label), story[field]);
      body.append(paragraph);
    }
    body.append(link(story.sourceLabel, story.sourceUrl, "research-original"));
    article.append(element("h3", story.heading), figure, body);
    stories.append(article);
  }

  const metrics = panel.querySelector(".research-metrics");
  for (const [value, label] of data.metrics) {
    const item = element("div");
    item.append(element("dt", label), element("dd", value));
    metrics.append(item);
  }
  panel.querySelector(".research-caption").textContent = data.caption;

  const sections = panel.querySelector(".research-sections");
  data.sections.forEach((entry, index) => {
    const details = element("details");
    details.open = index === 0;
    const summary = element("summary", entry.title);
    const body = element("div", "", "research-section-body");
    body.append(element("p", entry.intro));
    const list = element("dl");
    for (const [label, description] of entry.items) {
      const item = element("div");
      item.append(element("dt", label), element("dd", description));
      list.append(item);
    }
    body.append(list);
    if (entry.sources) {
      const sources = element("div", "", "research-sources");
      for (const [label, url] of entry.sources) {
        const link = element("a", label);
        link.href = url;
        sources.append(link);
      }
      body.append(sources);
    }
    details.append(summary, body);
    sections.append(details);
  });
})();
