# Joyhouse — Toripapa-house

## 2026-12-19 · [한 해를 접고, 첫 장을 펴며](https://holyjoekang.github.io/joyhouse/yearbook.html)

- 2026년 윈난 여행 사진, 12월 11일과 13일의 네이버 글 5편, Keep121 공개 서비스 6곳과 2027년 회신 실험 계획을 엮었다. 원고와 원문 번호는 [특집 데이터](content/yearbook.json)에 보관해 최신 RSS가 바뀌어도 유지한다. ChatGPT가 자료 대조와 편집, 구현, 검증을 도왔다.
- [표지 기간](content/season.json)은 한국 시간 기준이다. 12월 19일부터 바로가기를 표시하고 26일부터 2027년 1월 말까지 새해 표지를 쓴다. 홈 특집 모음과 서재와 글에서는 기간과 관계없이 접근한다. 편지는 브라우저에서만 작성하고 TXT로 내려받는다.
- 여섯 주 메뉴와 각 공간의 목록은 [메뉴 원본](content/site-registry.json)에서 함께 생성한다. 작업실 서비스는 [포트폴리오](content/keep-portfolio.json)에서 관리한다.
- [기본 검사](docs/living-ai-lab-principles.md)와 함께 `python tests/browser_yearbook.py`로 메뉴, 날짜 전환, 검색, 편지 내려받기를 검사한다.

## 2026-12-19 · 여행 특집 [여섯 번의 여행](https://holyjoekang.github.io/joyhouse/travel-2026.html)

