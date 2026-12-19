export const escapeHTML = value => String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
export function safeHref(value) {
  const s = String(value ?? "");
  if (/^https?:\/\//i.test(s) || /^(?:[a-z0-9][a-z0-9_./-]*\.(?:html?|md|json))(?:[?#][^\s]*)?$/i.test(s) || /^#[a-z0-9_-]+$/i.test(s)) return s;
  return "index.html";
}
export const byId = (items,id) => items.find(item => item.id === id) || null;
const normalize = s => String(s || "").normalize("NFKC").toLocaleLowerCase().replace(/[·/+-]/g," ").replace(/\s+/g," ").trim();
export function searchEntries(entries, query, category = "all") {
  const tokens = normalize(query).split(" ").filter(Boolean);
  return entries.filter(e => category === "all" || e.category === category)
    .map(e => ({...e, score: tokens.reduce((score,t) => score + (normalize(e.title).includes(t) ? 3 : 0),0)}))
    .filter(e => tokens.every(t => normalize([e.title,e.summary,e.keywords].join(" ")).includes(t)))
    .sort((a,b) => b.score-a.score || a.title.localeCompare(b.title,"ko"));
}
export function buildSearchIndex(data, registry) {
  const entries = [
    ...registry.pages.map(p => ({...p, category:"page", keywords:[p.group,p.keywords].join(" ")})),
    ...data.projects.map(p => ({title:p.title,summary:p.summary,href:p.href,category:"project",keywords:[p.tag,p.status,p.runtime,...p.tools].join(" ")})),
    ...data.experiments.map(e => ({title:e.title,summary:e.summary,href:"experiment.html?id="+encodeURIComponent(e.id),category:"experiment",keywords:[e.topic,e.status,...e.tools].join(" ")})),
    ...data.lessons.map(l => ({title:l.title,summary:l.summary,href:"lesson.html?id="+encodeURIComponent(l.id),category:"lesson",keywords:l.level+" 교육 실습"}))
  ];
  const seen = new Set();
  return entries.filter(e => {const key=e.category+":"+e.href;if(seen.has(key))return false;seen.add(key);return true;});
}
export const progressKey = id => "joyhouse.lesson.v1."+id;
export function parseProgress(raw, length) {
  try {const value=JSON.parse(raw);return Array.from({length},(_,i)=>Array.isArray(value)&&value[i]===true);}catch{return Array(length).fill(false);}
}

