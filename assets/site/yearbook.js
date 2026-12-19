import {escapeHTML as esc, safeHref} from "./living-lab-core.js";

const root = document.getElementById("yb-content");
const number = i => String(i + 1).padStart(2, "0");
const link = (url, label) => `<a href="${esc(safeHref(url))}">${esc(label)} →</a>`;
const header = (no, label, title) => `<header><small>${no} &nbsp; / &nbsp; ${label}</small><h2>${title}</h2></header>`;

function render(data) {
  root.innerHTML = `
    <section id="memory" class="yb-section">
      ${header("01", "2026. 04", "생강차 한 잔이 있던 자리")}
      <div>${data.letter.map(p => `<p>${esc(p)}</p>`).join("")}
      <div class="yb-links">${link("travel-2026.html", "여섯 번의 여행")}${link("legacy.html","자녀에게 쓰는 편지")}</div></div>
    </section>
    <section id="posts" class="yb-section">
      ${header("02", "2026. 12", "블로그에서 작업실로")}
      <div>${data.posts.map(([date,title,summary,id]) => `
        <a class="yb-post" href="https://blog.naver.com/joekang/${esc(id)}" target="_blank" rel="noopener noreferrer">
          <time datetime="2026-${esc(date.replace(".","-"))}">${esc(date)}</time>
          <div><h3>${esc(title)}</h3><p>${esc(summary)}</p></div><b aria-label="새 창">↗</b></a>`).join("")}
        <div class="yb-links">${link("blog.html","최신 글 더 보기")}${link("making.html","Joyhouse 제작기")}</div></div>
    </section>
    <section id="keep" class="yb-section">
      ${header("03", "KEEP121", "새해를 준비하는 여섯 가지 방법")}
      <div><p>기록을 모으고, 내 생활을 돌아보고, 일의 다음 단계를 생각할 때 써 볼 수 있는 Keep121 서비스입니다. 이름을 누르면 해당 서비스가 새 창에서 열립니다.</p>
        <div class="yb-tools">${data.services.map(([name,title,text,url]) => `
          <a href="${esc(safeHref(url))}" target="_blank" rel="noopener noreferrer"><strong>${esc(name)} ↗</strong>
          <h3>${esc(title)}</h3><p>${esc(text)}</p></a>`).join("")}</div>
        <div class="yb-links">${link("ideas.html#keep121","Keep121 서비스와 실험")}</div>
        <small>공개 페이지 확인일 · 2026. 12. 19.</small></div>
    </section>
    <section id="plan" class="yb-section">
      ${header("04", "2027 · 준비 중", "경험을 건네는 첫 수업")}
      <div><h3 class="yb-quote">${esc(data.question)}</h3><p>${esc(data.experiment)}</p>
      <p>새해에는 이 판단을 작은 수업으로 옮겨 보려 합니다. 아래는 시범 운영 계획이며 결과는 아직 측정하지 않았습니다.</p>
      <ol>${data.steps.map(([title,text],i)=>`<li><span>${number(i)}</span><div><h3>${esc(title)}</h3><p>${esc(text)}</p></div></li>`).join("")}</ol>
      <div class="yb-links">${link("experiment.html?id=export-reply","검증 기준 보기")}${link("global-sales-book.html","AI 플러스 해외영업")}</div></div>
    </section>
    <section id="note" class="yb-section">
      ${header("05", "2027. 01", "새해의 나에게")}
      <div><p>올해의 장면 하나와 새해에 지키고 싶은 약속 하나를 적어 보세요.</p>
      <form autocomplete="off">${data.prompts.map(([label,hint])=>`<label>${esc(label)}
        <textarea rows="3" placeholder="${esc(hint)}" maxlength="600" required></textarea></label>`).join("")}
      <p>내용은 서버에 보내지 않습니다. 페이지를 떠나기 전에 파일로 보관하세요.</p>
      <button type="submit">내 편지 내려받기 (.txt) ↓</button><p role="status"></p></form></div>
    </section>
    <nav class="yb-links yb-return" aria-label="이어서 보기">
      ${link("index.html#themes","특집 모아보기")}${link("journal.html","서재와 글")}${link("vision.html","세 번째 30년")}</nav>`;

  const form = root.querySelector("form");
  const status = form.querySelector("[role=status]");
  form.addEventListener("input", e => {
    e.target.setCustomValidity(e.target.value.trim() ? "" : "편지 내용을 적어 주세요.");
    status.textContent = "";
  });
  form.addEventListener("submit", event => {
    event.preventDefault();
    const parts = Array.from(form.querySelectorAll("textarea"), (area,i) =>
      data.prompts[i][0] + "\r\n" + area.value.trim());
    const file = new Blob(["\ufeff새해의 나에게\r\n\r\n",parts.join("\r\n\r\n")],{type:"text/plain;charset=utf-8"});
    const a = document.createElement("a");
    a.download = "Joyhouse-2027.txt";
    a.href = URL.createObjectURL(file);
    a.click();
    setTimeout(()=>URL.revokeObjectURL(a.href),30000);
    status.textContent = "브라우저의 다운로드 목록에서 편지를 확인하세요.";
  });
  const target = document.getElementById(location.hash.slice(1));
  if (root.contains(target)) target.scrollIntoView({behavior:"instant"});
}

async function start() {
  try {
    const response = await fetch("content/yearbook.json", {cache:"no-cache"});
    if (!response.ok) throw Error();
    render(await response.json());
  } catch {
    root.innerHTML = '<div class="yb-fallback"><p role="alert">특집 본문을 불러오지 못했습니다.</p><button>다시 시도</button> <a href="journal.html">서재와 글로 돌아가기</a></div>';
    root.querySelector("button").onclick = start;
  }
}
start();
