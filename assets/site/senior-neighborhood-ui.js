(()=>{"use strict";
const home={name:"장미아파트",lat:37.5183989,lon:127.1025013,cat:"home",desc:"서울 송파구 신천동 · 시연 시작 위치"};
const places=[
{name:"잠실나루역",lat:37.5207,lon:127.1038,cat:"transit",desc:"2호선 지하철역"},
{name:"잠실6동 주민센터",lat:37.5199,lon:127.1013,cat:"care",desc:"주민 생활·복지 및 프로그램 문의"},
{name:"잠실역",lat:37.5133,lon:127.1002,cat:"transit",desc:"2호선·8호선 환승역"},
{name:"잠실 한강공원",lat:37.5179,lon:127.0914,cat:"walk",desc:"한강 산책과 야외 운동"},
{name:"서울아산병원",lat:37.5266,lon:127.1083,cat:"care",desc:"병원 안내 및 건강 서비스",url:"https://www.amc.seoul.kr/"},
{name:"석촌호수",lat:37.5098,lon:127.1020,cat:"walk",desc:"호수 산책 및 야외 활동"},
{name:"롯데콘서트홀",lat:37.5131,lon:127.1044,cat:"culture",desc:"공연 일정은 공식 홈페이지 확인",url:"https://www.lotteconcerthall.com/"},
{name:"올림픽공원",lat:37.5209,lon:127.1211,cat:"walk",desc:"산책·문화·체육 공간",url:"https://www.ksponco.or.kr/olympicpark/"},
{name:"소마미술관",lat:37.5164,lon:127.1161,cat:"culture",desc:"미술 전시 및 문화 체험",url:"https://soma.kspo.or.kr/"},
{name:"송파도서관",lat:37.5005,lon:127.1353,cat:"learn",desc:"도서관·평생학습 프로그램",url:"https://splib.sen.go.kr/"},
{name:"송파여성문화회관",lat:37.5046,lon:127.1076,cat:"learn",desc:"문화·교육 프로그램"},
{name:"송파여성인력개발센터",lat:37.4992,lon:127.1108,cat:"work",desc:"교육 및 취업 지원 상담"},
{name:"강동50플러스센터",lat:37.5423,lon:127.1262,cat:"work",desc:"중장년 교육·일자리 지원",url:"https://www.50plus.or.kr/gdc/"},
{name:"국립중앙박물관",lat:37.5239,lon:126.9805,cat:"culture",desc:"전시·문화 체험",url:"https://www.museum.go.kr/"},
{name:"서울시50플러스 중부캠퍼스",lat:37.5484,lon:126.9535,cat:"learn",desc:"중장년 교육 및 사회참여",url:"https://www.50plus.or.kr/"},
{name:"서울시50플러스 남부캠퍼스",lat:37.4871,lon:126.8391,cat:"work",desc:"중장년 일·활동 지원",url:"https://www.50plus.or.kr/"}
];
const catNames={all:"전체",culture:"문화·전시",learn:"배움·프로그램",walk:"산책·운동",work:"취업·창업",care:"건강·복지",transit:"교통",home:"시작 위치"};
function km(a,b){const r=Math.PI/180,dlat=(b.lat-a.lat)*r,dlon=(b.lon-a.lon)*r;return 6371*2*Math.asin(Math.min(1,Math.sqrt(Math.sin(dlat/2)**2+Math.cos(a.lat*r)*Math.cos(b.lat*r)*Math.sin(dlon/2)**2)))}
const state={range:"1",cat:"all",selected:null};const $=id=>document.getElementById(id);const visible=()=>places.filter(p=>(state.range==="all"||km(home,p)<=Number(state.range))&&(state.cat==="all"||p.cat===state.cat)).sort((a,b)=>km(home,a)-km(home,b));
function notify(type){document.dispatchEvent(new CustomEvent("senior-map",{detail:{type,state,places:visible()}}))}
function link(label,url){const a=document.createElement("a");a.textContent=label;a.href=url;a.target="_blank";a.rel="noopener";return a}
function select(p){state.selected=p;render();notify("select")}
function render(){const v=visible();$("rangeLabel").textContent=state.range==="all"?"서울 전체 · 예시 장소":"반경 "+state.range+"km";$("listTitle").textContent=state.cat==="all"?"우리 집 주변":catNames[state.cat];$("count").textContent=v.length+"개 예시 장소 · 장미아파트에서 직선거리";$("list").replaceChildren();for(const p of v){const b=document.createElement("button");b.className="place";b.setAttribute("aria-pressed",String(state.selected===p));const strong=document.createElement("strong");strong.textContent=p.name;const span=document.createElement("span");span.textContent=catNames[p.cat]+" · 약 "+km(home,p).toFixed(1)+"km";b.append(strong,span);b.addEventListener("click",()=>select(p));$("list").append(b)}if(!v.length){const p=document.createElement("p");p.textContent="이 범위의 예시 장소가 없습니다. 5km 또는 서울 전체로 넓혀 보세요."; $("list").append(p)}$("detail").replaceChildren();const p=state.selected;if(!p){$("detail").textContent="장소를 선택하면 위치와 안내 링크가 표시됩니다.";return}const title=document.createElement("strong");title.textContent=p.name;const desc=document.createElement("p");desc.className="note";desc.textContent=p.desc+" · 직선거리 약 "+km(home,p).toFixed(1)+"km";$("detail").append(title,desc,link("네이버지도에서 검색 ↗","https://map.naver.com/p/search/"+encodeURIComponent(p.name+" 서울")));if(p.url)$("detail").append(link("기관 홈페이지 ↗",p.url))}
for(const [id,key] of [["ranges","range"],["filters","cat"]])$(id).addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;state[key]=b.dataset[key];state.selected=null;for(const x of $(id).querySelectorAll("button"))x.setAttribute("aria-pressed",String(x===b));render();notify(key)});
window.seniorMap={home,places,state,visible,select,km};render();setTimeout(()=>{if(!window.senior3dReady)$("status").textContent="3D 연결이 지연됩니다. 장소 목록이나 일반 지도를 이용하세요."},7000);
})();