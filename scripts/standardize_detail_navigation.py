"""Install the shared single-row Idea Lab navigation without changing demo controls."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JS = r'''// Shared experience navigation. Existing controls are moved, never recreated.
(() => {
  const pages = {
    'keep50plus.html': ['keep50plus', '.keep-site-header', '.brand'],
    'oiso.html': ['oiso-daily100', 'header.top', '.brand'],
    'senior-neighborhood.html': ['senior-neighborhood-3d', '.life-header', '.life-brand'],
    'ieum.html': ['ieum-bridge', '#app > nav', '.brand'],
    'simda.html': ['simda-partners', 'body > nav', '.brand']
  };
  const config = pages[location.pathname.split('/').pop()];
  if (!config) return;
  function mount() {
    const head = document.querySelector(config[1]);
    if (!head) return false;
    if (head.dataset.detailNav) return true;
    head.dataset.detailNav = 'ready';
    const brand = head.querySelector(config[2]);
    const links = [...head.querySelectorAll('a')].filter(a => {
      const href = a.getAttribute('href') || '';
      return a !== brand && (href.startsWith('#') || /^https?:/.test(href));
    });
    const controls = [...head.querySelectorAll('button')];
    const row = document.createElement('div');
    row.className = 'jh-detail-row';
    if (brand) { brand.classList.add('jh-detail-brand'); row.append(brand); }
    const toggle = document.createElement('button');
    toggle.type = 'button'; toggle.className = 'jh-detail-toggle'; toggle.textContent = '메뉴';
    toggle.setAttribute('aria-expanded', 'false'); toggle.setAttribute('aria-controls', 'jh-detail-links');
    const menu = document.createElement('div');
    menu.id = 'jh-detail-links'; menu.className = 'jh-detail-links';
    menu.setAttribute('role', 'navigation'); menu.setAttribute('aria-label', 'Joyhouse 및 서비스 메뉴');
    for (const [url, title] of [['index.html','Joyhouse'],['ideas.html','아이디어'],['idea.html?id='+config[0],'사업 캔버스']]) {
      const a = document.createElement('a'); a.href = url; a.textContent = title; a.className = 'jh-detail-parent'; menu.append(a);
    }
    for (const a of links) menu.append(a);
    if (controls.length) {
      const tools = document.createElement('div'); tools.className = 'jh-detail-tools';
      controls.forEach(b => tools.append(b)); menu.append(tools);
    }
    toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open)); head.classList.toggle('jh-menu-open', open);
    });
    const close = () => { toggle.setAttribute('aria-expanded','false'); head.classList.remove('jh-menu-open'); };
    menu.addEventListener('click', e => { if (e.target.closest('a')) close(); });
    head.addEventListener('keydown', e => { if (e.key === 'Escape') { close(); toggle.focus(); } });
    row.append(toggle, menu); head.replaceChildren(row); head.classList.add('jh-detail-nav');
    return true;
  }
  if (!mount()) {
    const observer = new MutationObserver(() => { if (mount()) observer.disconnect(); });
    observer.observe(document.body, {childList:true, subtree:true});
  }
})();
'''
CSS = r'''/* One consistent top bar for all existing Idea Lab experiences. */
html body .jh-detail-nav{position:sticky;top:0;z-index:100;background:#fff;color:#183b35;border-bottom:1px solid #dce3e0;backdrop-filter:blur(12px);height:auto;padding:0;width:100%;box-sizing:border-box}
html body .jh-detail-nav .jh-detail-row{display:flex;align-items:center;justify-content:space-between;gap:24px;width:min(1440px,calc(100% - 48px));min-height:76px;margin:0 auto;padding:10px 0;height:auto}
html body .jh-detail-nav .jh-detail-brand{flex:none;text-decoration:none;color:#183b35;font-size:1.25rem;line-height:1.25;letter-spacing:-.03em}
html body .jh-detail-nav .jh-detail-brand small{font-size:.75rem;letter-spacing:.02em}
html body .jh-detail-nav .jh-detail-links{display:flex;align-items:center;justify-content:flex-end;gap:18px;min-width:0;flex:1;font-family:'Noto Sans KR',system-ui,sans-serif;position:static;background:transparent;border:0}
html body .jh-detail-nav .jh-detail-links a{font-size:.9rem;font-weight:600;white-space:nowrap;line-height:1.5;text-decoration:none;color:#294b43;padding:7px 0;border:0;background:transparent;min-height:0;display:inline-flex;align-items:center}
html body .jh-detail-nav .jh-detail-links a:hover{text-decoration:underline;text-underline-offset:5px}
html body .jh-detail-nav .jh-detail-links .jh-detail-parent{font-weight:700}
html body .jh-detail-nav .jh-detail-links .jh-detail-parent:nth-child(3){border-right:1px solid #dce3e0;padding-right:18px}
html body .jh-detail-nav .jh-detail-tools{display:flex;gap:8px;align-items:center;flex:none}
html body .jh-detail-nav .jh-detail-tools button,html body .jh-detail-nav .jh-detail-toggle{font:600 .9rem/1.5 'Noto Sans KR',system-ui,sans-serif;min-height:44px;background:#f1f5f3;color:#183b35;border:1px solid #dce3e0;border-radius:8px;padding:8px 12px;cursor:pointer;white-space:nowrap;width:auto}
html body .jh-detail-nav .jh-detail-toggle{display:none}
html body .jh-detail-nav :focus-visible{outline:3px solid #a66e24;outline-offset:4px}
html{scroll-padding-top:90px}
@media(max-width:1200px){html body .jh-detail-nav .jh-detail-row{gap:16px}html body .jh-detail-nav .jh-detail-links{gap:12px}html body .jh-detail-nav .jh-detail-links a{font-size:.875rem}}
@media(max-width:1000px){html body .jh-detail-nav .jh-detail-row{width:calc(100% - 32px);min-height:68px;flex-wrap:wrap;gap:0}html body .jh-detail-nav .jh-detail-toggle{display:inline-flex}html body .jh-detail-nav .jh-detail-links{display:none;flex:0 0 100%;padding:18px 0 8px;align-items:flex-start;justify-content:flex-start;gap:10px 20px;flex-wrap:wrap;max-height:65vh;overflow:auto}html body .jh-detail-nav.jh-menu-open .jh-detail-links{display:flex}html body .jh-detail-nav .jh-detail-links a{font-size:1rem;min-height:40px}html body .jh-detail-nav .jh-detail-tools{flex-wrap:wrap}html body .jh-detail-nav .jh-detail-brand{max-width:calc(100% - 80px)}html body .jh-detail-nav .jh-detail-brand small{font-size:.7rem}}
@media print{html body .jh-detail-nav{display:none}}
'''

def main():
    for name in ['keep50plus.html','oiso.html','senior-neighborhood.html','ieum.html','simda.html']:
        p = ROOT / name
        text = p.read_text(encoding='utf-8')
        if 'assets/site/detail-nav.css' not in text:
            text = text.replace('</head>', '<link rel="stylesheet" href="assets/site/detail-nav.css?v=1"></head>')
        if 'assets/site/detail-nav.js' not in text:
            text = text.replace('</body>', '<script src="assets/site/detail-nav.js?v=1" defer></script></body>')
        p.write_text(text, encoding='utf-8')
    (ROOT / 'assets/site/detail-nav.js').write_text(JS, encoding='utf-8')
    (ROOT / 'assets/site/detail-nav.css').write_text(CSS, encoding='utf-8')

if __name__ == '__main__':
    main()
