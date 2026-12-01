// Navigation is derived from the same directory data as the homepage.
for (const root of document.querySelectorAll('[data-professional-links]')) {
  const nav = document.createElement('nav');
  nav.className = 'jh-studio-shortcuts';
  nav.setAttribute('aria-label', '사업 설계와 실행');
  const title = document.createElement('strong'); title.textContent = '사업을 실행으로'; nav.append(title);
  root.append(nav);
  try {
    const response = await fetch('content/guide.json', {signal: AbortSignal.timeout(12000)});
    if (!response.ok) throw new Error('Directory unavailable');
    const data = await response.json();
    for (const entry of data.entries.filter(e => ['projects.html','casebook.html','validation.html'].includes(e[0]))) {
      const link = document.createElement('a'); link.href = entry[0]; link.textContent = entry[1]; nav.append(link);
    }
  } catch {
    const link = document.createElement('a'); link.href = 'guide.html'; link.textContent = '전체 이용 안내'; nav.append(link);
  }
}
