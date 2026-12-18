// City coordinates are public city centres. No device location or API key.
const icons = {
  clear: ["맑음", "M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0"],
  cloud: ["흐림", "M6 18a4.5 4.5 0 0 1-.6-9A6.4 6.4 0 0 1 18 10a4 4 0 1 1 0 8Z"],
  rain: ["비", "M6 14a4 4 0 0 1 0-8 6.2 6.2 0 0 1 12 2 3 3 0 0 1 0 6M9 13l-2 5m7-5-3 8m7-4-1 3"],
  snow: ["눈", "M12 2v20M3.34 7l17.32 10M3.34 17l17.32-10M9 4l3 3 3-3M9 20l3-3 3 3M4 11l3.6-1.5L7 5.6M20 13l-3.6 1.5.6 3.9M7 18.4l.6-3.9L4 13M17 5.6l-.6 3.9L20 11"],
  fog: ["안개", "M3 7h12m3 0h2M6 12h16M2 17h3m3 0h11"],
  storm: ["뇌우", "M14 2 4 14h7l-1 8 10-13h-7Z"]
};
function icon(path) {
  return '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><path d="'+path+'"/></svg>';
}
export function skyFor(code) {
  if ([0,1].includes(code)) return "clear";
  if ([2,3].includes(code)) return "cloud";
  if ([45,48].includes(code)) return "fog";
  if ([71,73,75,77,85,86].includes(code)) return "snow";
  if ([51,53,55,56,57,61,63,65,66,67,80,81,82].includes(code)) return "rain";
  if ([95,96,97,99].includes(code)) return "storm";
  return null;
}

// Solar altitude at the selected city. Uses KST and the calendar even when offline.
export function sunlight(lat, lon, now = Date.now()) {
  const local = new Date(now + 9*3600000);
  const year = local.getUTCFullYear();
  const day = Math.floor((local.getTime()-Date.UTC(year,0,1))/86400000)+1;
  const minute = local.getUTCHours()*60 + local.getUTCMinutes();
  const rad = Math.PI/180;
  const b = (day-81)*2*Math.PI/365;
  const equation = 9.87*Math.sin(2*b)-7.53*Math.cos(b)-1.5*Math.sin(b);
  const hour = (minute + 4*(lon-135) + equation)/60;
  const tilt = 23.44*rad*Math.sin(b);
  const elevation = Math.asin(Math.sin(lat*rad)*Math.sin(tilt)+
    Math.cos(lat*rad)*Math.cos(tilt)*Math.cos((hour-12)*15*rad))/rad;
  return {phase:elevation < -6 ? "night" : elevation < 6 ? "dusk" : "day",hour,elevation};
}

