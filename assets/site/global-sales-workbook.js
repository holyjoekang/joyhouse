// Hands-on workbook renderer for the global sales book. Generated copy: assets/site/global-sales-workbook.js
// Source: scripts/assets/global-sales-workbook.js · Data: content/global-sales-workbook.json (scripts/build_global_sales_workbook.py)
// No external calls; nothing typed here leaves the browser.
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const COL = {s1:'#2f6db0', s2:'#c08a2e', s3:'#3f9a7a', mute:'#c3ccd7', neg:'#b04050', ink:'#14213d', grid:'#e3e8ef', sub:'#5b6676'};
const SER = [COL.s1, COL.s2, COL.s3];
const tagColor = t => ({hl:COL.s2, neg:COL.neg, mute:COL.mute, ok:COL.s3})[t] || COL.s1;
const num = (n, d = 1) => Number(n).toLocaleString('ko-KR', {maximumFractionDigits: d});
const NUMERIC = /^[-+−]?[$₩]?\s?[\d,.]+\s?(%|%p|점|대|시간|일|개월|곳|건|만|천|k|USD|위)?$/;
const pre = (id, v, hidden) => `<pre class="wb-pre" id="${id}" tabindex="0"${hidden ? ' hidden' : ''}>${esc(v)}</pre>`;
const tools = (id, label, save) => `<div class="wb-tools"><button type="button" class="gs-btn small" data-wb-copy="${id}">${esc(label)} 복사</button>${save ? `<button type="button" class="gs-btn small ghost" data-wb-save="${id}">MD 저장</button>` : ''}<span role="status" aria-live="polite"></span></div>`;
const sec = (id, eyebrow, title, body) => `<section id="${id}" class="gs-section wb-section"><p class="gs-eyebrow">${esc(eyebrow)}</p><h2>${esc(title)}</h2>${body}</section>`;
const SAMPLE = {company:'케이정보기술', product:'디지털도어락', team:'1명'};
export const sampleFill = (text, ch) => text.replace(/\{(company|product|market|team)\}/g, (_, k) => k === 'market' ? (ch.id === 'ch01' ? '인도' : '중국') : SAMPLE[k]);

export async function loadWorkbook() { try { const r = await fetch('content/global-sales-workbook.json', {cache:'no-cache'}); return r.ok ? await r.json() : null; } catch { return null; } }

/* ---------- charts and shapes ---------- */
const dataTable = (cols, rows) => `<details class="wb-datatable"><summary>표로 보기</summary><div class="gs-table" tabindex="0"><table><thead><tr>${cols.map(c => `<th scope="col">${esc(c)}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map((c, i) => i ? `<td>${esc(c)}</td>` : `<th scope="row">${esc(c)}</th>`).join('')}</tr>`).join('')}</tbody></table></div></details>`;
const legend = names => `<ul class="wb-legend">${names.map((n, i) => `<li><i style="background:${SER[i]}"></i>${esc(n)}</li>`).join('')}</ul>`;

