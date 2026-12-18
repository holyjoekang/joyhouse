const root = document.querySelector('.atlas');
const path = name => 'assets/photos/' + (name.startsWith('my-')?'malaysia':'china') + '-2026/' + name + '.webp';
const esc = s => String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;');
const two = n => String(n).padStart(2,'0');
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const read = async file => {
  const res = await fetch(file);
  if (!res.ok) throw Error(file);
  return res.json();
};

function issue(data) {
  const trips = data.chapters, photos = trips.flatMap(t=>t.photos);
  const days = trips.reduce((sum,t)=>sum+t.days,0);
  const chapter = (t,i) => `
    <article id="${t.id}" class="atlas-story">
      <div class="atlas-copy">
        <div class="atlas-kicker">${two(i+1)}　/　${esc(t.date)}　·　${t.days}일</div>
        <h2>${esc(t.city)} <small>${esc(t.han)}</small></h2>
        <h3>${esc(t.title)}</h3>
        <p class="atlas-path">${esc(t.path)}</p>
        ${t.text.map(p=>`<p>${esc(p)}</p>`).join('')}
        <div class="atlas-links"><b>블로그 원문</b>${t.links.map(([label,id])=>`<a target="_blank" rel="noopener noreferrer" href="https://blog.naver.com/joekang/${id}">${esc(label)} ↗</a>`).join('')}</div>
      </div>
      <figure class="atlas-pics">
        <button class="atlas-large" aria-label="사진 크게 보기"><img loading="lazy" src="${path(t.photos[0][0])}" alt="${esc(t.photos[0][1])}"><span>⤢　크게 보기</span></button>
        <figcaption aria-live="polite"></figcaption>
        <div class="atlas-thumbs">${t.photos.map(([img,alt],j)=>`<button aria-label="${j+1}번 사진 · ${esc(alt)}" aria-pressed="${j===0}"><img src="${path(img)}" alt="" loading="lazy"></button>`).join('')}</div>
      </figure>
    </article>`;
  root.innerHTML = `
    <section id="atlas-cover" aria-labelledby="issue-title">
      <div class="atlas-left"><img class="atlas-main-photo" fetchpriority="high" alt="${esc(photos[0][1])}" src="${path(photos[0][0])}">
        <a class="atlas-back" href="travel.html">← 여행·중국</a>
        <div class="atlas-title"><div class="atlas-kicker">2026　 /　 여행 특집</div>
          <h1 id="issue-title">${esc(data.title)}</h1><p>${esc(data.intro)}</p>
          <div class="atlas-stats">글·사진　토리아빠　 /　 ${days}일　·　사진 ${photos.length}장</div>
        </div>
      </div>
      <div class="atlas-right">
        <div class="atlas-bar">3D 여행 지도 <button id="atlas-pause" hidden></button></div>
        <canvas width="780" height="780" role="img" aria-label="주요 방문지를 연결한 3D 지구본"></canvas>
        <div class="atlas-controls"><button aria-label="이전 여정">←</button><div><b></b><div class="atlas-route"></div></div><button aria-label="다음 여정">→</button></div>
        <a class="atlas-open"></a>
      </div>
    </section>
    <nav class="atlas-index" aria-label="여행기 바로 가기">${trips.map((t,i)=>`<a href="#${t.id}"><span><span class="atlas-no">${two(i+1)}　</span>${esc(t.date.split('월')[0])}월</span>${esc(t.city)}</a>`).join('')}</nav>
    <div class="atlas-body">${trips.map(chapter).join('')}</div>
    <section class="atlas-last"><div><div class="atlas-kicker">2026　 /　 여행을 마치며</div>
      <h2>의자 두 개를 더 놓고</h2><p>${esc(data.closing)}</p>
      <a href="#atlas-cover">지구본으로 ↑</a><a href="travel.html">여행·중국으로 →</a></div>
    </section>
    <p class="atlas-note">여행 일지와 토리아빠의 네이버 블로그 글·사진을 바탕으로 엮었습니다. 지도는 주요 방문지를 이은 개략도입니다.</p>
    <dialog class="atlas-dialog" aria-label="여행 사진첩"><button class="atlas-close" aria-label="사진첩 닫기" autofocus>닫기 ×</button>
      <img alt=""><div><button aria-label="이전 사진">←</button><p aria-live="polite"></p><button aria-label="다음 사진">→</button></div>
    </dialog>`;
  const select = q=>root.querySelector(q);
  const dialog = select('dialog');
  let currentPhoto = 0;
  function show(i) {
    currentPhoto=(i+photos.length)%photos.length;
    const [name,caption]=photos[currentPhoto];
    const img=dialog.querySelector('img');
    img.alt=caption;
    img.src=path(name);
    dialog.querySelector('p').textContent=two(currentPhoto+1)+' / '+photos.length+'　'+caption;
  }
  dialog.querySelector('.atlas-close').onclick=()=>dialog.close();
  dialog.querySelectorAll('div button').forEach((b,i)=>b.onclick=()=>show(currentPhoto+(i?1:-1)));
  dialog.onkeydown=e=>{
    if(e.key==='ArrowLeft') show(currentPhoto-1);
    if(e.key==='ArrowRight') show(currentPhoto+1);
  };
  let x=0;
  dialog.ontouchstart=e=>x=e.touches[0].clientX;
  dialog.ontouchend=e=>{
    const dx=e.changedTouches[0].clientX-x;
    if(Math.abs(dx)>55) show(currentPhoto+(dx<0?1:-1));
  };
  root.querySelectorAll('figure').forEach((f,i)=>{
    const group=trips[i].photos, buttons=f.querySelectorAll('.atlas-thumbs button');
    let index=0;
    function change(j) {
      index=j;
      const [name,cap]=group[j], img=f.querySelector('.atlas-large img');
      img.src=path(name); img.alt=cap;
      f.querySelector('figcaption').textContent=two(j+1)+' / '+two(group.length)+'　'+cap;
      buttons.forEach((b,k)=>b.setAttribute('aria-pressed',j===k));
    }
    buttons.forEach((b,j)=>b.onclick=()=>change(j));
    f.querySelector('.atlas-large').onclick=()=>{
      show(photos.indexOf(group[index]));
      dialog.showModal();
    };
    change(0);
  });
  const links=[...root.querySelectorAll('.atlas-index a')];
  const stories=[...root.querySelectorAll('article')];
  const open=select('.atlas-open'), canvas=select('canvas'), pause=select('#atlas-pause');
  let current=0, globe;
  function choose(n) {
    current=(n+trips.length)%trips.length;
    const t=trips[current];
    select('.atlas-controls b').textContent=two(current+1)+'　'+t.city+'　·　'+t.date;
    select('.atlas-route').textContent=t.route.join(' → ');
    canvas.setAttribute('aria-label','3D 여정 · '+t.route.join(', '));
    open.href='#'+t.id;
    open.textContent=t.city+' 여행기 읽기　↓';
    globe?.setTrip(current);
  }
  select('.atlas-controls').querySelectorAll('button').forEach((b,i)=>{
    b.onclick=()=>{globe?.stop();choose(current+(i?1:-1));};
  });
  choose(0);
  function mark(){
    let active=-1;
    stories.forEach((a,i)=>{if(a.getBoundingClientRect().top<=innerHeight*.48) active=i;});
    links.forEach((a,i)=>{
      if(i===active) a.setAttribute('aria-current','location');
      else a.removeAttribute('aria-current');
    });
  }
  window.addEventListener('scroll',mark,{passive:true});
  const anchor=stories.find(a=>'#'+a.id===location.hash);
  if(anchor) { choose(stories.indexOf(anchor)); anchor.scrollIntoView({behavior:'instant'}); }
  mark();
  Promise.all([import('./travel-globe.js'),read('data/world_land.json')]).then(([module,land])=>{
    globe=module.mount(canvas,pause,trips,data.places,land.countries,reduced,()=>choose(current+1));
    globe.setTrip(current);
  }).catch(()=>{canvas.hidden=true;pause.hidden=true;});
}
read('content/travel-2026.json'+new URL(import.meta.url).search).then(issue).catch(()=>{
  const p=document.createElement('p');
  p.textContent='여행기를 불러오지 못했습니다. ';
  const retry=document.createElement('button');
  retry.textContent='다시 시도'; retry.onclick=()=>location.reload();
  p.append(retry);root.append(p);
});