- 여행·중국 첫 화면과 토리의 첫 정거장, 메뉴, 통합 검색, 사이트맵에 연결한다. 여섯 여정의 일수는 출발일과 도착일을 포함한다.
- 원고와 사진 순서, 원문 글 번호, 주요 지점 좌표는 [여행 데이터](content/travel-2026.json)에서 관리한다. 사진은 토리아빠가 네이버 블로그에 공개한 여행 사진 28장을 WebP로 변환해 저장했다. [10월 말레이시아](https://holyjoekang.github.io/joyhouse/travel-2026.html#malaysia)에는 쿠알라룸푸르와 페낭에서 보낸 6박 8일을 담았다. 원본 일지와 비공개 링크는 배포하지 않는다.
- ChatGPT가 원고 편집, 사진 선별, 화면과 3D 경로 구현을 도왔다. 지구본은 기존 data/world_land.json의 경계를 이용하며 실제 항로와 교통수단을 표시하지 않는다.
- python scripts/build_living_lab.py 실행 후 python scripts/upgrade_site_discovery.py로 검색 엔진용 사이트맵을 생성한다.

## 2026-12-17 · 아이디어 랩과 Keep121

[아이디어 랩](https://holyjoekang.github.io/joyhouse/ideas.html#keep121)의 기존 36개 캔버스 앞에 9개 서비스의 쓰임과 검증할 사업 모델을 추가했다. KeepSignal의 해외영업 수업은 [실험 계획](https://holyjoekang.github.io/joyhouse/experiment.html?id=export-reply)과 연결된다. 서비스 설명과 계획은 [포트폴리오 데이터](content/keep-portfolio.json), 측정 기준은 [실험 기록](content/living-lab.json)에서 관리한다. 실적은 아직 미측정이다.

- Python 빌드가 페이지에 영역을 만들고 통합 검색용 항목 한 건을 생성한다. 서비스가 늘면 데이터와 검증 항목을 함께 갱신한다.
- ChatGPT가 이번 구성과 구현을 보조했다. 공개 페이지에는 가상 교육 사례와 미측정 검증 항목만 올린다.
- 검증 명령은 [운영 기준](docs/living-ai-lab-principles.md)을 따른다. 브라우저 검사에서 서비스 링크, 검색, 캔버스 이동, 모바일 너비를 확인한다.

## 프로젝트 연혁 및 현재 상태 (2026-12-02)

- [개발 연혁 및 버전별 상세 변경 이력](CHANGELOG.md) — 2026-10-18 최초 커밋부터 날짜별 변경·PR·자동 동기화 기록 및 원본 커밋 링크.
- [전문 검토 및 향후 업그레이드 제안](docs/joyhouse-professional-review-2026-12-02.md) — 접근성, 안정성, 공개 범위, 대표 사업, 검증 과제.
- [입체 수채화 사이트맵](https://holyjoekang.github.io/joyhouse/sitemap.html) — 다섯 구역과 직접 페이지 탐색.
- 아이디어 랩은 36개 사업 캔버스, 31개 서비스 상세 경험 추가 및 검증 공간으로 발전했다. Keep50+·LifeOn·OISO 등은 시안이며 운영 성과와 구분한다.
- 11월 30일 시도한 스크롤형 홈은 같은 날 기존 디자인으로 복원했다.

아래 기존 설명에는 초기 단계의 수량 및 설계 기록도 포함되어 있다. 최신 변경사항은 CHANGELOG를 우선 참조한다. 실제 배포 상태 및 외부 서비스 작동 여부는 별도 확인 대상이다.


커리어 30년, 걸어온 길과 갈 길을 담은 **개인 홈페이지**. 기존 사이트들(나의 서재 · 나의 여행 지도 · 50플러스 인사이트 · Keep121)이
집 안의 '방'이 되어 이어진다.

- 공개 주소: https://holyjoekang.github.io/joyhouse/
- **2D 홈페이지가 기본**이다(`index.html` 외 방별 쪽). three.js 3D 집은 하위 쪽 `3d.html`로 옮겼다.
- 건축 모티프는 **덕수궁**: 석조전(대리석 이오니아 열주) + 정관헌(서양식 열주에 기와지붕). 2D 홈의 단면도와 3D의 정면 열주랑·정관헌 정자·돌담길이 같은 그림을 따른다.
- 아이디어 랩의 내용은 `content/ideas.json` 한 파일이다. 2D 목록·상세와 3D 아이디어 랩(이스트윙 앞 별채, `content/rooms/ideas.json`)이 같이 읽는다. 금액은 모두 추정치다.
- 신앙 방의 내용은 `content/faith.json` 한 파일이다(연재 4개 · 글 76편, 쉽게 읽는 성경과 성경 이야기는 주제 3개씩으로 거름). 2D 목록·상세와 3D 신앙 방(웨스트윙 앞 별채, `content/rooms/chapel.json`)이 같이 읽는다. 설교 원문·기도제목·교회 내부 자료는 싣지 않는다.
- 사진은 모두 자유 이용 이미지다(Unsplash License · CC BY · 퍼블릭 도메인). 목록은 `credits.html`.

## 2D 사이트

| 쪽 | 방 | 내용 |
| --- | --- | --- |
| `index.html` | 홈 | 히어로 슬라이드, 방 소개, 커리어 연표, 최신 글, 최근 읽은 책, 여행 지도 |
| `gallery.html` | 그랜드 홀 | 고흐 9점 갤러리(누르면 크게) |
| `library.html` | 블루룸 | 최근 읽은 책 20권, 나의 서재 연결 |
| `blog.html` | 레드룸 | 네이버 블로그 최신 글 12편 |
| `travel.html` | 맵룸 | 다녀간 도시 102곳 지도(SVG), 여행지 카드, 자주 간 순서 (나의 여행 지도와 같은 목록) |
| `studio.html` | 오벌 오피스 | 커리어 연표, AI 앱 10개 |
| `making.html` | 오벌 오피스 | 이 집을 지은 방법: 제작 절차·방법·모듈 구조, 강의·개인·중소기업 확장 계획 (`content/making.json`) |
| `china.html` | 중국관 | 다섯 번의 중국, 블로그 칼럼 97편(주제 7개 필터, `content/china.json`), 북정회 포토 에세이 카드, 중국 서부 일정표 |
| `china-bukjunghoe.html` | 중국관 | 북정회 가을밤 포토 에세이(독립 디자인 페이지, 회원은 성+호칭으로만 표기) |
| `vision.html` | 비전룸 | 세 번째 30년 비전: 삶의 세 막·비전 선언·여섯 영역의 조화·레거시·일의 구조·로드맵·원칙·진행 중인 실험 (`content/vision.json`, `assets/site/vision.js`) |
| `ideas.html` | 아이디어 랩 | 창업 아이디어 35개 목록(테마 필터), Keep121 특별 카드 |
| `idea.html?id=…` | 아이디어 랩 | 아이디어 상세: 문제·해결·고객·비즈니스 모델 캔버스·수익 구조·시장·로드맵·검증 과제 |
| `faith.html` | 신앙 | 말씀 노트 · 쉽게 읽는 성경 · 일과 신앙, 연재별 카드 |
| `faith-post.html?id=…` | 신앙 | 글 상세: 본문 말씀·묵상·적용 질문 |
| `family.html` | 가족의 방들 | 가족 전용 방 안내 |
| `credits.html` | — | 사진·그림 출처 |
| `3d.html` | — | three.js 3D 투어(예전 첫 화면) |

- 공통 머리·꼬리·목록은 `assets/site/site.js`가 그린다. 목록은 HTML에 박지 않고 `content/`·`data/` JSON을 읽으므로
  `sync_sources.py`가 매일 데이터를 바꾸면 2D와 3D가 함께 바뀐다.
- 스타일은 `assets/site/site.css` 하나.
- 사진은 `python scripts/fetch_photos.py`가 `assets/photos/`에 webp로 받고 출처를 `assets/photos/credits.json`에 남긴다.
  사진을 더하려면 이 스크립트의 `PHOTOS`에 한 줄 더한다.

## 실행

```bash
python -m http.server 5173      # 이 폴더에서
# http://localhost:5173/                 2D 홈
# http://localhost:5173/3d.html          3D 정문에서 시작
# http://localhost:5173/3d.html#/room/maproom   3D 맵룸으로 바로
# http://localhost:5173/3d.html?key=preview     가족 방 미리보기 (보안 아님, 개발용)
# http://localhost:5173/3d.html?garden=souls&time=22:00   판도라 정원 디자인 미리보기(밤)
```

빌드 도구 없음. three.js 0.180.0을 importmap으로 불러온다(서재·여행 지도와 같은 버전).

| 조작 | PC | 휴대폰 |
| --- | --- | --- |
| 둘러보기 | 끌기 | 끌기 |
| 걷기 | W A S D · 방향키 · 휠 · 바닥 클릭 | 바닥 누르기 |
| 전시물 보기 | 클릭 → 앞으로 다가가며 3D 정보 판 | 누르기 |
| 방 바로가기 | 오른쪽 위 석판 · M 키 | 오른쪽 위 석판 |
| 미니맵 | 누른 자리로 이동 | 같음 |

## 3D 로딩 순서

첫 화면을 빨리 띄우려고 받는 순서를 나눴다.

1. **첫 화면**(목표 3초 안): three.js + 코드 + `content/house.json`만 받아 하늘·땅·박석길·대문만 그린다. 하늘 환경광은 64px로 한 번만 굽는다.
2. **첫 프레임 뒤**: `site.stages` 차례로 — 본채 → 앞뜰(꽃담·연표·담·화단·로즈가든·정관헌·풀) → 연못·개울·안내판·나무·먼 산 → 북촌 골목 → 하회교회(`src/world/church.js`, 남쪽 정원 서쪽)
   → 스마트팜(코드 파일째) → 개울 풀숲. 단계마다 무대 밖 그룹에 짓고 셰이더를 컴파일한 뒤 들여 화면이 멈추지 않는다.
   본채가 서기 전에 방을 고르면 서는 대로 간다. 주소가 `#/room/<id>`면 본채만은 첫 화면 전에 짓는다.
   다 들이면 바깥 텍스처(잔디·박석·기와·벽) → 후처리(주변광 차폐·빛번짐)를 붙인다.
3. **집에 다가가면**: 그랜드 홀을 먼저 꾸민다(고흐 그림).
4. **방에 들어서면**: 그 방과 이웃 방을 먼저, 나머지 방은 하나씩 차례로 채운다. 실내 텍스처(마루·목재)도 이때 받는다.
5. **판도라 정원**(대문 밖 남쪽, 개울과 스마트팜 사이): 25m 안으로 다가가거나 하늘에서 보거나 메뉴로 갈 때만 `src/world/garden/`과
   고른 디자인 하나를 받아 땅에서 자라나듯 짓는다. 디자인 4안(`souls` 영혼의 나무 · `floating` 할렐루야 부유섬 · `forest` 빛의 숲 · `supertrees` 슈퍼트리 그로브)은
   `content/garden.json`의 `active`로 고르고, `3d.html?garden=forest&time=22:00`처럼 미리 본다. 밤에 빛나고, 이끼를 밟으면 발자국이 번진다.

해는 움직이지 않으므로 그림자 지도는 한 번만 그리고, 대문이 열리는 동안만 다시 그린다.

## 사이트 연결

| 방 | 전시물 | 열리는 곳 | 방식 |
| --- | --- | --- | --- |
| 블루룸 | 책장 · 포털 문 | 나의 서재 (mybookshelf/app/) | 집 안 화면 |
| 맵룸 | 지구본 · 포털 문 | 나의 여행 지도 | 집 안 화면 |
| 레드룸 | 가판대 · 포털 문 | 50플러스 인사이트 (myblog) | 집 안 화면 |
| 레드룸 | 글 카드 12장 | 네이버 블로그 원문 | 새 탭 |
| 비전룸 | 포털 문 · 포스터 7장 | Keep121 각 쪽 | 집 안 화면 |
| 중국관 | 포스터 2장 · 포털 문 | 충칭·중국 서부 일정표, 여행 지도 | 집 안 화면 |
| 오벌 오피스 · 중국관 | 앱 모니터 11대 | AI-Apps 소스(GitHub), AI Studio | 새 탭 |

같은 출처(holyjoekang.github.io)는 집 안 화면으로, 다른 출처는 프레임을 막으므로 새 탭으로 연다.

## 실사 표현

- 하늘: 대기 산란 하늘(Sky) + 같은 하늘에서 뽑은 환경광(PMREM). 해는 늦은 오후 남동쪽.
- 재질: Poly Haven CC0 PBR 텍스처(색·노멀·거칠기). 첫 화면은 캔버스 재질로 뜨고 텍스처가 오면 갈아 끼운다.
- PC 후처리: 주변광 차폐(GTAO) + 약한 빛번짐 + 멀티샘플. 휴대폰과 `?q=low`는 끈다.
- 정원: 바람에 흔들리는 풀잎(PC 7만·휴대폰 1.6만), 소나무·단풍·은행·느티나무, 회양목 울타리, 석등,
  방지원도 연못과 애련정, 로즈가든과 토리 동상, 먼 산.
- 실내: 방마다 벽 빛깔, 징두리 판벽·걸레받이·허리띠·천장 몰딩·문틀, 창과 커튼, 샹들리에·한지등,
  그림 조명, 카펫·가구. 그림 9점은 퍼블릭 도메인 원작 이미지(assets/CREDITS.md).

## 1단계에 들어 있는 것

- 대지: 솟을대문(문짝이 열린다) · 현판 · 꽃담 · 박석 잔디길 · 연표 이정표(1960s~2030s + 커리어 7시기) · 소나무 · 로즈가든
- 건물: 센트럴 6칸 + 양 윙 7칸 + 회랑 2, 포르티코 대리석 기둥 6개, 팔작풍 곡면 기와지붕 7개
- 채운 방 6곳: 그랜드 홀(고흐 9점) · 블루룸(책장 + 최근 읽은 책 표지 20권) · 맵룸(회전 지구본 + 다녀간 도시 핀) ·
  레드룸(블로그 최신 글 12편 가판대) · 뿌리의 방 · 가족관(가족 전용, 샘플)
- 나머지 방: '2단계에서 채웁니다' 안내판. 가족 방 문은 잠겨 있다.

## 폴더

```
index.html · *.html      2D 쪽들
3d.html                 3D: 캔버스 하나 + importmap
assets/site/            2D 공통 CSS·JS·파비콘
assets/photos/          자유 이용 사진 + credits.json
src/
  main.js               부트, 입력, 방 바뀜 처리, 렌더 루프
  core/                 engine(렌더러·자동 해상도) · router(#/room/<id>) · access(손님/가족)
  nav/                  walk(1인칭) · collide(벽 충돌)
  world/                site(대지) · building(벽·문·창·지붕) · roof(곡면 기와지붕) · materials(캔버스 재질)
  world/rooms/index.js  content/rooms/<id>.json 대로 방을 꾸민다 (전시물 종류 = BUILDERS 한 줄)
  exhibits/             frame · bookshelf · globe · newsstand · portal-door · sign
  ui3d/                 hud(화면 고정 3D 층) · panel · menu · minimap · text(한글 캔버스 글자)
content/
  house.json            방 좌표·문·야외 구역 (설계 문서 4절 표와 같다)
  rooms/<id>.json       방별 전시물
  portals.json          마지막 단계에서 열 사이트 대장
data/                   sync_sources.py 가 만드는 파생 데이터 (손으로 고치지 않는다)
assets/books/           최근 읽은 책 표지
scripts/sync_sources.py 형제 저장소·네이버 RSS → data/
```

## 데이터 갱신

```bash
python scripts/sync_sources.py              # GitHub raw + 네이버 RSS에서
python scripts/sync_sources.py --local ..   # 옆에 클론한 my-travel-map, mybookshelf에서
```

GitHub Actions(`.github/workflows/pages.yml`)가 매일 06:00 KST에 같은 일을 하고 Pages로 배포한다.
저장소 Settings → Pages → Source를 **GitHub Actions**로 한 번 설정해야 한다.

## 방 하나 더하기

1. `content/house.json`의 `rooms`에 상자 좌표를, `doors`에 문 위치를 더한다.
2. `content/rooms/<id>.json`에 전시물(`frame`·`sign`·`portal`·`bookshelf`·`globe`·`newsstand`)을 적고 `stage`를 1로.

`private/`(가족 사진 원본)은 커밋하지 않는다.

## 동적 페이지

- `content/pages.json` — 2D 페이지 맨 위 배너(페이지별)와 홈의 '집 안의 방' 카드. `assets/site/site.js`가 그린다(`scripts/make_pages_dynamic.py`로 옮김).
- 나머지 목록(책·글·도시·연표·아이디어·신앙)도 `data/`·`content/`의 JSON에서 그린다. 긴 단독 글(`simda.html`, `china-bukjunghoe.html`)만 HTML 그대로다.


## 3D 관람과 방문자 대화

- 왼쪽 **관람 안내**: 공간 소개, 방 바로가기, 8개 공간 추천 코스.
- **가볍게 보기**: `3d.html?q=low`에서 픽셀 비율 1, 그림자·후처리·안티앨리어싱 비활성화.
- 가까운 다른 캐릭터의 **몸을 클릭/터치**하면 대화창이 열립니다. 마을 주민은 준비된 안내 답변을 제공하며 실제 사람과 구분됩니다.
- 실제 접속자에게는 AES-GCM 메시지를 상대방 전용 MQTT 주제로 전송합니다. 세션별 ECDH 키를 사용하며 평문을 공개 위치·말풍선 주제에 넣지 않습니다. 공개 브로커 기반의 **익명 대화**로 신원 인증은 제공하지 않습니다. 메시지는 최대 500자, 대화별 최근 50개를 페이지 메모리에만 유지합니다. 수신·읽음 확인이나 오프라인 전달은 지원하지 않습니다.
- 방문자는 같은 브로커에 접속해야 서로 보입니다. 브로커 연결 실패 시 주민 안내는 계속 이용할 수 있습니다. 페이지가 HTTPS 또는 localhost여야 암호화 기능을 사용할 수 있습니다.
- 인물은 체형 4종, 복장 4종과 소품을 조합합니다. 소품을 기존 몸통 메시로 합치고, 멀리 있는 주민의 동작은 10Hz로 갱신합니다.

암호화 전송 검증(Node.js 24):

```bash
node --test tests/direct.test.mjs
```


## 여행 도시 둘레길

`3d.html`의 **관람 안내 → 여행 도시 둘레길** 또는 **방 바로가기 → 여행 도시 둘레길**에서 도시를 찾습니다. 서울에서의 대권거리와 방위에 따라 마을 외곽에 도시 모형이 배치되어 있으며, 모형·이름표를 누르면 방문 기간과 횟수가 열립니다. 도시 목록에서 모형 앞으로 이동할 수 있고, 각 여정 날짜는 나의 여행 지도의 해당 여정으로 연결됩니다.

- 원본: `holyjoekang/my-travel-map`의 `data/trips.json`, `places.json`, `place_aliases.json`. 현재 도시·여행지 103곳이며, 건별 여정이 없는 저장 장소도 포함합니다.
- 횟수: 원본 공개 빌드와 같은 별칭 정규화·포괄 여정 제외 규칙. 예정 여정은 방문 완료와 구분하고, 저장 장소만 있는 곳은 횟수 미집계로 표시합니다. 개별 명소 방문 사실이나 날짜를 새로 추정하지 않습니다.
- 모형: `content/travel/landmarks.json`에서 도시별 대표 풍경을 지정합니다. 명소를 축약한 상징 모형으로, 정확한 건축 복원이나 해당 명소의 실제 방문을 뜻하지 않습니다.
- 데이터 생성: `python scripts/travel_cities.py --local ..`. 기본 실행은 GitHub 원본을 사용합니다. 기존 `sync_sources.py`의 매일 동기화에도 포함됩니다. 사람 이름·비공개 메모·사진 앨범은 파생 파일에 넣지 않습니다.
- 성능: 도시당 메시 하나, 공유 재질, 추가 외부 사진·모델 다운로드 없음. 이름표는 가까운 6곳만 생성하고 멀어지면 해제합니다. 첫 화면 뒤에 나누어 만들며, 별도 동적 그림자나 도시 애니메이션은 추가하지 않습니다.
- 검증: `python -m unittest discover -s tests -p 'test_travel_cities.py' -v`.

- 배치: 서울(37.5665, 126.978)을 기준으로 가까운 도시는 안쪽, 먼 도시는 바깥쪽에 놓습니다. 거리의 제곱근을 사용해 축척을 압축하고, 밀집 지역은 방향과 간격을 조금 조정합니다. 정확한 지도가 아닌 걸어서 관람하는 배치이며 안내에 실제 직선거리(km)를 표시합니다. 기존 마을과 모형을 피하는 연결 산책길은 하나의 메시로 합칩니다.
- 산책길 검증: `node --test tests/travel-layout.test.mjs` (좌표·거리·모형 간격·길 연결·충돌 회피).

### 도시 뒤편 자연 경관

기존 반지름 520m의 원형 산 능선을 제거하고, 도시·산책길 좌표를 피해 북쪽 산맥과 숲, 동쪽 및 북서쪽 호수·폭포를 생성합니다. 산맥은 사각형 전체 지도 범위 안에 보이며 도시 입구와 길은 평지로 남깁니다. 나무 850그루는 3개 인스턴스 메시로 그립니다. 별도 그림자·반사 렌더링 없이 폭포 무늬만 가까이 있을 때 10Hz로 갱신합니다. `node --test tests/travel-nature.test.mjs`로 모든 도시와 길의 여유 공간을 검사합니다.


<!-- LIVING-AI-LAB -->
## Living AI Lab

ChatGPT·Claude와 함께 삶과 일을 업그레이드하는 개인 AI 실험장. 소개·AI 실험실·프로젝트·배움·기록의 다섯 입구에서 기존 방과 앱을 연결합니다.

콘텐츠는 content/living-lab.json, 탐색 구조는 content/site-registry.json에서 관리합니다. 변경 후 python scripts/build_living_lab.py로 페이지와 실습 자료를 생성합니다. 운영·검증 절차는 [Living AI Lab 기준](docs/living-ai-lab-principles.md)을 따릅니다.