function hbar(v) {
  const max = v.max || Math.max(...v.items.map(x => Math.abs(x[1])));
  return `<div class="wb-hbar">${v.items.map(([l, x, tag, note]) => `<div class="wb-hrow" title="${esc(l)}: ${esc(num(x))}${esc(v.unit || '')}"><span>${esc(l)}</span><div class="wb-htrack"><i style="width:${Math.max(1.5, Math.abs(x) / max * 100)}%;background:${tagColor(tag)}"></i></div><b>${esc(num(x))}${esc(v.unit || '')}</b>${note ? `<small>${esc(note)}</small>` : ''}</div>`).join('')}${v.ref ? `<p class="wb-ref">기준선: ${esc(v.ref)}</p>` : ''}</div>`;
}
function stack(v) {
  return `${legend(v.segs)}<div class="wb-stack">${v.rows.map(([l, vals]) => { const t = vals.reduce((a, b) => a + b, 0); return `<div class="wb-srow"><span>${esc(l)}</span><div class="wb-strack">${vals.map((x, i) => `<i style="width:${x / t * 100}%;background:${SER[i]}" title="${esc(v.segs[i])} ${esc(num(x))}${esc(v.unit)}">${x / t > .12 ? `${esc(num(x))}${esc(v.unit)}` : ''}</i>`).join('')}</div></div>`; }).join('')}</div>`;
}
function scaleY(vals, h, pad) { let lo = Math.min(0, ...vals), hi = Math.max(...vals); if (lo === hi) hi = lo + 1; const r = hi - lo; lo -= r * .05; hi += r * .08; return {y: x => pad + (hi - x) / (hi - lo) * (h - pad * 2), lo, hi}; }
function niceTicks(lo, hi, n = 4) { const step = Math.pow(10, Math.floor(Math.log10((hi - lo) / n))); const cands = [1, 2, 2.5, 5, 10].map(m => m * step); const s = cands.find(c => (hi - lo) / c <= n) || cands.at(-1); const out = []; for (let t = Math.ceil(lo / s) * s; t <= hi; t += s) out.push(+t.toFixed(6)); return out; }
function line(v) {
  const W = 660, H = 300, L = 64, R = 150, all = v.series.flatMap(s => s[1]), sc = scaleY(all, H, 26), n = v.x.length;
  const X = i => L + i * (W - L - R) / (n - 1);
  const ticks = niceTicks(sc.lo, sc.hi);
  let g = ticks.map(t => `<line x1="${L}" x2="${W - R}" y1="${sc.y(t)}" y2="${sc.y(t)}" stroke="${t === 0 ? '#9aa6b5' : COL.grid}" stroke-width="${t === 0 ? 1.5 : 1}"/><text x="${L - 8}" y="${sc.y(t) + 4}" text-anchor="end" class="ax">${esc(num(t, 0))}</text>`).join('');
  const step = Math.ceil(n / 8), sparse = v.x.some(x => !x);
  g += v.x.map((x, i) => (sparse ? x : i % step === 0 || i === n - 1) ? `<text x="${X(i)}" y="${H - 4}" text-anchor="middle" class="ax">${esc(x)}</text>` : '').join('');
  v.series.forEach(([name, vals], si) => {
    g += `<polyline fill="none" stroke="${SER[si]}" stroke-width="2.5" stroke-linejoin="round" points="${vals.map((y, i) => `${X(i)},${sc.y(y)}`).join(' ')}"/>`;
    g += vals.map((y, i) => `<circle cx="${X(i)}" cy="${sc.y(y)}" r="${n > 14 ? 0 : 4}" fill="${SER[si]}" stroke="#fff" stroke-width="2"/><circle cx="${X(i)}" cy="${sc.y(y)}" r="10" fill="transparent"><title>${esc(name)} · ${esc(v.x[i])}: ${esc(num(y))}${esc(v.unit || '')}</title></circle>`).join('');
  });
  const ends = v.series.map(([name, vals]) => ({name, val: vals.at(-1), y: sc.y(vals.at(-1))})).sort((a, b) => a.y - b.y);
  ends.forEach((e, i) => { if (i && e.y - ends[i - 1].y < 17) e.y = ends[i - 1].y + 17; });
  g += ends.map(e => `<text x="${X(n - 1) + 10}" y="${e.y + 4}" class="lb" fill="${COL.ink}">${esc(e.name.length > 9 ? e.name.slice(0, 9) + '…' : e.name)} ${esc(num(e.val, 0))}</text>`).join('');
  (v.marks || []).forEach(([i, label]) => { g += `<line x1="${X(i)}" x2="${X(i)}" y1="20" y2="${H - 26}" stroke="${COL.s2}" stroke-dasharray="4 4"/><text x="${X(i) + 6}" y="30" class="lb" fill="${COL.ink}">${esc(label)}</text>`; });
  return `${legend(v.series.map(s => s[0]))}<div class="wb-svg"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(v.title)}">${g}</svg></div>${dataTable([v.xLabel || '구간', ...v.series.map(s => s[0])], v.x.map((x, i) => [x, ...v.series.map(s => num(s[1][i]) + (v.unit || ''))]))}`;
}
function slope(v) {
  const W = 640, n = v.items.length, H = 70 + n * 64, Y = r => 50 + (r - 1) * 64, L = 200, R = 440;
  let g = `<text x="${L}" y="22" text-anchor="middle" class="lb b">${esc(v.left)}</text><text x="${R}" y="22" text-anchor="middle" class="lb b">${esc(v.right)}</text>`;
  v.items.forEach(([name, a, b, la, lb, tag]) => { const c = tagColor(tag);
    g += `<line x1="${L}" y1="${Y(a)}" x2="${R}" y2="${Y(b)}" stroke="${c}" stroke-width="3"/><circle cx="${L}" cy="${Y(a)}" r="7" fill="${c}" stroke="#fff" stroke-width="2"/><circle cx="${R}" cy="${Y(b)}" r="7" fill="${c}" stroke="#fff" stroke-width="2"/>`;
    g += `<text x="${L - 14}" y="${Y(a) + 5}" text-anchor="end" class="lb">${a}위 ${esc(name)} · ${esc(la)}</text><text x="${R + 14}" y="${Y(b) + 5}" class="lb">${b}위 ${esc(name)} · ${esc(lb)}</text>`; });
  return `<div class="wb-svg"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(v.title)}">${g}</svg></div>${dataTable(['파트너', v.left, v.right], v.items.map(([n, a, b, la, lb]) => [n, `${a}위 (${la})`, `${b}위 (${lb})`]))}`;
}
function waterfall(v) {
  const W = 640, H = 300, L = 20, T = 30, B = 62, n = v.steps.length + 2, bw = (W - L * 2) / n;
  let run = v.start[1]; const bars = [[v.start[0], 0, run, 'base']];
  v.steps.forEach(([l, d]) => { bars.push([l, run, run + d, d < 0 ? 'neg' : 'ok']); run += d; });
  bars.push([v.end, 0, run, 'end']);
  const hi = Math.max(...bars.map(b => Math.max(b[1], b[2]))), y = x => T + (hi - x) / hi * (H - T - B);
  const g = bars.map(([l, a, b, k], i) => { const x = L + i * bw + 6, top = y(Math.max(a, b)), h = Math.max(2, Math.abs(y(a) - y(b))), c = k === 'neg' ? COL.neg : k === 'ok' ? COL.s3 : k === 'end' ? COL.s2 : COL.s1, val = k === 'base' || k === 'end' ? b : b - a;
    return `<rect x="${x}" y="${top}" width="${bw - 12}" height="${h}" rx="3" fill="${c}"><title>${esc(l)}: ${esc(num(val, 2))}${esc(v.unit)}</title></rect><text x="${x + (bw - 12) / 2}" y="${top - 7}" text-anchor="middle" class="lb b">${val > 0 && k !== 'base' && k !== 'end' ? '+' : ''}${esc(num(val, 2))}</text><text x="${x + (bw - 12) / 2}" y="${H - B + 20}" text-anchor="middle" class="ax">${esc(l).split('|').map((p, j) => `<tspan x="${x + (bw - 12) / 2}" dy="${j ? 15 : 0}">${p}</tspan>`).join('')}</text>`; }).join('');
  return `<div class="wb-svg"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(v.title)}"><line x1="${L}" x2="${W - L}" y1="${y(0)}" y2="${y(0)}" stroke="#9aa6b5"/>${g}</svg></div>${dataTable(['항목', '금액'], bars.map(([l, a, b, k]) => [l.replace(/\|/g, ' '), num(k === 'base' || k === 'end' ? b : b - a, 2) + v.unit]))}`;
}
function rings(v) {
  const W = 640, H = 330, cx = 165, cy = 165, rs = [150, 104, 58];
  let g = v.rings.map(([n], i) => `<circle cx="${cx}" cy="${cy}" r="${rs[i]}" fill="${['#e9eef5', '#d7e2ef', COL.s1][i]}" stroke="#fff" stroke-width="3"/>`).join('');
  g += v.rings.map(([n], i) => `<text x="${cx}" y="${i === 2 ? cy + 6 : cy - rs[i] + 28}" text-anchor="middle" class="lb b" fill="${i === 2 ? '#fff' : COL.ink}">${esc(n)}</text>`).join('');
  g += v.rings.map(([n, items, threat], i) => `<g transform="translate(345 ${40 + i * 100})"><rect width="8" height="70" rx="3" fill="${threat ? COL.s2 : ['#c9d6e6', '#9fb6d2', COL.s1][i]}"/><text x="20" y="16" class="lb b">${esc(n)}${threat ? ' · 가장 위협' : ''}</text>${items.map((t, j) => `<text x="20" y="${40 + j * 20}" class="ax">${esc(t)}</text>`).join('')}</g>`).join('');
  return `<div class="wb-svg"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(v.title)}">${g}</svg></div>`;
}
function matrix(v) {
  const W = 640, H = 380, L = 70, T = 20, S = 300, X = x => L + x / 100 * S * 1.6, Y = y => T + (100 - y) / 100 * S;
  let g = `<rect x="${L}" y="${T}" width="${S * 1.6}" height="${S}" fill="#f6f8fb" stroke="${COL.grid}"/><rect x="${X(50)}" y="${T}" width="${S * .8}" height="${S / 2}" fill="#e8f0e9"/><line x1="${X(50)}" x2="${X(50)}" y1="${T}" y2="${T + S}" stroke="${COL.grid}"/><line x1="${L}" x2="${L + S * 1.6}" y1="${Y(50)}" y2="${Y(50)}" stroke="${COL.grid}"/>`;
  g += `<text x="${X(100) - 8}" y="${T + 22}" text-anchor="end" class="ax b">${esc(v.q)}</text><text x="${L + S * .8}" y="${H - 22}" text-anchor="middle" class="ax">${esc(v.x)} →</text><text x="${L - 14}" y="${T + S / 2}" text-anchor="middle" class="ax" transform="rotate(-90 ${L - 14} ${T + S / 2})">${esc(v.y)} →</text>`;
  g += v.points.map(([l, x, y, tag, r]) => `<circle cx="${X(x)}" cy="${Y(y)}" r="${r || 11}" fill="${tagColor(tag)}" fill-opacity=".9" stroke="#fff" stroke-width="2"><title>${esc(l)} · ${esc(v.x)} ${x} / ${esc(v.y)} ${y}</title></circle><text x="${X(x) + (r || 11) + 6}" y="${Y(y) + 5}" class="lb">${esc(l)}</text>`).join('');
  return `<div class="wb-svg"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(v.title)}">${g}</svg></div>${dataTable(['항목', v.x, v.y], v.points.map(p => [p[0], p[1], p[2]]))}`;
}
function heat(v) {
  const cell = x => { if (typeof x === 'number') { const a = Math.max(.08, Math.min(1, x / (v.max || 100))); return `<td class="num" style="background:rgba(47,109,176,${(a * .75).toFixed(2)});color:${a > .6 ? '#fff' : COL.ink}">${esc(num(x))}</td>`; }
    const m = {'●':['wb-ok','충족'], '▲':['wb-mid','부분'], '✕':['wb-no','미충족'], '상':['wb-no','상'], '중':['wb-mid','중'], '하':['wb-ok','하']}[x]; return m ? `<td class="${m[0]}"><span aria-hidden="true">${esc(x)}</span> ${esc(m[1])}</td>` : `<td>${esc(x)}</td>`; };
  return `<div class="gs-table wb-heat" tabindex="0"><table><thead><tr>${v.cols.map(c => `<th scope="col">${esc(c)}</th>`).join('')}</tr></thead><tbody>${v.rows.map(([l, ...xs]) => `<tr><th scope="row">${esc(l)}</th>${xs.map(cell).join('')}</tr>`).join('')}</tbody></table></div>`;
}
const flow = v => `<ol class="wb-flow">${v.steps.map(([t, d], i) => `<li><small>${String(i + 1).padStart(2, '0')}</small><strong>${esc(t)}</strong>${d ? `<span>${esc(d)}</span>` : ''}</li>`).join('')}</ol>`;
const converge = v => `<div class="wb-conv"><ul>${v.leaves.map(([t, d]) => `<li><strong>${esc(t)}</strong><span>${esc(d)}</span></li>`).join('')}</ul><div class="wb-conv-arrow" aria-hidden="true"></div><div class="wb-conv-root"><small>${esc(v.rootLabel || '공통 뿌리')}</small><strong>${esc(v.root[0])}</strong><span>${esc(v.root[1])}</span></div></div>`;
const layers = v => `<div class="wb-layers">${v.layers.map(([n, since, rule, hot], i) => `<div class="wb-layer${hot ? ' hot' : ''}" style="--i:${i}"><b>${esc(n)}</b><small>${esc(since)}</small><span>${esc(rule)}</span></div>`).join('')}</div>${v.conflicts ? `<ul class="wb-conflicts">${v.conflicts.map(([where, what]) => `<li><b>충돌 · ${esc(where)}</b> ${esc(what)}</li>`).join('')}</ul>` : ''}`;
function gantt(v) {
  const n = v.weeks;
  return `<div class="wb-gantt" style="--n:${n}"><div class="wb-grow wb-ghead"><span></span>${Array.from({length: n}, (_, i) => `<small>${i + 1}</small>`).join('')}</div>${v.rows.map(([l, s, e, tag, note]) => `<div class="wb-grow"><span>${esc(l)}</span><i style="grid-column:${s + 1} / ${e + 2};background:${tagColor(tag)}" title="${esc(l)} · ${s}~${e}주">${esc(note || '')}</i></div>`).join('')}</div>`;
}
const cards = v => `<ul class="wb-cards">${v.items.map(([t, d, h, tag]) => `<li class="${tag ? 'is-' + tag : ''}"><strong>${esc(t)}</strong><span>${esc(d)}</span>${h ? `<small>${esc(h)}</small>` : ''}</li>`).join('')}</ul>`;
const KINDS = {hbar, stack, line, slope, waterfall, rings, matrix, heat, flow, converge, layers, gantt, cards};
export function viz(v) { const f = KINDS[v.v]; if (!f) return ''; return `<figure class="wb-viz wb-k-${v.v}"><figcaption><strong>${esc(v.title)}</strong>${v.sub ? `<span>${esc(v.sub)}</span>` : ''}</figcaption>${f(v)}${v.note ? `<p class="wb-vnote">${esc(v.note)}</p>` : ''}</figure>`; }
const vizText = v => {
  const t = '### ' + v.title + (v.sub ? ` (${v.sub})` : '');
  const rows = v.items ? v.items.map(x => `- ${x[0]}: ${typeof x[1] === 'number' ? num(x[1]) + (v.unit || '') : x[1]}`) : v.series ? v.series.map(([n, s]) => `- ${n}: ${s.map(x => num(x)).join(' → ')}`) : v.rows ? v.rows.map(r => '- ' + (Array.isArray(r[1]) ? r[0] + ': ' + r[1].join(' / ') : r.join(' | '))) : v.steps ? v.steps.map(s => '- ' + s.join(': ')) : [];
  return [t, ...rows, v.note || ''].join('\n');
};

