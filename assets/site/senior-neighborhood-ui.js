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
places.push({name:"사각사각플레이스",lat:37.5202,lon:127.0959,cat:"oneday",desc:"잠실한강공원 내 문화 체험 공간 · 위치 근사값"},{name:"잠실4동 교육장",lat:37.5206,lon:127.1126,cat:"learn",desc:"송파구민 정보화교육 · 위치 근사값"},{name:"석촌호수 아뜰리에",lat:37.5095,lon:127.0994,cat:"culture",desc:"석촌호수 문화 공간 · 위치 근사값"});
const activities=[
{title:"3D펜으로 만드는 크리스마스 리스",place:"사각사각플레이스",cat:"oneday",date:"12.5 ~ 12.25",price:"유료 · 요금 미확인",tag:"12.24까지 접수",icon:"🎄"},
{title:"크리스마스 슈링클스 모빌 만들기 (주말)",place:"사각사각플레이스",cat:"oneday",date:"12.10 ~ 12.25",price:"유료",tag:"12.24까지 접수",icon:"🎁"},
{title:"귀를 기울이면 필름 콘서트",place:"롯데콘서트홀",cat:"culture",date:"12.30 ~ 12.31",price:"110,000원~",tag:"공연",icon:"🎻"},
{title:"AI와 함께 쉽게 배우는 크롬 구글링 (심화)",place:"잠실4동 교육장",cat:"learn",date:"12.1 ~ 12.24",price:"10,000원",tag:"정보화교육",icon:"💻"},
{title:"생활밀착! 스마트폰 200% 활용",place:"잠실4동 교육장",cat:"learn",date:"12.1 ~ 12.24",price:"10,000원",tag:"정보화교육",icon:"📱"},
{title:"구글 오피스 활용",place:"잠실4동 교육장",cat:"learn",date:"12.1 ~ 12.24",price:"요금 미확인",tag:"정보화교육",icon:"📝"},
{title:"스마트 건강 ON, 활력 충전 프로젝트",place:null,cat:"care",date:"12.3 ~ 12.24",price:"요금·장소 미확인",tag:"건강",icon:"🤸"},
{title:"석촌호수 아뜰리에 무료 활동 (제목 미확인)",place:"석촌호수 아뜰리에",cat:"culture",date:"12.1 ~ 12.29",price:"무료",tag:"무료",icon:"🎨"}];
const categories=[["all","🗺️","동네지도"],["culture","🎟️","공연·전시"],["oneday","☕","원데이"],["learn","📖","프로그램"],["free","🎁","무료"],["work","💼","취업·창업"],["news","📰","뉴스·소식"],["festival","🎉","축제·행사"],["walk","🚶","산책·운동"],["care","💚","건강·복지"],["transit","🚇","교통"]];
const catNames={all:"전체",culture:"문화·전시",learn:"배움·프로그램",walk:"산책·운동",work:"취업·창업",care:"건강·복지",transit:"교통",home:"시작 위치",oneday:"원데이",free:"무료",news:"뉴스·소식",festival:"축제·행사"};
function km(a,b){const r=Math.PI/180,dlat=(b.lat-a.lat)*r,dlon=(b.lon-a.lon)*r;return 6371*2*Math.asin(Math.min(1,Math.sqrt(Math.sin(dlat/2)**2+Math.cos(a.lat*r)*Math.cos(b.lat*r)*Math.sin(dlon/2)**2)))}
const state={range:"5",cat:"all",selected:null,query:"",savedOnly:false};const $=id=>document.getElementById(id);const readSaved=()=>{try{return new Set(JSON.parse(localStorage.getItem("joyhouse50-saved")||"[]"))}catch{return new Set()}};const saved=readSaved();
const matching=a=>!state.query||[a.title,a.name,a.place,a.desc,a.cat,catNames[a.cat]].filter(Boolean).join(" ").toLowerCase().includes(state.query);
const catMatch=a=>state.cat==="all"||(state.cat==="free"?a.price==="무료":a.cat===state.cat);
const inRange=p=>state.range==="all"||km(home,p)<=Number(state.range);
const filteredActivities=()=>activities.filter(a=>catMatch(a)&&matching(a)&&(!state.savedOnly||saved.has(a.place))&&(a.place?places.some(p=>p.name===a.place&&inRange(p)):state.range==="all"));
const visible=()=>places.filter(p=>inRange(p)&&(!state.savedOnly||saved.has(p.name))&&((catMatch(p)&&matching(p))||filteredActivities().some(a=>a.place===p.name))).sort((a,b)=>km(home,a)-km(home,b));
for(const [id,icon,name] of categories){const b=document.createElement("button");b.dataset.cat=id;b.setAttribute("aria-pressed",String(id==="all"));const e=document.createElement("span");e.className="emoji";e.setAttribute("aria-hidden","true");e.textContent=icon;const t=document.createElement("span");t.textContent=name;b.append(e,t);$("filters").append(b)}
function updateLegend(){const r=state.range;const items=r==="1"?[[1,"#a94700"]]:r==="5"?[[5,"#c34d00"]]:[[5,"#c34d00"],[10,"#12644e"]];$("maplegend").replaceChildren();for(const [n,c] of items){const s=document.createElement("span"),i=document.createElement("i");i.style.background=c;s.append(i,document.createTextNode(n+"km 반경"));$("maplegend").append(s)}const s=document.createElement("span");s.textContent="● 번호 = 오른쪽 장소 목록";$("maplegend").append(s)}
function renderActivities(){const grid=$("activityGrid");grid.replaceChildren();for(const a of filteredActivities()){const b=document.createElement("button");b.className="activity";const art=document.createElement("span");art.className="activity-art";art.setAttribute("aria-hidden","true");art.textContent=a.icon;const body=document.createElement("span");body.className="activity-body";for(const [tag,val] of [["small",a.tag],["strong",a.title],["small",a.date+" · "+(a.place||"장소 미확인")],["b",a.price]]){const e=document.createElement(tag);e.textContent=val;body.append(e)}b.append(art,body);b.addEventListener("click",()=>{const p=places.find(p=>p.name===a.place);if(p)select(p);else window.open("https://www.senioronline.co.kr/","_blank","noopener")});grid.append(b)}if(!grid.children.length){const p=document.createElement("p");p.className="empty";p.textContent="이 조건의 기록된 활동이 없습니다. 시온에서 최신 정보를 확인하세요.";grid.append(p)}}
function refresh(type){if(state.selected&&state.selected!==home&&!visible().includes(state.selected))state.selected=null;render();notify(type)}
$("search").addEventListener("input",e=>{state.query=e.target.value.trim().toLowerCase();refresh("search")});$("clearSearch").onclick=()=>{$("search").value="";state.query="";refresh("search");$("search").focus()};$("savedToggle").onclick=()=>{state.savedOnly=!state.savedOnly;$("savedToggle").setAttribute("aria-pressed",String(state.savedOnly));refresh("saved")};$("fontToggle").onclick=()=>{const on=document.body.classList.toggle("big-text");$("fontToggle").setAttribute("aria-pressed",String(on))};
function notify(type){document.dispatchEvent(new CustomEvent("senior-map",{detail:{type,state,places:visible()}}))}
function link(label,url){const a=document.createElement("a");a.textContent=label;a.href=url;a.target="_blank";a.rel="noopener";return a}
function select(p){state.selected=p;render();notify("select")}
function render(){const v=visible();updateLegend();renderActivities();$("rangeLabel").textContent=state.range==="all"?"서울 전체 · 예시 장소":"반경 "+state.range+"km";$("listTitle").textContent=state.cat==="all"?"우리 집 주변":catNames[state.cat];$("count").textContent=v.length+"개 예시 장소 · 장미아파트에서 직선거리";$("list").replaceChildren();for(const [i,p] of v.entries()){const b=document.createElement("button");b.className="place";b.setAttribute("aria-pressed",String(state.selected===p));const strong=document.createElement("strong");strong.textContent=(i+1)+". "+p.name;const span=document.createElement("span");span.textContent=catNames[p.cat]+" · 약 "+km(home,p).toFixed(1)+"km";b.append(strong,span);b.addEventListener("click",()=>select(p));$("list").append(b)}if(!v.length){const p=document.createElement("p");p.textContent="이 범위의 예시 장소가 없습니다. 5km 또는 서울 전체로 넓혀 보세요."; $("list").append(p)}$("detail").replaceChildren();const p=state.selected;if(!p){$("detail").textContent="장소를 선택하면 위치와 안내 링크가 표시됩니다.";return}const title=document.createElement("strong");title.textContent=p.name;const desc=document.createElement("p");desc.className="note";desc.textContent=p.desc+" · 직선거리 약 "+km(home,p).toFixed(1)+"km";$("detail").append(title,desc,link("네이버지도에서 검색 ↗","https://map.naver.com/p/search/"+encodeURIComponent(p.name+" 서울")));if(p.url)$("detail").append(link("기관 홈페이지 ↗",p.url));if(p!==home){const b=document.createElement("button");b.textContent=saved.has(p.name)?"♥ 관심 해제":"♡ 관심 등록";b.onclick=()=>{if(saved.has(p.name))saved.delete(p.name);else saved.add(p.name);try{localStorage.setItem("joyhouse50-saved",JSON.stringify([...saved]))}catch{}refresh("saved")};$("detail").append(b);for(const a of activities.filter(a=>a.place===p.name)){const d=document.createElement("p");d.className="note";d.textContent=a.title+" · "+a.date+" · "+a.price+" (화면 기록)";$("detail").append(d)}$("detail").append(link("시온에서 활동 확인 ↗","https://www.senioronline.co.kr/"))}}
for(const [id,key] of [["ranges","range"],["filters","cat"]])$(id).addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;state[key]=b.dataset[key];state.selected=null;for(const x of $(id).querySelectorAll("button"))x.setAttribute("aria-pressed",String(x===b));render();notify(key)});
window.seniorMap={home,places,state,visible,select,km};render();setTimeout(()=>{if(!window.senior3dReady)$("status").textContent="3D 연결이 지연됩니다. 장소 목록이나 일반 지도를 이용하세요."},7000);
})();