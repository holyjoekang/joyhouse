// Shared experience navigation. Existing controls are moved, never recreated.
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
