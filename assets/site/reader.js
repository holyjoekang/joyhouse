// Article text preferences. Native disclosure and radios support touch, mouse and keyboard.
const anchor = document.querySelector('script[data-reader-anchor]').dataset.readerAnchor;
const key = 'joyhouse.reader.size';
const sizes = new Map([[16, '작게'], [18, '보통'], [20, '크게'], [22, '아주크게'], [24, '최대크게']]);
let serial = 0;

function readSize() {
  try { return Number(localStorage.getItem(key)); }
  catch { return 18; }
}

let size;
function selectSize(value) {
  size = sizes.has(value) ? value : 18;
  document.documentElement.style.setProperty('--jh-reader-size', size + 'px');
  for (const box of document.querySelectorAll('.jh-size')) {
    box.querySelector('output').textContent = sizes.get(size);
    box.querySelector('input[value="' + size + '"]').checked = true;
  }
}

function closePanel(box) {
  box.open = false;
  box.querySelector('summary').focus();
}

function mount(host) {
  if (host.querySelector(':scope > .jh-size')) return;
  const name = 'jh-reading-' + (++serial);
  const box = document.createElement('details');
  box.className = 'jh-size';
  box.innerHTML = `<summary><span class="jh-type-icon" aria-hidden="true">가<span>가</span></span> 글자 크기 <output></output></summary>
    <div class="jh-size-panel"><fieldset><legend>본문 글자 크기</legend><div class="jh-choices">
    ${[...sizes].map(([n, label]) => `<label><input type="radio" name="${name}" value="${n}"><span class="jh-sample" aria-hidden="true" style="--sample:${n}px">가</span><span>${label}</span></label>`).join('')}
    </div></fieldset><button type="button" class="jh-size-close" aria-label="글자 크기 설정 닫기">×</button></div>`;
  box.querySelector('output').textContent = sizes.get(size);
  box.querySelector('input[value="' + size + '"]').checked = true;
  box.addEventListener('change', event => {
    if (!event.target.matches('input[type=radio]')) return;
    selectSize(Number(event.target.value));
    try { localStorage.setItem(key, String(size)); } catch { /* Works for this view. */ }
  });
  box.querySelector('button').addEventListener('click', () => closePanel(box));
  box.addEventListener('keydown', event => {
    if (event.key === 'Escape' && box.open) { event.preventDefault(); closePanel(box); }
  });
  const intro = host.querySelector(':scope > :is(.gs-lead,.lab-lead,.svc-intro,.cb-intro,.lede,h1 + p)');
  const title = host.querySelector(':scope > :is(h1,h2,h3)');
  if (intro || title) (intro || title).after(box);
  else host.prepend(box);
}

selectSize(readSize());
const content = document.querySelector('main') || document.body;
function mountReaders() {
  content.querySelectorAll(anchor).forEach(mount);
}
mountReaders();
// Some readers replace their contents on filtering or opening a different record.
new MutationObserver(mutations => {
  if (mutations.some(change => [...change.addedNodes].some(node =>
    node.nodeType === 1 && !node.matches('.jh-size')))) mountReaders();
}).observe(content, {childList: true, subtree: true});
document.addEventListener('pointerdown', event => {
  for (const box of document.querySelectorAll('.jh-size[open]')) {
    if (!box.contains(event.target)) box.open = false;
  }
});
window.addEventListener('storage', event => {
  if (event.key === key || event.key === null) selectSize(readSize());
});
window.addEventListener('pageshow', event => {
  if (event.persisted) selectSize(readSize());
});