/* ---------- worked outputs ---------- */
const isNum = c => typeof c === 'number' || NUMERIC.test(String(c).trim());
const cellHtml = c => esc(typeof c === 'number' ? num(c, 2) : c);
function table(a) {
  return `${a.meta ? `<dl class="wb-meta">${a.meta.map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl>` : ''}<div class="gs-table" tabindex="0"><table style="min-width:${Math.max(480, a.cols.length * 86)}px"><thead><tr>${a.cols.map(c => `<th scope="col">${esc(c)}</th>`).join('')}</tr></thead><tbody>${a.rows.map((r, i) => `<tr${(a.hl || []).includes(i) ? ' class="hl"' : ''}>${r.map(c => `<td${isNum(c) ? ' class="num"' : ''}>${cellHtml(c)}</td>`).join('')}</tr>`).join('')}</tbody>${a.foot ? `<tfoot>${a.foot.map(r => `<tr>${r.map(c => `<td${isNum(c) ? ' class="num"' : ''}>${cellHtml(c)}</td>`).join('')}</tr>`).join('')}</tfoot>` : ''}</table></div>${a.terms ? `<ul class="wb-terms">${a.terms.map(t => `<li>${esc(t)}</li>`).join('')}</ul>` : ''}`;
}
const email = a => `<div class="wb-mail"><dl>${[['보낸 사람', a.from], ['받는 사람', a.to], ['참조', a.cc], ['제목', a.subject], ['첨부', a.attach]].filter(x => x[1]).map(([k, v]) => `<div><dt>${k}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl><div class="wb-mail-body">${a.body.split('\n').map(p => p ? `<p>${esc(p)}</p>` : '').join('')}</div></div>`;
const doc = a => `<div class="wb-doc">${a.meta ? `<p class="wb-doc-meta">${esc(a.meta)}</p>` : ''}${a.blocks.map(([h, body]) => `<h5>${esc(h)}</h5>${Array.isArray(body) ? `<ul>${body.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : `<p>${esc(body)}</p>`}`).join('')}</div>`;
const list = a => `<${a.ordered ? 'ol' : 'ul'} class="wb-list">${a.items.map(x => `<li>${esc(x)}</li>`).join('')}</${a.ordered ? 'ol' : 'ul'}>`;
const ART = {table, email, doc, list};
const kindName = {table:'표', email:'메일', doc:'문서', list:'목록', viz:'차트'};
export function art(a) {
  if (a.t === 'viz') return viz(a);
  return `<div class="wb-art wb-art-${a.t}"><div class="wb-art-head"><span>${esc(a.kind || kindName[a.t])}</span><strong>${esc(a.title || a.subject || '')}</strong></div>${ART[a.t](a)}${a.note ? `<p class="wb-vnote">${esc(a.note)}</p>` : ''}</div>`;
}
export function artText(a) {
  if (a.t === 'viz') return vizText(a);
  const md = r => '| ' + r.map(c => typeof c === 'number' ? num(c, 2) : String(c)).join(' | ') + ' |';
  const head = a.title ? `### ${a.title}\n` : '';
  if (a.t === 'table') return head + (a.meta ? a.meta.map(([k, v]) => `- ${k}: ${v}`).join('\n') + '\n\n' : '') + [md(a.cols), '|' + a.cols.map(() => '---').join('|') + '|', ...a.rows.map(md), ...(a.foot || []).map(md)].join('\n') + (a.terms ? '\n\n' + a.terms.map(t => '- ' + t).join('\n') : '') + (a.note ? '\n\n' + a.note : '');
  if (a.t === 'email') return [['From', a.from], ['To', a.to], ['Cc', a.cc], ['Subject', a.subject], ['Attachment', a.attach]].filter(x => x[1]).map(([k, v]) => `${k}: ${v}`).join('\n') + '\n\n' + a.body;
  if (a.t === 'doc') return head + (a.meta ? a.meta + '\n' : '') + a.blocks.map(([h, b]) => `\n#### ${h}\n` + (Array.isArray(b) ? b.map(x => '- ' + x).join('\n') : b)).join('\n');
  if (a.t === 'list') return head + a.items.map((x, i) => (a.ordered ? `${i + 1}. ` : '- ') + x).join('\n');
  return '';
}
const arr = x => Array.isArray(x) ? x : x ? [x] : [];

/* ---------- page parts ---------- */
export function visuals(w) {
  if (!w?.visuals?.length) return '';
  return sec('wb-visuals', 'SEE IT', '이 장을 한 장의 그림으로', `<div class="wb-vgrid">${w.visuals.map(viz).join('')}</div>`);
}
export function lab(w, e, n, ch, fill, empty) {
  const l = w?.labs?.[n]; if (!l) return '';
  const mine = empty ? sampleFill(e.prompt, ch) : fill(e.prompt);
  const inputs = arr(l.input), outs = arr(l.result);
  const sample = sampleFill(e.prompt, ch) + '\n\n[연습용 샘플 입력]\n' + inputs.map(artText).join('\n\n');
  return `<div class="wb-lab">
  <div class="wb-step"><span>1</span><h4>샘플 입력 <small>가상 회사 케이정보기술의 자료</small></h4></div>${inputs.map(art).join('')}
  <div class="wb-step"><span>2</span><h4>프롬프트 <small>${empty ? '샘플 회사 값으로 채워져 있습니다' : '내 회사 정보로 채웠습니다'}</small></h4></div>
  <div class="gs-prompt"><div class="gs-prompt-bar"><span>ChatGPT·Claude에 붙여 넣기</span><span class="wb-bar-btns"><button type="button" class="gs-btn small" data-copy="${n}">프롬프트 복사</button><button type="button" class="gs-btn small ghost" data-wb-copy="wb-sample-${n}">샘플 입력까지 복사</button></span></div><pre tabindex="0" id="prompt-${n}">${esc(mine)}</pre></div>${pre('wb-sample-' + n, sample, true)}
  <p class="gs-copy-status" id="copy-${n}" role="status" aria-live="polite"></p>
  <div class="wb-step"><span>3</span><h4>완성 결과 예시 <small>${esc(l.kind || '교육용 작성 예시 · 실제 AI 호출 결과가 아님')}</small></h4></div>
  <div class="wb-outs">${outs.map(art).join('')}</div>${tools('wb-result-' + n, '결과 예시', true)}${pre('wb-result-' + n, outs.map(artText).join('\n\n'), true)}
  ${l.review ? `<div class="wb-review"><b>AI가 자주 틀리는 곳</b><p>${esc(l.review)}</p></div>` : ''}</div>`;
}
export function project(w, ch, fill) {
  if (!w) return '';
  const text = ['# ' + w.project, '역할: 해외영업 분석·실행 지원 동료', '회사: ' + fill('{company} / {product} / {market} / {team}'), '목표: ' + ch.oneLine, '첨부 파일: ' + w.files, '규칙: 사실·[추정]·[미확인] 구별, 기준일과 출처 기록, 민감 정보 익명화. 자료 접근이 없으면 미실행 표시.', '금지: 가격·계약·대외 발송의 자동 확정. 사람이 검수하고 승인한다.', '마지막 출력: 결과, 근거, 한계, 다음 검증, 담당자와 기한.'].join('\n');
  return `<details class="wb-kit" id="wb-project"><summary><b>AI 프로젝트 키트</b> · 이 장의 실습을 한 프로젝트에서 이어 가려면 <span>${esc(w.project)}</span></summary><p>새 프로젝트를 만들고 아래 지침을 프로젝트 지침에 넣은 뒤, 준비 파일(${esc(w.files)})을 첨부하세요.</p>${tools('wb-project-text', '프로젝트 지침', true)}${pre('wb-project-text', text)}</details>`;
}
export function hub(data, workbook) {
  const h = workbook?.hub; if (!h) return '';
  return `<section class="gs-section" aria-labelledby="wb-deliver"><p class="gs-eyebrow">WHAT YOU KEEP</p><h2 id="wb-deliver">이 책을 덮으면 손에 남는 것</h2><p class="gs-big">${esc(h.promise)}</p>
  <ul class="wb-deliver">${h.deliverables.map(([t, ch, d, tag]) => `<li><a href="global-sales-chapter.html?id=${esc(ch)}#gs-practice"><small>${esc(ch.replace('ch', '').replace(/^0/, ''))}장${tag ? ' · ' + esc(tag) : ''}</small><strong>${esc(t)}</strong><span>${esc(d)}</span></a></li>`).join('')}</ul>
  <div class="wb-vgrid">${h.visuals.map(viz).join('')}</div></section>`;
}
export function intro(data, root) {
  document.title = '책 소개 · ' + data.title + ' · Joyhouse';
  const total = data.chapters.reduce((n, c) => n + c.exercises.length, 0);
  root.innerHTML = `<header class="gs-hero"><div class="gs-wrap"><nav class="gs-crumb" aria-label="현재 위치"><a href="learn.html">배움</a> / <a href="global-sales-book.html">해외영업 책</a> / <span aria-current="page">책 소개</span></nav><p class="gs-eyebrow">ABOUT THE BOOK · 해외영업 실무 워크북</p><h1>${esc(data.title)}</h1><p class="gs-sub">${esc(data.subtitle)}</p><p>${esc(data.status)}</p><div class="gs-actions"><a class="gs-btn light" href="global-sales-chapter.html?id=ch01">1장 읽기</a><a class="gs-btn line" href="global-sales-book.html#gs-ctx-title">내 회사 정보 입력</a></div></div></header><div class="gs-wrap">` +
  sec('background', 'WHY', '왜 이 책을 쓰는가', '<p>1999년 세계 뉴스를 자동으로 모으는 프로그램을 구상했던 경험에서, 2023년 인도 시장 보고서를 준비하며 처음 챗GPT를 쓴 경험까지. 저자의 약 30년 해외사업 경험은 기술의 변화와 함께 이어져 왔습니다. 중국 주재와 해외영업 현장에서 겪은 채널 갈등, 가격 혼선, 파트너 신뢰, 성장 정체는 AI가 등장한 뒤에도 저절로 사라지지 않았습니다.</p><p>2016년 중국의 세 지역에서 온 불만 메일은 책의 중심 사례입니다. 이 책은 그때의 문제를 오늘의 AI와 다시 마주했을 때 어떤 질문을 던지고, 어떤 자료를 확인하고, 어떤 결정을 내릴지 실습으로 따라가게 합니다.</p>') +
  sec('reader', 'FOR WHOM', '누구를 위한 책인가', `<ul class="gs-readers">${data.readers.map(r => `<li><strong>${esc(r[0])}</strong> ${esc(r[1])}<br><span>→ ${esc(r[2])}</span></li>`).join('')}</ul><p>저자: 강신조(Joe Kang). 중국을 중심으로 해외사업·마케팅·사업개발 및 물류·IT 분야에서 쌓은 경험을 AI 실무 교육으로 연결합니다. 이 페이지는 출간 준비 원고의 요약과 워크북이며 원고 전체가 아닙니다.</p>`) +
  sec('contents', 'CONTENTS', `전체 목차 · ${data.chapters.length}장 / 실습 ${total}개`, `<div class="wb-toc">${data.parts.map(p => `<article><h3>${esc(p.name)}</h3><p>${esc(p.text)}</p><ol>${data.chapters.filter(c => c.part === p.id).map(c => `<li><a href="global-sales-chapter.html?id=${encodeURIComponent(c.id)}">${c.no}장. ${esc(c.title)}</a><p>${esc(c.oneLine)} · 실습 ${c.exercises.length}개</p></li>`).join('')}</ol></article>`).join('')}</div>`) +
  sec('how-to', 'HOW TO', '한 실습을 따라 하는 순서', viz({v:'flow', title:'실습 한 개 = 20~40분', steps:[['샘플 입력 보기', '가상 회사 케이정보기술의 자료로 감을 잡는다'], ['프롬프트 복사', '내 회사 정보를 넣으면 빈칸이 자동으로 바뀐다'], ['완성 예시와 비교', '내 결과의 형식·근거·빈칸 표시를 예시와 맞춰 본다'], ['검수 체크', 'AI가 자주 틀리는 곳을 직접 확인하고 체크한다']]}) + '<p class="gs-note">교육용 가상 자료와 실제 회사 데이터는 구별합니다. 개인정보·계약 정보는 익명화하고 외부 발송은 사람이 승인합니다.</p><div class="gs-actions"><a class="gs-btn" href="global-sales-chapter.html?id=ch01">첫 장 시작</a><a class="gs-btn ghost" href="global-sales-book.html">책 홈으로</a></div>') + '</div>';
}

/* ---------- live calculators (education-only assumptions) ---------- */
const models = {
ch04:{title:'개입 옵션 가중치',fields:[['회복 속도 가중치 (%)',20,0,100,5]],calc:([v])=>{const r=(100-v)/4,s=[[80, 90, 85, 90, 70],[65, 60, 70, 55, 50],[70, 40, 35, 40, 50],[60, 50, 25, 45, 40]],n=["기존 파트너 신뢰 강화", "커버리지 지역 확대", "온라인 직판 병행", "파트너 교체"];return s.map((x,i)=>[n[i],(x[0]*v+(x[1]+x[2]+x[3]+x[4])*r)/100]);},unit:'점',note:'나머지 네 지표는 같은 비중. 4장 실습 3의 가상 점수.'},
ch05:{title:'파트너 월 손익',fields:[['월 판매량',100,0,200,10],['대당 설치비 (USD)',10,0,30,1]],calc:([q,i])=>[['매출',q*170],['비용',q*(107+i)+2500],['잔여',q*(63-i)-2500]],unit:' USD',note:'파트너 판매가 170, 매입 100, 반품 4, 재고 금융 3 USD/대, 창고·인력 고정비 월 2,500 USD. 5장 폭포 차트와 같은 가정.'},
ch06:{title:'월 손익분기',fields:[['참여 파트너 수',5,0,12,1],['파트너당 월 공헌이익 (USD)',1600,500,3500,100]],calc:([n,c])=>[['월 공헌이익',n*c],['월 고정비',3500],['월 영업이익',n*c-3500]],unit:' USD',note:'AS 지원 프로그램 가정: 월 고정비 3,500 USD(초기 투자 24,000 별도).',extra:([n,c])=>'손익분기 파트너 수: '+Math.ceil(3500/c)+'곳'},
ch07:{title:'정량·정성 평가 가중치',fields:[['정량 비중 (%)',60,0,100,5]],calc:([v])=>[['A 화동',(46/60*100)*v/100+(31/40*100)*(1-v/100)],['B 화남',(48/60*100)*v/100+(22/40*100)*(1-v/100)],['C 화북',(41/60*100)*v/100+(35/40*100)*(1-v/100)]],unit:'점',note:'7장 실습 2 스코어카드를 100점 환산. 정성 비중 = 100% − 정량 비중.'},
ch08:{title:'B 리베이트율과 실효 단가',fields:[['B 리베이트율 (%)',6,0,10,0.5]],calc:([r])=>[['A 화동',95.01],['B 화남',98.7480-108.0*r/100],['C 화북',99.14]],unit:' USD',note:'대당 실효 단가. B만 리베이트를 바꿔 본다(운임·L/C·환전·클레임 차감 후). 원가 68 USD.',extra:([r])=>(98.7480-108.0*r/100)>95.01?'B가 A보다 많이 남는다':'B가 여전히 A보다 적게 남는다'},
ch10:{title:'할인 이상 신호',fields:[['관측 할인율 (%)',12,0,40,1],['경보 기준 (%)',10,0,40,1]],calc:([a,b])=>[['관측',a],['기준',b]],unit:'%',note:'모니터링 신호일 뿐 위반이나 제재 판정이 아닙니다.',extra:([a,b])=>a>=b?'원자료 검수 필요':'추적 유지'},
ch11:{title:'13주 전략 시간',fields:[['주당 시간',2,0,10,0.5]],calc:([h])=>[['주당',h],['13주',h*13]],unit:'시간',note:'휴일·휴가는 빼지 않은 단순 합계.'}
};
export function calculator(ch) {
  const m = models[ch.id]; if (!m) return '';
  return sec('wb-calc', 'TRY THE NUMBERS', '직접 숫자 바꿔 보기 · ' + m.title, `<p>슬라이더를 움직이면 결과가 바로 바뀝니다. 모든 값은 실습 샘플과 같은 교육용 가정입니다.</p><div class="wb-controls">${m.fields.map(([l, v, min, max, step], i) => `<label for="wb-range-${i}">${esc(l)} <output id="wb-val-${i}">${v}</output><input id="wb-range-${i}" data-wb-range="${i}" type="range" min="${min}" max="${max}" step="${step}" value="${v}"></label>`).join('')}</div><div id="wb-bars" class="wb-bars" aria-live="polite"></div><p class="gs-note">${esc(m.note)}</p>${tools('wb-calctext', '계산 결과', true)}${pre('wb-calctext', '')}`);
}
export function bind(w, ch, root) {
  const m = models[ch.id];
  const refresh = () => {
    const inputs = [...root.querySelectorAll('[data-wb-range]')]; if (!m || !inputs.length) return;
    const v = inputs.map((e, i) => { document.getElementById('wb-val-' + i).textContent = e.value; return Number(e.value); });
    const rows = m.calc(v), max = Math.max(1, ...rows.map(r => Math.abs(r[1]))), fmt = n => num(n) + m.unit, extra = m.extra?.(v) || '';
    document.getElementById('wb-bars').innerHTML = rows.map(([n, x]) => `<div class="wb-bar"><span>${esc(n)}</span><b>${esc(fmt(x))}</b><div><i class="${x < 0 ? 'negative' : ''}" style="width:${Math.abs(x) / max * 100}%"></i></div></div>`).join('') + (extra ? `<p><b>${esc(extra)}</b></p>` : '');
    document.getElementById('wb-calctext').textContent = rows.map(([n, x]) => n + ': ' + fmt(x)).join('\n') + '\n' + extra + '\n' + m.note;
  };
  root.querySelectorAll('[data-wb-range]').forEach(e => e.addEventListener('input', refresh)); refresh();
  root.querySelectorAll('[data-wb-copy],[data-wb-save]').forEach(b => b.addEventListener('click', async () => {
    const id = b.dataset.wbCopy || b.dataset.wbSave, t = document.getElementById(id).textContent;
    const say = msg => { const st = b.parentElement.querySelector('[role=status]') || document.getElementById('copy-' + id.replace('wb-sample-', '')); if (st) st.textContent = msg; };
    try {
      if (b.dataset.wbSave) { const url = URL.createObjectURL(new Blob([t], {type:'text/markdown;charset=utf-8'})), a = document.createElement('a'); a.href = url; a.download = ch.id + '-' + id + '.md'; a.click(); setTimeout(() => URL.revokeObjectURL(url), 1000); say('저장 요청 완료'); }
      else { await navigator.clipboard.writeText(t); say('복사했습니다.'); }
    } catch { say('직접 선택해 복사하세요.'); }
  }));
}
