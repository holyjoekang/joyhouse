import {escapeHTML} from "./living-lab-core.js";

export function comparisonSheet(lesson) {
  const prompt = lesson.steps[lesson.comparisonStep ?? 0].prompt.replace(/\s*\[[^\n]+\]\s*$/, "").trim();
  const modelAnswer = name => `<label>${name} 답변<textarea name="${name}" rows="5" required></textarea></label>`;
  return `<section class="comparison-sheet" id="compare">
    <h2>ChatGPT · Claude 비교 노트</h2>
    <p>두 도구에 같은 요청을 보내고 답변을 붙여 넣으세요. 근거를 확인한 뒤 채택할 부분과 이유를 적으면 수업 기록을 내려받을 수 있습니다.</p>
    <form class="sheet-form">
      <label>두 도구에 보낼 요청문과 예제<textarea name="prompt" rows="5" required>${escapeHTML(prompt)}\n\n${escapeHTML(lesson.sample)}</textarea></label>
      <button type="button" class="sheet-copy">요청문과 예제 복사</button>
      <div class="sheet-answers">${modelAnswer("ChatGPT")}${modelAnswer("Claude")}</div>
      <label>내 판단<textarea name="judgment" rows="3" required placeholder="어느 답의 어떤 부분을 채택할까요? 원문 또는 실행 결과로 확인한 근거를 적어 보세요."></textarea></label>
      <p class="sheet-disclosure">작성 내용은 이 화면에만 있습니다. 페이지를 떠나기 전에 파일로 저장하세요.</p>
      <button class="lab-button" type="submit">비교 노트 내려받기</button>
      <p class="sheet-status" role="status"></p>
    </form></section>`;
}

export function bindComparison(lesson, host) {
  const form = host.querySelector(".sheet-form");
  const status = form.querySelector(".sheet-status");
  const prompt = form.elements.namedItem("prompt");
  form.querySelector(".sheet-copy").addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(prompt.value);
      status.textContent = "요청문과 예제를 복사했습니다.";
    } catch {
      prompt.focus();
      prompt.select();
      status.textContent = "요청문과 예제를 선택했습니다. 복사해서 사용하세요.";
    }
  });
  form.addEventListener("submit", event => {
    event.preventDefault();
    const values = new FormData(form);
    const fields = [["prompt", "공통 요청과 예제"], ["ChatGPT", "ChatGPT 답변"], ["Claude", "Claude 답변"], ["judgment", "내 판단과 근거"]];
    for (const [key] of fields) {
      if (!String(values.get(key)).trim()) {
        form.elements.namedItem(key).focus();
        status.textContent = "빈 항목을 채워 주세요.";
        return;
      }
    }
    const notes = [lesson.title + " — 비교 노트", ...fields.map(([key, title]) => title + "\n" + String(values.get(key)).trim())];
    const file = new Blob(["\uFEFF" + notes.join("\n\n") + "\n"], {type: "text/plain;charset=utf-8"});
    const url = URL.createObjectURL(file);
    const download = document.createElement("a");
    download.href = url;
    download.download = "joyhouse-" + lesson.id + "-comparison.txt";
    form.append(download);
    download.click();
    download.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1500);
    status.textContent = "비교 노트 파일을 만들었습니다.";
  });
}