export function weather(hero, data, theme) {
  const find = s => hero.querySelector(s);
  const motion = matchMedia("(prefers-reduced-motion: reduce)");
  const holder = find(".hero-art"), dialog = find("#locations"), pause = find("#motion");
  const storage = "joyhouse.city";
  let city = Object.keys(data.cities)[0], preview = "", report, scene, request, timer, pending;
  let paused = motion.matches;
  try {
    const saved = localStorage.getItem(storage);
    if (Object.hasOwn(data.cities,saved)) city = saved;
  } catch {}
  const festive = theme.art === "christmas";
  find(".sky-bar").hidden = false;
  for (const [id,[label,path]] of Object.entries({auto:["자동"],...icons})) {
    const b = document.createElement("button");
    b.type = "button";
    b.title = id === "auto" ? "오늘 날씨로 돌아가기" : label+" 미리보기";
    b.setAttribute("aria-label", b.title);
    b.dataset.sky = id;
    b.innerHTML = path ? icon(path) : label;
    b.onclick = () => {
      preview = id === "auto" ? "" : id;
      if (!preview && !report && !pending) refresh();
      else paint();
    };
    find("#skies").append(b);
  }
  find("#place").onclick = () => dialog.showModal();
  for (const name of Object.keys(data.cities)) {
    const b = document.createElement("button");
    b.textContent = name;
    b.onclick = () => {
      city = name;
      try {localStorage.setItem(storage, name);} catch {}
      preview = "";
      report = null;
      dialog.close();
      refresh();
    };
    dialog.querySelector("div").append(b);
  }
  function paint() {
    const {hour,phase,elevation} = sunlight(...data.cities[city]);
    hero.style.setProperty("--sun-y", (14+6*(1-Math.max(0,elevation)/80))+"%");
    hero.dataset.light = hour < 12 ? "morning" : "evening";
    const sky = preview || skyFor(report?.weather_code) || "clear";
    const label = preview ? icons[sky][0]+" 미리보기" : report ?
      city+" · "+icons[sky][0]+" "+Math.round(report.temperature_2m)+"°C" :
      city+(pending ? " · 날씨 확인 중" : " · 날씨 연결 안 됨");
    find("#place span").textContent = label;
    hero.dataset.sky = sky;
    hero.dataset.phase = phase;
    for (const b of dialog.querySelectorAll("div button")) b.setAttribute("aria-pressed", b.textContent === city);
    for (const b of find("#skies").children) b.setAttribute("aria-pressed",b.dataset.sky === (preview || "auto"));
    scene?.setWeather(sky, phase, report?.wind_speed_10m || 0);
  }
  async function refresh() {
    clearTimeout(timer);
    request?.abort();
    const controller = request = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 15000);
    const [lat,lon] = data.cities[city];
    pending = true;
    paint();
    try {
      const url = "https://api.open-meteo.com/v1/forecast?latitude="+lat+"&longitude="+lon+
        "&current=temperature_2m,weather_code,wind_speed_10m,is_day&timezone=Asia%2FSeoul&forecast_days=1";
      const r = await fetch(url,{signal:controller.signal,referrerPolicy:"no-referrer"});
      if (!r.ok) throw Error();
      const {current} = await r.json();
      if (!skyFor(current?.weather_code) || !Number.isFinite(current.temperature_2m) ||
          ![0,1].includes(current.is_day)) throw Error();
      if (request === controller) report = current;
    } catch {
      if (request === controller) report = null;
    } finally {
      clearTimeout(timeout);
      if (request === controller) {
        pending = false;
        paint();
        timer = setTimeout(() => { if (!document.hidden) refresh(); }, report ? 900000 : 300000);
      }
    }
  }
  document.addEventListener("visibilitychange", () => {if (!document.hidden) refresh();});
  window.addEventListener("online",refresh);
  setInterval(() => { if (!document.hidden) paint(); },60000);
  const initialWeather = refresh();
  function play() {
    pause.innerHTML = icon(paused ? "M7 4v16l13-8Z" : "M8 5v14M16 5v14");
    pause.title = paused ? "움직임 재생" : "움직임 멈춤";
    pause.setAttribute("aria-label",pause.title);
    hero.classList.toggle("still",paused);
    const svg = holder.querySelector("svg");
    if (svg) paused ? svg.pauseAnimations() : svg.unpauseAnimations();
    scene?.pause(paused);
  }
  pause.onclick = () => {paused = !paused;play();};
  motion.addEventListener("change", () => {paused = motion.matches;play();});
  play();
  if (navigator.connection?.saveData || ["slow-2g","2g"].includes(navigator.connection?.effectiveType)) return;
  // Download in parallel. Give the network a chance to finish before synchronous
  // WebGL driver startup, which can block fetch callbacks on a cold first visit.
  const ready = Promise.race([initialWeather, new Promise(resolve => setTimeout(resolve, 2500))]);
  import("./weather-scene.js").then(async ({mount}) => {
    await ready;
    scene = mount(holder,festive,paused);
    paint();
    play();
  }).catch(() => {hero.dataset.fallback = "true";});
}
