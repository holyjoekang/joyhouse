# Joyhouse 개발 연혁 및 변경 이력

기준: 2026-12-02 07:50 KST · [저장소](https://github.com/holyjoekang/joyhouse) · 기준 커밋 [`d0353a25`](https://github.com/holyjoekang/joyhouse/commit/d0353a25091d947be9305ee17c690cd176854676)

## 기록 기준

- 날짜 버전 vYYYY.MM.DD는 이 문서에서 소급 부여한 기록용 버전이며 공식 Git 태그가 아니다. 한국 표준시 기준이다.
- 중복 제거 커밋 186건: 기능·문서 등 122건, 자동 동기화 34건, PR 병합 30건. 커밋 시각과 실제 배포 시각은 다를 수 있다.
- 주요 6개 커밋의 파일 목록을 상세 API에서 확인했고, 나머지는 원문 커밋 메시지 및 diff 링크로 추적한다. 최근 100건과 이전 구간 검색을 합친 결과이며 삭제 브랜치·미커밋 작업·배포 실행 로그까지 검증한 것은 아니다. 접근 제한 자료 본문은 복제하지 않는다.

## 발전 단계

| 기간 | 단계 | 변화 |
|---|---|---|
| 10/18–19 | 집의 탄생 | 3D 기반, 2D 기본 홈페이지 전환 |
| 10/20–24 | 방의 확장 | 덕수궁풍, 아이디어 랩, 신앙·중국·비전, 야외 공간 |
| 10/25–11/05 | 지식과 일의 연결 | 스마트팜, 컨설팅, 멘토링, AI 앱 |
| 11/09–10 | 살아 있는 3D | 주민·방문자 대화, 여행 도시 둘레길 |
| 11/29–12/01 | 서비스 실험실 | 정년 시뮬레이터, LifeOn, OISO, Keep50+ |
| 12/02 | 전문 포트폴리오 | 36개 캔버스·검증, 접근성·개인정보, 가족 유산, 입체 사이트맵 |

## 날짜별 상세 기록 (최신순)

### 2026-12-06 · 홈 3D 장면 스크롤

- 첫 표지와 정원, 일곱 3D 장에서 휠을 한 번 내리면 다음 화면으로 이동한다. 트랙패드의 연속 입력은 한 번의 이동으로 처리하고, 열린 공간 메뉴는 안에서 스크롤할 수 있다.

### 2026-12-06 · 글 읽기 화면

- 유산의 방과 콘텐츠 상세 화면에 한글 고딕 본문, 기본 18px, 글자 크기 다섯 단계를 적용했다. 같은 브라우저에서 편지를 넘기거나 다른 글을 열어도 선택을 유지한다.
- 모바일 편지 본문의 좌우 여백을 16px로 조정하고, 편지·신앙 글·책의 장·실험·수업 사이의 설정 유지와 키보드 조작을 브라우저 검사에 추가했다.

### v2026.12.02 — 전문 포트폴리오·접근성·가족 기록·입체 사이트맵

- **06:54** · [`d0353a25`](https://github.com/holyjoekang/joyhouse/commit/d0353a25091d947be9305ee17c690cd176854676) — Add interactive district map and direct room navigation to sitemap
  - 변경 파일(1개, 상세 API 반환 기준): `assets/site/sitemap.js`.
- **06:54** · [`5e8341d9`](https://github.com/holyjoekang/joyhouse/commit/5e8341d9c89bac784315cb638b306b4af9b7e767) — Style sitemap as a dimensional illustrated village with connected paths
- **06:45** · [`186f84b3`](https://github.com/holyjoekang/joyhouse/commit/186f84b3c903d5a383b62a3a12ac69b19691327a) — Add legacy room with all 79 family letters and original photographs
  - 변경 파일(91개, 상세 API 반환 기준): `assets/site/family-letters.css`, `assets/site/family-letters.js`, `content/family-letters.json`, `content/letters/221730425079.json`, `content/letters/221730440487.json`, `content/letters/221730465249.json`, `content/letters/221732388497.json`, `content/letters/221734325283.json`, `content/letters/221734590546.json`, `content/letters/221735708960.json`, `content/letters/221736528952.json`, `content/letters/221737759205.json`, `content/letters/221739411539.json`, `content/letters/221739780336.json`, `content/letters/221742164494.json`, `content/letters/221742922671.json`, `content/letters/221744939213.json`, `content/letters/221746289227.json`, `content/letters/221747468874.json`, `content/letters/221748633869.json` 외 71개 (커밋 링크 참조).
- **02:22** · [`e2a9cad1`](https://github.com/holyjoekang/joyhouse/commit/e2a9cad1ade833085bd91112f5aa531cbf44fbf4) — Add watercolor visual sitemap with searchable complete page directory
- **02:09** · [`38578ca3`](https://github.com/holyjoekang/joyhouse/commit/38578ca3e2417fc23a102656b5b7f9c73967eee5) — Add flagship portfolio, practical casebook and 36-idea validation workspace
  - 변경 파일(24개, 상세 API 반환 기준): `assets/site/casebook.css`, `assets/site/casebook.js`, `assets/site/professional-links.js`, `assets/site/projects.css`, `assets/site/projects.js`, `assets/site/site.js`, `assets/site/validation.css`, `assets/site/validation.js`, `casebook.html`, `content/casebook.json`, `content/guide.json`, `content/projects.json`, `content/validation.json`, `ideas.html`, `mentoring.html`, `projects.html`, `scripts/build_casebook.py`, `scripts/build_projects.py`, `scripts/build_validation.py`, `scripts/integrate_professional_portfolio.py` 외 4개 (커밋 링크 참조).
- **01:53** · [`caac3a47`](https://github.com/holyjoekang/joyhouse/commit/caac3a47b8ca422c3fee069f6f1972710a22b06b) — Upgrade Joyhouse navigation, accessibility, privacy and deployment quality
  - 변경 파일(62개, 상세 API 반환 기준): `.github/workflows/pages.yml`, `3d.html`, `404.html`, `assets/site/guide-page.css`, `assets/site/guide-page.js`, `assets/site/hella.js`, `assets/site/idea-service.js`, `assets/site/meetings.js`, `assets/site/museo.js`, `assets/site/site.css`, `assets/site/site.js`, `blog.html`, `china-bukjunghoe.html`, `china.html`, `committee.html`, `consulting-hella.html`, `consulting-museo.html`, `content/guide.json`, `content/pages.json`, `credits.html` 외 42개 (커밋 링크 참조).
- **01:36** · [`b8c03815`](https://github.com/holyjoekang/joyhouse/commit/b8c03815e0851f39a34815d1839bd1e5382d1e41) — Standardize 36 idea canvases and add 31 service detail experiences
  - 변경 파일(16개, 상세 API 반환 기준): `assets/site/detail-nav.css`, `assets/site/detail-nav.js`, `assets/site/idea-service.css`, `assets/site/idea-service.js`, `assets/site/site.js`, `content/ideas.json`, `idea-service.html`, `ieum.html`, `keep50plus.html`, `oiso.html`, `scripts/build_idea_services.py`, `scripts/standardize_detail_navigation.py`, `scripts/standardize_idea_routes.py`, `senior-neighborhood.html`, `simda.html`, `tests/check_idea_journeys.py`.

**자동 동기화**: 06:46 [`aa4d6ccf`](https://github.com/holyjoekang/joyhouse/commit/aa4d6ccf65b8b88f7287643c8712d7e1dfbec08b) (데이터 자동 갱신 2026-12-01)

### v2026.12.01 — Keep50+ 사업 모델과 체험 포털

- **15:52** · [`5b34251c`](https://github.com/holyjoekang/joyhouse/commit/5b34251c1b1ce8404dda2a4b9771aca66a1fa4a0) — Simplify Keep50+ demo to one menu row with Idea Lab return link
- **15:48** · [`fdc2a5d5`](https://github.com/holyjoekang/joyhouse/commit/fdc2a5d5966bb8b03ce230d18e9abec19a2c1a83) — Restore Joyhouse global navigation above Keep50+ service menu
- **12:51** · [`ac9921b6`](https://github.com/holyjoekang/joyhouse/commit/ac9921b654dcb57982fef0945e6b5ec4c4b19cef) — Update Idea Lab count to 36
- **12:51** · [`7eabe492`](https://github.com/holyjoekang/joyhouse/commit/7eabe492788f40f5be51f845c7c9d8f2a5d88060) — Update Idea Lab count to 36
- **12:51** · [`ee1be6f0`](https://github.com/holyjoekang/joyhouse/commit/ee1be6f09e2147eab09c6fe1eb2a78f6601dadc6) — Update Idea Lab count to 36
- **12:51** · [`6dfcc9e7`](https://github.com/holyjoekang/joyhouse/commit/6dfcc9e7ff1d78e39b51956cfdf1eece07743cbc) — Update Idea Lab count to 36
- **12:51** · [`bf505a35`](https://github.com/holyjoekang/joyhouse/commit/bf505a353b80017f893365517a7b517a4c8ef643) — Add Keep50+ as idea 36 using existing business-model schema
- **12:50** · [`745b17ff`](https://github.com/holyjoekang/joyhouse/commit/745b17ff17ffe61fdaf2ea4e6c1a9c4ae69a38dd) — Build Keep50+ responsive eight-service concept portal

**자동 동기화**: 12:51 [`70f1985e`](https://github.com/holyjoekang/joyhouse/commit/70f1985e601e31eb29c3b25a6b3b63200203de13) (데이터 자동 갱신 2026-12-01)

### v2026.11.30 — LifeOn·OISO 및 홈페이지 디자인 실험/복원

- **08:54** · [`a60960a5`](https://github.com/holyjoekang/joyhouse/commit/a60960a5b0fc6e0f86933ea348a498ea74cfd448) — Add 100 distinct sample product photos and KRW reference prices to OISO catalog
- **08:47** · [`3ad1ba70`](https://github.com/holyjoekang/joyhouse/commit/3ad1ba70f7729ed654bb73858f0bf5c1af3fd084) — Add OISO daily 100 curated commerce and Jamsil flagship concept to Idea Lab
- **08:32** · [`7783df34`](https://github.com/holyjoekang/joyhouse/commit/7783df34ec74ac46cfe4a4ebf5c919fb101c02ec) — Harden profile reset and location-scoped map data; clarify cost and travel estimates
- **08:31** · [`dd574eb7`](https://github.com/holyjoekang/joyhouse/commit/dd574eb72fb3f03fa38211785834fce97c07af90) — Evolve 50+ neighborhood into LifeOn personal recommendation and calendar agent
- **08:07** · [`454d3a2e`](https://github.com/holyjoekang/joyhouse/commit/454d3a2e20c97f062bd888b049242a3d6f741399) — Improve senior neighborhood desktop UX, activity filters and geodesic distance rings
- **07:36** · [`b991039a`](https://github.com/holyjoekang/joyhouse/commit/b991039adfe6741e10de81e6dac6d623decd31d6) — Add accessible 50+ Three.js neighborhood map prototype to Idea Lab
- **05:47** · [`5b248b71`](https://github.com/holyjoekang/joyhouse/commit/5b248b7101e70e62c74ba88e09d0300134518fdd) — Restore homepage exactly as it was before today's design changes
  - 변경 파일(1개, 상세 API 반환 기준): `index.html`.
- **05:36** · [`21326aa5`](https://github.com/holyjoekang/joyhouse/commit/21326aa526322a2e934e0fc4143c84f8183fa66c) — Make homepage a continuous scroll with progressive content reveals
- **05:09** · [`2698b4ef`](https://github.com/holyjoekang/joyhouse/commit/2698b4ef351d0941bbff8718eb28d98f603aff34) — Keep scene text legible during background crossfades
- **05:08** · [`34d40be3`](https://github.com/holyjoekang/joyhouse/commit/34d40be306df8943d2487b870a7f50d9249d998c) — Redesign home as immersive garden-to-house-to-study scroll journey

**자동 동기화**: 11:32 [`88918cb4`](https://github.com/holyjoekang/joyhouse/commit/88918cb451e55b8bb07b12c1fc81475b69eaa596) (데이터 자동 갱신 2026-11-30) · 07:37 [`dd144971`](https://github.com/holyjoekang/joyhouse/commit/dd144971cfda3239fcad8f818874c29dc9783192) (데이터 자동 갱신 2026-11-29)

### v2026.11.29 — 정년·국민연금 시뮬레이터

- **15:45** · [`2c993b55`](https://github.com/holyjoekang/joyhouse/commit/2c993b552c8893c368c7158ada078edad62e7668) — Clarify pension contribution period and show savings in hundred-million won
- **15:43** · [`ad0023db`](https://github.com/holyjoekang/joyhouse/commit/ad0023db5c2bf162ed6deaf21532b5f80b495522) — Add retirement and pension simulator as first Studio app

**자동 동기화**: 10:55 [`fd1a97bd`](https://github.com/holyjoekang/joyhouse/commit/fd1a97bd99a440b6732a551d4e54d37cea70f2ed) (데이터 자동 갱신 2026-11-29)

### v2026.11.28 — 데이터 동기화 및 유지보수


**자동 동기화**: 12:09 [`69631bf4`](https://github.com/holyjoekang/joyhouse/commit/69631bf4e7daad0efccc95ff4ed938bd57f9b57e) (데이터 자동 갱신 2026-11-28)

### v2026.11.27 — 데이터 동기화 및 유지보수


**자동 동기화**: 12:32 [`190b8d51`](https://github.com/holyjoekang/joyhouse/commit/190b8d51d56680d3c30108e4aaa9fc1073c272d7) (데이터 자동 갱신 2026-11-27)

### v2026.11.26 — 데이터 동기화 및 유지보수


**자동 동기화**: 12:25 [`16f1c0c8`](https://github.com/holyjoekang/joyhouse/commit/16f1c0c8d2887a5603acb2afda64733f7629eabf) (데이터 자동 갱신 2026-11-26)

### v2026.11.25 — 데이터 동기화 및 유지보수


**자동 동기화**: 12:59 [`58a1632e`](https://github.com/holyjoekang/joyhouse/commit/58a1632eeab3a52fdfde625a610ec8e09a925872) (데이터 자동 갱신 2026-11-25)

### v2026.11.24 — 데이터 동기화 및 유지보수


**자동 동기화**: 14:10 [`68d87f79`](https://github.com/holyjoekang/joyhouse/commit/68d87f7962294d7ac45160e887e3c59ee54f8c59) (데이터 자동 갱신 2026-11-24)

### v2026.11.23 — 데이터 동기화 및 유지보수


**자동 동기화**: 10:27 [`9cde5266`](https://github.com/holyjoekang/joyhouse/commit/9cde52668cf8e70ad16f1331de28374c118280e6) (데이터 자동 갱신 2026-11-23)

### v2026.11.22 — 데이터 동기화 및 유지보수


**자동 동기화**: 10:02 [`48133b06`](https://github.com/holyjoekang/joyhouse/commit/48133b06bb9673c047858771c8bd73f66383dbfb) (데이터 자동 갱신 2026-11-22)

### v2026.11.21 — 데이터 동기화 및 유지보수


**자동 동기화**: 11:01 [`180fbd07`](https://github.com/holyjoekang/joyhouse/commit/180fbd0767ff537862466a1de4bd75aaf5e8e722) (데이터 자동 갱신 2026-11-21)

### v2026.11.20 — 데이터 동기화 및 유지보수


**자동 동기화**: 11:06 [`ed8e80c8`](https://github.com/holyjoekang/joyhouse/commit/ed8e80c8cd3789e9a879ecface2411dbe4e5df60) (데이터 자동 갱신 2026-11-20)

### v2026.11.19 — 데이터 동기화 및 유지보수


**자동 동기화**: 11:23 [`a513235a`](https://github.com/holyjoekang/joyhouse/commit/a513235ab0dfb2ec406624393c6a64a155290162) (데이터 자동 갱신 2026-11-19)

### v2026.11.18 — 데이터 동기화 및 유지보수


**자동 동기화**: 09:43 [`aa544a6a`](https://github.com/holyjoekang/joyhouse/commit/aa544a6aee42ec11ebce57f823b14c9461e96afd) (데이터 자동 갱신 2026-11-18)

### v2026.11.17 — 데이터 동기화 및 유지보수


**자동 동기화**: 12:30 [`fa3cab63`](https://github.com/holyjoekang/joyhouse/commit/fa3cab631d0236ae5a0a96bb0b46f334bafceff4) (데이터 자동 갱신 2026-11-17)

### v2026.11.16 — 데이터 동기화 및 유지보수


**자동 동기화**: 09:51 [`d3178ab2`](https://github.com/holyjoekang/joyhouse/commit/d3178ab2d32585da21569c51472777f69c938b8e) (데이터 자동 갱신 2026-11-16)

### v2026.11.15 — 데이터 동기화 및 유지보수


**자동 동기화**: 09:53 [`0105c953`](https://github.com/holyjoekang/joyhouse/commit/0105c95386af061b5042d81856246731832152ef) (데이터 자동 갱신 2026-11-15)

### v2026.11.14 — 데이터 동기화 및 유지보수


**자동 동기화**: 10:20 [`f4abdd99`](https://github.com/holyjoekang/joyhouse/commit/f4abdd990f5e15dddf32839b48925e104370c5ac) (데이터 자동 갱신 2026-11-14)

### v2026.11.13 — 데이터 동기화 및 유지보수


**자동 동기화**: 10:43 [`0ab33281`](https://github.com/holyjoekang/joyhouse/commit/0ab33281efc149b38ed6f7c3dd07ea02a938b0da) (데이터 자동 갱신 2026-11-13)

### v2026.11.12 — 데이터 동기화 및 유지보수


**자동 동기화**: 11:09 [`dfc6c0d9`](https://github.com/holyjoekang/joyhouse/commit/dfc6c0d96471984f6f0d6b081afa638700c257b2) (데이터 자동 갱신 2026-11-12)

### v2026.11.11 — 데이터 동기화 및 유지보수


**자동 동기화**: 10:06 [`b047be8f`](https://github.com/holyjoekang/joyhouse/commit/b047be8f45c7b52457d4ed675c55007c5b20a514) (데이터 자동 갱신 2026-11-11)

### v2026.11.10 — 여행 도시 둘레길·자연 경관

- **08:57** · [`b870230c`](https://github.com/holyjoekang/joyhouse/commit/b870230c9c9ac64fd8fbb265bf3d1bbe7f13ae24) — Add natural mountain scenery and dirt walking paths around travel cities
- **08:33** · [`61755feb`](https://github.com/holyjoekang/joyhouse/commit/61755febd219c5316d3c57766e1d0a03b01c6a2d) — Add travel cities with geographic placement and connected walking paths

**자동 동기화**: 12:17 [`5df6f860`](https://github.com/holyjoekang/joyhouse/commit/5df6f8607ba12c3f8797e75ac664e8007e4e9132) (데이터 자동 갱신 2026-11-10)

### v2026.11.09 — 3D 주민·방문자 소통·성능

- **20:52** · [`b6709b40`](https://github.com/holyjoekang/joyhouse/commit/b6709b4010ccc546748c4384fc96efb194fe140d) — Improve 3D rooms and characters with encrypted visitor chat
- **18:53** · [`8ef8279f`](https://github.com/holyjoekang/joyhouse/commit/8ef8279f9d2ef41cf7bece90edc92559799f7e2d) — 3D 집 초기 렉 줄이기: 캐릭터 부품 합치기·미리 컴파일·나눠 등장
  - 캐릭터 1명 약 32개 메시 → 7개 (정점 색 + 공용 만화풍 재질 하나), 장면 메시 1,297 → 777
  - 첫 화면 뒤 한숨 쉬고 재질을 compileAsync 로 미리 컴파일, 주민은 한 프레임에 한 명씩
  - 실시간 접속 연결은 3초 뒤에
- **18:23** · [`91b60124`](https://github.com/holyjoekang/joyhouse/commit/91b60124de84b114e5b604b0c07df0ddc0917db7) — 3D 집: 실시간 접속자끼리 서로 보이게 (공개 MQTT 브로커)
  - src/core/presence.js: 무작위 접속 번호·동네 이름표·가상 좌표·말풍선만 주고받음, 12초 무소식이면 퇴장
  - 접속자는 청록 이름표, 💬 한마디, 주민이 새 접속자를 반김, '지금 N명 접속' 표시
- **17:35** · [`90e4fce7`](https://github.com/holyjoekang/joyhouse/commit/90e4fce77cce9906150d1e2935c7cc2baf24eaec) — 3D 집 앞마당에 마을 주민 추가: 전국 각지 출신 20명 + 접속자 동네 캐릭터
  - src/world/village.js: 기본 도형으로 만든 3D 꼬마 캐릭터(만화풍 음영), 걷기·인사·말풍선·이름표
  - src/core/hometown.js: IP 기준 도시 → '서울러', 위치 허용 시 동 단위('잠실러', '판교러'), 직접 입력
  - content/villagers.json: 기본 주민 20명 (scripts/add_village.py)

**자동 동기화**: 20:52 [`d711488f`](https://github.com/holyjoekang/joyhouse/commit/d711488f5020bc585960636145ce3b246bdee8f1) (데이터 자동 갱신 2026-11-09)

### v2026.11.05 — Keep Mentor 연계

- **15:52** · [`1f31e28f`](https://github.com/holyjoekang/joyhouse/commit/1f31e28fe62c00b646ebc3ae4c278530bc2bb872) — Add Keep Mentor corner to studio page

### v2026.11.04 — 데이터 동기화 및 유지보수


**자동 동기화**: 10:07 [`6acb46da`](https://github.com/holyjoekang/joyhouse/commit/6acb46dad8d0249f9a73877b98e823d8533aeb10) (데이터 자동 갱신 2026-11-04)

### v2026.11.03 — 바로타 연계

- **21:49** · [`c35a0fde`](https://github.com/holyjoekang/joyhouse/commit/c35a0fdeff3ea08143bb91f44ef2dba4470a2098) — 작업실 '직접 만든 AI 앱' 맨 앞에 바로타(지하철 안내 웹앱) 추가
  - scripts/add_barota_app.py: oval.json 첫 모니터로 바로타를 넣고
  - 'AI 앱 N개' 문구(studio·index·pages.json)를 실제 개수 11개로 맞춘다.

**자동 동기화**: 21:50 [`00e7db37`](https://github.com/holyjoekang/joyhouse/commit/00e7db37910f14f7ed1c03d1fb3f1beac22dcda3) (데이터 자동 갱신 2026-11-03)

### v2026.11.01 — 멘토링 기록과 공개 범위 조정

- **17:36** · [`be04a680`](https://github.com/holyjoekang/joyhouse/commit/be04a6801085ac57b23159c8f5d93f2019e9497f) — 사업운영위원회 기록을 작업실 비공개 코너(committee.html)로 이동
  - 공개 미팅 기록에서 빼고 암호로 잠근 data/committee/vault.json 으로 옮김 (원본은 private/, 암호는 저장소에 없음).
  - meetings.js 에 data-vault 잠금 모드 추가, 작업실에 코너 카드 추가.
- **17:28** · [`c35a5f47`](https://github.com/holyjoekang/joyhouse/commit/c35a5f47cb2b8bb179b269f3f7bf77a54630e0d3) — 미팅 기록: 서울창경 사업운영위원회(9·10월) 심의 쟁점과 표준화 제안 추가
- **17:21** · [`18f0ccff`](https://github.com/holyjoekang/joyhouse/commit/18f0ccff1bb6ad8cfd8d555d0f5811add6f6eb64) — 미팅 기록: 협상 AI 멘토링 날짜를 2026년 5월로 수정 (일자 미상 표기 지원)
- **17:19** · [`725195ec`](https://github.com/holyjoekang/joyhouse/commit/725195ecad9967ddedf9254f34c7b4f390c6a20b) — 미팅 기록: 협상 AI 멘토링의 회사·제품·파트너 이름 익명 처리
- **17:13** · [`7b36c8c8`](https://github.com/holyjoekang/joyhouse/commit/7b36c8c8f29bb104df9d895d2dc3c8b433d40659) — 미팅 기록: NegoMate AI 자금·투자 유치 1:1 멘토링 추가
- **16:44** · [`54c5dd2c`](https://github.com/holyjoekang/joyhouse/commit/54c5dd2c235c2b40db353495b80baf9eb2c35525) — 멘토링 쪽 미팅 기록에 Keep121 모두의 창업 멘토링 1회차(10/29) 추가
  - scripts/import_keep121_session.py 가 keep121 회차 기록을 미팅 형식으로 옮기고 실명은 이니셜로 바꾼다.
- **16:08** · [`a0ba557b`](https://github.com/holyjoekang/joyhouse/commit/a0ba557b7b16cc50e36682cc1eda85a6a1f37e0e) — 미팅 기록: 실명을 이니셜로, 희망퇴직 날짜 삭제
- **16:04** · [`4c613aa1`](https://github.com/holyjoekang/joyhouse/commit/4c613aa11f1e7226d41f4652c1e4e7e540386f93) — 멘토링 쪽에 '현장 미팅 기록' 추가: 2026-11-01 엔젤투자·AI 창업·B2B·중국 대화
  - 미팅 1건 = content/meetings/*.json, scripts/build_meetings.py 가 data/mentoring/meetings.json 으로 묶고
  - assets/site/meetings.js 가 목록·리더(목차·접이식 장)·실행과제 체크리스트·누적 보드로 그린다.

### v2026.10.31 — 궁남지·올림픽공원

- **20:27** · [`1b868928`](https://github.com/holyjoekang/joyhouse/commit/1b8689282fe71c00771a5df6f3d148473f4c174d) — 맨 남쪽에 올림픽공원: 평화의 문·88호수·체조경기장·엄지손가락·조각공원·몽촌토성·나홀로나무·들꽃마루
  - 첫 화면에는 없다: 40m 안, 하늘에서 3초, 메뉴로 갈 때만 받고 한가한 틈마다 한 덩이씩 짓는다
  - 몽촌토성 둔덕과 나홀로나무 언덕은 걸어 오른다
  - 자리와 안내문은 content/olympic.json
- **20:13** · [`fde2563a`](https://github.com/holyjoekang/joyhouse/commit/fde2563a689a061209702d16c076606b81865530) — 궁남지: 연잎·연꽃을 실제 크기로 줄이고 버드나무를 늘렸다
- **20:07** · [`4c4a400e`](https://github.com/holyjoekang/joyhouse/commit/4c4a400ecdc52a6e598b8aa7250e63ebf9f8557f) — 남쪽 정원: 아바타 정원을 내리고 부여 궁남지를 들였다 (아바타 안은 기록으로 남김)
  - 둥근 못·섬 위 육모정자(포룡정)·나무다리·능수버들·연잎/연꽃·갈대
  - 둘레 연지: 논배미마다 연잎과 연꽃, 흙둑
  - 밤 조명: 청사초롱 등주, 연화등, 빛 웅덩이와 물 반영, 정자 처마 불빛 (광원 없이)
  - 3d.html?garden=souls 등으로 예전 안을 볼 수 있다

**자동 동기화**: 19:33 [`d73bc6ae`](https://github.com/holyjoekang/joyhouse/commit/d73bc6ae04780541e864b73704d94ebd21c0ddac) (데이터 자동 갱신 2026-10-31)

### v2026.10.29 — 이음브릿지·다음성장

- **06:31** · [`ecd7c458`](https://github.com/holyjoekang/joyhouse/commit/ecd7c4589a4e8ff7ea3992404c01dc5f26129794) — 아이디어 랩: 이음브릿지·다음성장 추가 (2번, 요약 카드 + ieum.html 사업계획서 전문)

**PR 병합**: 06:32 [`4c0a30b8`](https://github.com/holyjoekang/joyhouse/commit/4c0a30b88bf28535d6e31a069e9d57232112da66) (Merge pull request #30)

### v2026.10.28 — 데이터 동기화 및 유지보수


**PR 병합**: 06:15 [`ed6a64a6`](https://github.com/holyjoekang/joyhouse/commit/ed6a64a6b70b5a7ba38a9c5e55d0992455456b48) (Merge pull request #29)

**자동 동기화**: 06:13 [`2f4a19ae`](https://github.com/holyjoekang/joyhouse/commit/2f4a19aed7773917863358a1b5de60414a5a21ad) (데이터 자동 갱신 2026-10-28)

### v2026.10.27 — 멘토링 방법론과 AX 워크숍

- **06:23** · [`4c29fa4f`](https://github.com/holyjoekang/joyhouse/commit/4c29fa4f29fd9e4390de3fd30a217b4cc5615b48) — 오벌 오피스: 스타트업 멘토링 방법론 쪽 추가 (공개, 카페뮤제오 카드 아래)
  - mentoring.html + assets/site/mentoring.js·css: 출발점, 베스트 프랙티스, 6단계 모델, 진단, 60분 세션, 대표 이슈 66선(에이전트 시뮬레이션), B2B·PoC, 교차 트랙, 프로그램 설계, 기록·윤리, 원문
  - scripts/build_mentoring.py: AI-Apps startup-mentoring 산출물로 data/mentoring/mentoring.json 생성
  - scripts/add_mentoring_corner.py: 쪽·배너·작업실 카드·배포 캐시 무효화
- **06:02** · [`498a74b8`](https://github.com/holyjoekang/joyhouse/commit/498a74b893dfff4a21dcd1823e9d30b25a60b1c4) — 컨설팅 룸: 카페뮤제오 AX 워크숍 쪽 추가 (암호 잠금, 헬라코리아 아래 카드)
  - consulting-museo.html + assets/site/museo.js·css: 표지, 회사 스냅샷(DART 차트·자사몰 이미지), 결론, 에이전트 17개, 토론, 과제 순위·성장 과제, 로드맵, 원문 문서
  - scripts/build_museo_vault.py: AI-Apps 워크숍 산출물을 암호화해 data/museo/vault.json 생성
  - scripts/add_museo_corner.py: 쪽·배너·작업실 카드·사진·배포 캐시 무효화

**자동 동기화**: 06:03 [`8f000071`](https://github.com/holyjoekang/joyhouse/commit/8f0000716017dcaae07a2c7f96a79172c3a21d6c) (데이터 자동 갱신 2026-10-26)

### v2026.10.25 — 신앙·스마트팜·여행 지도

- **20:15** · [`5afe8050`](https://github.com/holyjoekang/joyhouse/commit/5afe8050febc2c9711d3ae3fe1c4f60049f2e513) — 아이디어 랩: 부여 스마트팜 토마토 업사이클 가공을 2번(심다 파트너스 다음)에 추가, 32개로
- **20:04** · [`808a6f63`](https://github.com/holyjoekang/joyhouse/commit/808a6f63c50ca4d00dc1740a20534bb15722e7cb) — 신앙: 기도제목 카드(소제목만)·연재 사이 배너, 긴 연재는 대표 11편+더보기(faith-series.html)
- **07:40** · [`6abcc5aa`](https://github.com/holyjoekang/joyhouse/commit/6abcc5aa862c2c99a7d7e20db864c8bd684a584c) — 맵룸 지도를 구글 지도로 바꾸고 베이징에서 시작하게 했다 — 여행 지도와 같이
  - 키는 my-travel-map 이 배포 때 내놓는 maps.json 에서 읽는다. 키가 없거나 막히면 예전 그림 지도를 그린다.
  - python scripts/google_map.py 로 바꿨다.
- **06:10** · [`a885d721`](https://github.com/holyjoekang/joyhouse/commit/a885d721c8d6c350cba3b6e9fca2283b31261d40) — Cache-bust blog_feed.js on blog.html when feed changes
- **06:05** · [`88c368d2`](https://github.com/holyjoekang/joyhouse/commit/88c368d282a78be2831126525c03d7b44165729e) — Refresh blog feed with latest Naver posts

**PR 병합**: 20:16 [`152867ab`](https://github.com/holyjoekang/joyhouse/commit/152867abeb60528d4394ca743ad2b5d7d8117ce9) (Merge pull request #28) · 06:11 [`7e21822a`](https://github.com/holyjoekang/joyhouse/commit/7e21822a5f5fee8702d48c7ca05d061be3eee3a9) (Merge pull request #27) · 06:06 [`989ec8b9`](https://github.com/holyjoekang/joyhouse/commit/989ec8b9beed630757c0c12c2ed4c819e26c8bfb) (Merge pull request #26)

**자동 동기화**: 06:06 [`b4123dff`](https://github.com/holyjoekang/joyhouse/commit/b4123dff54273eed4bf8fa063afa28ad360018cf) (데이터 자동 갱신 2026-10-24)

### v2026.10.24 — 세 번째 30년 비전·제작 방법·컨설팅

- **19:07** · [`bd3a1ff8`](https://github.com/holyjoekang/joyhouse/commit/bd3a1ff8209773089d3611bd1a116e858dbc6028) — 홈 방 소개에 '이 집을 지은 방법' 카드, 비전룸 뿌리 문장 수정
- **17:45** · [`636072b0`](https://github.com/holyjoekang/joyhouse/commit/636072b06e168f420b131aa61fd497db5cc09d2f) — 비전룸: 여섯 영역 카드에 반 고흐 명화 추가
- **17:43** · [`d19aaf01`](https://github.com/holyjoekang/joyhouse/commit/d19aaf01ef13cfa5900bf781584abccf89066780) — 비전룸: 가족(늘 함께하는 부부·수평의 자녀 관계)과 건강(수영·하프마라톤·토리 산책) 구체화
- **17:31** · [`7f3a32ca`](https://github.com/holyjoekang/joyhouse/commit/7f3a32ca70723056ae9d5fb101ebdc05a94eb08c) — 비전룸: 출생 1970·입사 1996.2·제3막 2027 하반기로 연도 수정
- **17:31** · [`71ea6c5f`](https://github.com/holyjoekang/joyhouse/commit/71ea6c5fed100b60cf0ed2492fbf0c0944d44c92) — 비전룸을 '세 번째 30년' 비전으로 재설계
- **15:35** · [`4b796c91`](https://github.com/holyjoekang/joyhouse/commit/4b796c9133232a4377ac3786bf0b9eb60ecedfb8) — 오벌 오피스: '이 집을 지은 방법' 코너와 making.html 하위 쪽 추가
  - AI로 사이트를 지은 절차·방법·모듈 구조와 강의·개인·중소기업
  - 서비스 확장 계획을 content/making.json 에서 R.making 이 그린다.
  - scripts/add_making_story.py 로 생성.
- **13:02** · [`1994368d`](https://github.com/holyjoekang/joyhouse/commit/1994368d1c9991bcac05805234f5aa3af0359da4) — 컨설팅 룸: 암호 변경, 암호를 코드에서 뺌
  - 잠금 파일을 새 암호로 다시 만듦
  - build_hella_vault.py: 초기 암호 기본값 삭제, HELLA_PASSWORD 또는 private/hella_password.txt(비공개)에서 읽음
- **13:00** · [`9e921c89`](https://github.com/holyjoekang/joyhouse/commit/9e921c8902e5493d7e39624cde2f806eef7c4860) — 컨설팅 룸: 네이버 조사 결과를 권고안·파이프라인·역량 진단에 반영
- **12:34** · [`0be26784`](https://github.com/holyjoekang/joyhouse/commit/0be2678463d4498c9b0e26577f47851c2bda1539) — 컨설팅 룸: 그래프·도안·사진으로 시안성 강화
  - 개요: 핵심 숫자 띠, 강점·기회·중장기 사진 카드, 3라운드 평가 깔때기
  - 통합 권고안: 단기→중기→중장기 로드맵, 시너지 순환도
  - 품목 파이프라인: 매력도 매트릭스(마진 × 점수)
  - 온라인 현황: 브랜드 검색 추이 선그래프, 후보 품목 쇼핑 클릭 막대
  - Chart.js 4.4.1, Openverse CC0 사진 5장 (fetch_photos.py, credits.json)
- **12:20** · [`6c082448`](https://github.com/holyjoekang/joyhouse/commit/6c082448d69bf065724acd2736733339d3e9e351) — 컨설팅 룸: 온라인 현황 탭 (네이버 검색어 트렌드·쇼핑 인사이트·블로그)
- **11:58** · [`76bc1136`](https://github.com/holyjoekang/joyhouse/commit/76bc1136e38657542f8a5730e309558bb4b746a5) — 컨설팅 룸: 회사 개요 갱신 (KSO, 매출, 판매망)
- **09:43** · [`4c4381d8`](https://github.com/holyjoekang/joyhouse/commit/4c4381d8ccfaec4e5ccbae24434f93dd0390934a) — 컨설팅 룸: 1차 협의 단계로 조정
  - 매일 동기화에서 잠금 파일 자동 생성 단계를 뺌 (운영 가동 전)
  - 시그널 탭은 설계 안내로, 배너·카드 문안을 1차 협의 자료로
  - 잠금 파일을 주간·월간 초안 없이 다시 만듦
- **09:37** · [`7f9c3f39`](https://github.com/holyjoekang/joyhouse/commit/7f9c3f3953e5cc6c5837b5286adcfecc3b931daa) — 오벌 오피스에 컨설팅 룸(헬라코리아) 코너 추가
  - consulting-hella.html: 암호로 잠근 운영 사이트 (개요·KPI, 통합 권고안, 품목 파이프라인, 시그널, 가정 검증, 결정, 리포트, 방법론)
  - scripts/build_hella_vault.py: AI-Apps hella-korea/ops 자료를 AES-GCM으로 잠가 data/hella/vault.json 생성 (암호는 Secrets HELLA_PASSWORD)
  - scripts/add_hella_corner.py: 쪽·배너·작업실 카드·워크플로 단계 추가
- **05:37** · [`c374cd24`](https://github.com/holyjoekang/joyhouse/commit/c374cd241828a6838ed59b9e0c11c7d03440aeb7) — 남쪽 정원 서쪽에 하회교회: 100년 된 안동 하회교회를 본뜬 작은 벽돌 예배당
  - src/world/church.js: 붉은 벽돌 박공 예배당 + 종탑(종루·뾰족 지붕·십자가) + 아치 창(밤에 켜짐), 농장 길에서 박석 길
  - content/house.json church + 야외 목록 '하회교회', 메뉴로 가면 종탑 앞
  - 안내판·문을 누르면 신앙 쪽(faith.html)으로
  - 부유섬 바위 지오메트리 NaN 경고 수정
  - scripts/hahoe_church.py 로 적용

### v2026.10.23 — 동적 페이지·정원·스마트팜·로딩 개선

- **21:05** · [`94b39efb`](https://github.com/holyjoekang/joyhouse/commit/94b39efb44bf1e508458622c788f56c44b3d5e74) — 정원: A(영혼의 나무) 바로 남쪽에 B(할렐루야 부유섬)를 나란히
  - garden.json active 목록 + layout 칸(A 북쪽, B 남쪽 — 개울 굽이 동쪽·농장 울타리 서쪽까지)
  - 부유섬은 칸 크기에 맞춰 섬 자리·숲을 좁힌다
  - python scripts/pandora_garden.py souls,floating
- **21:02** · [`23e11e89`](https://github.com/holyjoekang/joyhouse/commit/23e11e8914f412cd71f63e88833cd5bccc53642d) — 3D 첫 화면 가볍게: 하늘·땅·길·대문만 먼저, 나머지는 단계별로
  - site.stages: 본채 → 앞뜰 → 연못·개울·나무 → 북촌 → 스마트팜 → 개울 풀숲, 단계마다 무대 밖에서 컴파일 후 들임
  - 연표·방 JSON도 첫 화면 뒤에 받는다. #/room/ 주소면 본채만 먼저
  - 하늘 환경광 첫 굽기 64px(이후 128px)
  - 스마트팜·개울 풀숲이 두 번 지어지던 버그 수정(pandora_garden.py 지우기 patch)
  - scripts/fast_boot.py 로 적용
- **20:52** · [`34569a04`](https://github.com/holyjoekang/joyhouse/commit/34569a0459e1f1a37174dfd3e7b12c25a531afe8) — 정원: A안(영혼의 나무)으로 되돌림
- **20:51** · [`e4024f7d`](https://github.com/holyjoekang/joyhouse/commit/e4024f7dc4807cad350c9e400f40c695de2d7f7c) — 정원: 싱가포르 가든스 바이 더 베이 슈퍼트리 그로브로 변경
  - src/world/garden/supertrees.js: 철골 격자 나무 11그루, 수직 정원, 하늘길, 밤 빛의 쇼
  - garden.json active=supertrees, 메뉴 이름은 고른 안을 따른다 (scripts/pandora_garden.py)
- **20:43** · [`8e4dbb24`](https://github.com/holyjoekang/joyhouse/commit/8e4dbb248f9d6ec9c17f9a2c406e4b4a58846cca) — 판도라 정원: A안(영혼의 나무)으로 변경
- **20:38** · [`248169d2`](https://github.com/holyjoekang/joyhouse/commit/248169d29b0e3daffdb0e3655eb7d641f1ddba64) — 판도라 정원: B안(할렐루야 부유섬)으로 확정
- **20:30** · [`3f3b5f02`](https://github.com/holyjoekang/joyhouse/commit/3f3b5f02cbc2937b80ffeaf93c5dbf169b66eb91) — 3D: 판도라 정원(아바타풍 3안, 다가갈 때 지연 로딩) + 첫 로딩 가볍게
  - 대문 밖 남쪽 빈터에 판도라 정원: souls/floating/forest 3안, content/garden.json active 로 선택, ?garden= 로 미리보기
  - 스마트팜·개울 풀숲은 첫 프레임 뒤에, 하늘 환경광 중복 굽기 제거
  - scripts/pandora_garden.py 로 적용
- **15:05** · [`45ca916f`](https://github.com/holyjoekang/joyhouse/commit/45ca916ffdd5e7daa70f4e28c221e76b94628e77) — Update index.html
- **14:55** · [`37d2cc49`](https://github.com/holyjoekang/joyhouse/commit/37d2cc495d7cd57bfedb7a8a4d024b3e8e06e40a) — Update index.html
- **11:26** · [`76b3bb4f`](https://github.com/holyjoekang/joyhouse/commit/76b3bb4fd31323547d48604862f9d42ca6b9c2d8) — Show the live bookshelf total instead of a hard-coded 341
  - sync_sources.py now stores mybookshelf's book count in books_top20.json
  - (total) and updates the '평생 읽은 책 N권' texts; the stat boxes on index and
  - library read it via data-render=count (scripts/book_total.py).
- **11:23** · [`7aa0dd78`](https://github.com/holyjoekang/joyhouse/commit/7aa0dd788871be672ee0d76ac51f8ffc6e26572f) — Library: find covers with the same file-name rule as mybookshelf
  - Titles with commas, question marks or tildes missed their covers because the
  - sync only replaced spaces. Resynced: all 20 recent books now have covers.
- **10:52** · [`69a4aca2`](https://github.com/holyjoekang/joyhouse/commit/69a4aca210048bb994575b7b5630a2f48545b47d) — Library: versioned cover URLs so updated covers are not served from cache
  - Covers live at position-based names (assets/books/00.jpg ...); when the
  - recent-books list shifts, browsers kept the old image for the same name.
  - sync_sources.py now appends ?v=<content hash>; current data updated by
  - scripts/cover_cache_bust.py.
- **10:50** · [`42e7d225`](https://github.com/holyjoekang/joyhouse/commit/42e7d2250d0c7da48b790aee4475ff173bcb6c93) — 2D pages: page banners and home room cards from content/pages.json
  - scripts/make_pages_dynamic.py (one-time) moved the 11 page-hero banners and
  - the 10 home room cards into content/pages.json; site.js renders them via
  - data-render="hero" / "rooms". Long standalone articles stay as HTML.
- **09:08** · [`7d04a4c9`](https://github.com/holyjoekang/joyhouse/commit/7d04a4c91a68c5442d156252356a8bcb2e153f9e) — Update simda.html
- **07:53** · [`d3a94091`](https://github.com/holyjoekang/joyhouse/commit/d3a9409129b8052f0b5b88eef70cf08c33fd7d12) — Sotdae signpost at the crossroads, hanji guide boards at farm and Bukchon
  - scripts/signs_guides.py (idempotent), new src/world/signs.js:
  - sotdae-style wooden signpost at the gate crossroads; arrow boards point
  - at the real destinations (stream, Bukchon, smart farm, main house)
  - small hanji-scroll guide boards with area layout maps at the smart farm
  - and Bukchon entrances, smaller than the gate map
  - stream sign moved past the fork beside the spur path, now on posts
  - texts/positions live in house.json signposts / miniGuides
- **07:44** · [`708eb779`](https://github.com/holyjoekang/joyhouse/commit/708eb779521170461061c20f7a2f388ad7eccf50) — Smart farm greenhouses: day glass / night LED glow, walk-in door, cherry tomatoes
  - scripts/greenhouse_tomato.py (idempotent):
  - atmosphere stores the night level on scene.userData.lit
  - greenhouse glass is clear by day (no lighting), orange LED glow at night
  - open sliding door on each north gable; walls collide except the doorway
  - cherry tomato vines on high-wire rows with leaves and red/orange/green
  - trusses; aisles between rows are walkable
- **07:20** · [`7bfc3e94`](https://github.com/holyjoekang/joyhouse/commit/7bfc3e94acd677838fa034c22a54a41b38d283b9) — 3D: stone path to the smart farm, joined paths, gate map and info board
  - scripts/add_paths_guide.py (idempotent):
  - farm approach now uses the same 3 m cobblestone as the other paths,
  - runs from the gate threshold and extends west to the Bukchon alley,
  - so gate, lawn path, alley, stream spur and farm road join without gaps
  - stream path stone pattern rescaled to match
  - new src/world/guide.js: site map drawn on canvas from house.json with
  - a 'you are here' marker, plus an info board listing outdoor areas;
  - board text lives in house.json 'guide'
- **06:58** · [`4722b00d`](https://github.com/holyjoekang/joyhouse/commit/4722b00dd63b1129f32fa628be0be09839305622) — 3D: add winding stream with riverside walking path in the southwest
  - Generated by scripts/add_stream.py (idempotent): new src/world/stream.js
  - with flowing water, bank rocks, reeds, cobblestone path + spur from the
  - gate, wooden bridge, benches, garden lamps, stone lantern and trees.
  - Adds a '개울길' entry to the outdoor menu.
- **06:46** · [`ae78cc35`](https://github.com/holyjoekang/joyhouse/commit/ae78cc358bf929046aa7dbe18d587c0d5a69dd70) — Remove stray garbled file and committed pycache
- **06:43** · [`94c35260`](https://github.com/holyjoekang/joyhouse/commit/94c35260913d69f698cef277a5cf6ba2a4f24dcd) — Add CLAUDE.md with working rules (Python-driven, JS-rendered dynamic pages)
- **04:42** · [`15bb1638`](https://github.com/holyjoekang/joyhouse/commit/15bb1638a38c4ee016d9d3299cf912a1f13016c6) — 배포 워크플로가 붙이는 버전 쿼리와 겹치던 ?v=20261022 를 되돌림
  - pages.yml 이 배포 때 site.js·site.css 에 커밋 SHA를 붙이므로 HTML에는 넣지 않는다.
- **04:38** · [`204ddf3b`](https://github.com/holyjoekang/joyhouse/commit/204ddf3b94aa190e640ad58b24cdd226e73d9e92) — 캐시 때문에 새 아이디어가 안 보이던 문제 수정
  - content/*.json 을 매번 서버에 재확인(cache: no-cache)해 오래된 ideas.json 을 쓰지 않게
  - 모든 2D 페이지의 site.js·site.css 에 버전 쿼리(?v=20261022)
  - idea.html: 없는 id면 1번 아이디어로 떨어지지 않고 안내를 보여 주고, description 도 아이디어에 맞게 갱신
- **04:32** · [`5da618f9`](https://github.com/holyjoekang/joyhouse/commit/5da618f999226f0e650ce5776ae53ce90aa1eeef) — 아이디어 랩: 심다 파트너스를 1번 아이디어로 추가
  - content/ideas.json 맨 앞에 심다 파트너스(시니어·라이프) 추가, 기존 1~30번은 2~31번으로
  - simda.html: 1차 사업방향 제안서 원문 페이지, 상세 쪽 히어로에 링크(page 필드)
  - 3D 아이디어 랩 방에 카드 추가(남쪽 벽 10장), 번호 다시 매김
  - 사진 2장(Unsplash) 추가, 사이트 곳곳의 '아이디어 30'을 31로

**PR 병합**: 04:42 [`3d67126a`](https://github.com/holyjoekang/joyhouse/commit/3d67126a241586e67c36bb0762fb087713948803) (Merge pull request #25) · 04:38 [`847155cc`](https://github.com/holyjoekang/joyhouse/commit/847155cc65a07e0a52c7ae67d8228ce270a17a29) (Merge pull request #24) · 04:32 [`c811bad7`](https://github.com/holyjoekang/joyhouse/commit/c811bad7777a497a27850e269c6a8ea444307fab) (Merge pull request #23)

**자동 동기화**: 12:19 [`dbc7c332`](https://github.com/holyjoekang/joyhouse/commit/dbc7c332d5e4d08cf5ff87a4f7af1b0588860097) (데이터 자동 갱신 2026-10-23) · 11:17 [`820d4b9b`](https://github.com/holyjoekang/joyhouse/commit/820d4b9b5a06df6d8e470d8cbd7c73a803834902) (데이터 자동 갱신 2026-10-23) · 10:51 [`73f08bd7`](https://github.com/holyjoekang/joyhouse/commit/73f08bd7ba78b04e2b636c9388e755cd2b7cd657) (데이터 자동 갱신 2026-10-23)

### v2026.10.22 — 커리어 갤러리·스마트팜·북촌·환경 변화

- **20:31** · [`82d25b88`](https://github.com/holyjoekang/joyhouse/commit/82d25b88fe33c4210b34f9e1972022e07a808ca7) — 3D: 서울의 실제 시각·날씨로 하늘과 빛을 바꾸고 밤 조명·하늘에서 보기 추가
  - atmosphere.js: 위도·경도·시각으로 해 고도·방위 계산, Open-Meteo 현재 날씨(키 없음)로
  - 하늘·햇빛/달빛·환경광·안개·구름 덮개·별·비·눈·번개를 맞춤. 1분마다 해, 15분마다 날씨 갱신.
  - 점검용 ?time=21:30 ?weather=clear|cloudy|fog|rain|snow|storm
  - lights.js: 정원 가로등(청동 기둥·육각 등갓), 꽃담 등, 대문·북촌 청사초롱, 석등, 정관헌 펜던트,
  - 집 정면 투광등. 바닥 빛 웅덩이 + 카메라 가까운 등기구로 옮겨 다니는 광원 몇 개.
  - 해가 지거나 크게 흐리면 켜지고 창호·유리창·초롱이 함께 밝아진다. 밤에는 빛번짐을 키움.
  - 하늘에서 보기: B 키 또는 오른쪽 위 석판. 55m로 올라 내려다보고 R/F·휠로 높이, 벽을 넘어 이동.
  - HUD 이름판에 '서울 21:34 · 맑음 12°C' 줄, 미니맵 사진에서는 비·눈·구름·별을 뺌
- **18:54** · [`2f767b59`](https://github.com/holyjoekang/joyhouse/commit/2f767b59b0917d568081bf061d1b2f15233075bd) — 3D: 대문 밖 서쪽 언덕에 북촌 골목(지인 기업 거리) 추가
  - src/world/bukchon.js: 언덕 지형·막돌 축대·S자 박석 골목과 돌계단, 한옥 상점 5채(현판·소개 패널), 전망대, 청사초롱
  - 걷기가 언덕 높이를 따라가도록 walker에 ground 함수 추가
  - 상점 목록은 content/house.json의 street.shops에서 읽음 (Caffe Museo, HELLA KOREA + 빈 자리 3)
  - 방 바로가기 메뉴에 '북촌 골목' 추가
- **05:36** · [`afb6470d`](https://github.com/holyjoekang/joyhouse/commit/afb6470d5f076a9dfb8ea054e89545c75df37540) — 3D 스마트팜을 2ha 설계안대로 새로 배치
  - 선별·포장/출하·저온저장·관리동(북) → 박공 유리온실 6동(2열×3줄) → 양액·제어실·저수조·환경센서(남).
  - 둘레 3m 완충 녹지와 경계 말뚝, 온실을 도는 차량 동선 고리.
- **05:08** · [`be717680`](https://github.com/holyjoekang/joyhouse/commit/be7176801bf79a5b399aa9a454d2ae7e0c24bca3) — Add 100m x 200m smart farm southeast of the house
  - Control center with LED bands and weather mast, solar array, seven
  - glass greenhouse tunnels, open crop fields, a patrolling drone and a
  - fenced perimeter. A gravel road leads from the front gate; the site
  - bounds grow to include it, and it is listed under 방 바로가기.
- **04:56** · [`15dca60a`](https://github.com/holyjoekang/joyhouse/commit/15dca60aad1571a2b3ca1d05ca1f6fbdb40bb7c4) — 3D grand hall: replace benches with Hall of Fame monument
  - Gilded statue on a black-marble octagonal plinth at the room center,
  - with brass plaques for each Samsung SDS career era (data/timeline.json),
  - velvet rope stanchions, floor inlay and a spotlight.
- **04:44** · [`905e3d7d`](https://github.com/holyjoekang/joyhouse/commit/905e3d7d4b4be286f4bb88a14d888cefc12e0269) — Add Kandinsky banner images to career cards
  - Public-domain works from Wikimedia Commons, credited in credits.json.
- **04:30** · [`85981472`](https://github.com/holyjoekang/joyhouse/commit/85981472129e95f3ae8392bf5231fb0665831327) — Update Grand Hall title and intro to include the career section
- **04:24** · [`b9f8d0c2`](https://github.com/holyjoekang/joyhouse/commit/b9f8d0c287b7b2aaa41b85fbe3c064094eedb56a) — Add Samsung SDS 30-year career section to gallery page
- **04:19** · [`8bfc46f8`](https://github.com/holyjoekang/joyhouse/commit/8bfc46f81e117c611d214f1fca810c61e0e02599) — Render blog.html from Python-generated blog_feed.js
  - sync_sources.py now also writes assets/site/blog_feed.js, a standalone
  - script holding the latest Naver posts that draws into [data-naver-feed].
  - Daily CI commits it alongside data/.
- **04:11** · [`e7adda4a`](https://github.com/holyjoekang/joyhouse/commit/e7adda4a96575575f41f8c80d5760983ec364eae) — Add latest 독서노트 posts to library and refresh blog feed

**PR 병합**: 20:34 [`6774a915`](https://github.com/holyjoekang/joyhouse/commit/6774a915d2a429513dcd26f1a0388dc4a0cd5141) (Merge pull request #22) · 19:16 [`58307570`](https://github.com/holyjoekang/joyhouse/commit/5830757051fafa96957af9e25ee969ce96171173) (Merge pull request #21) · 05:37 [`0e6eaadf`](https://github.com/holyjoekang/joyhouse/commit/0e6eaadf17d94f7050db24bb1a20efaba23c8394) (Merge pull request #20) · 05:09 [`50756fdc`](https://github.com/holyjoekang/joyhouse/commit/50756fdc0b760d8222875f13d7a8c427a59dbcd8) (Merge pull request #19) · 04:57 [`543c2b71`](https://github.com/holyjoekang/joyhouse/commit/543c2b718a2d3a10850057a467edecf0eafafceb) (Merge pull request #18) · 04:45 [`1cf37cff`](https://github.com/holyjoekang/joyhouse/commit/1cf37cfff641360fc324164aac974682b25a24f3) (Merge pull request #17) · 04:26 [`c278e649`](https://github.com/holyjoekang/joyhouse/commit/c278e6498586b9907adb17f85c69cd4d5a74f84b) (Merge pull request #16) · 04:14 [`7df803d4`](https://github.com/holyjoekang/joyhouse/commit/7df803d40e07acc659e7c594a2d73957f8e014ca) (Merge pull request #15)

### v2026.10.21 — 신앙·중국관 아카이브

- **20:56** · [`a81efa54`](https://github.com/holyjoekang/joyhouse/commit/a81efa5408d082d02e24897866f05f6003082b83) — 중국관: '주재원 9년'을 '중국 생활 7년'(지역전문가 1년·주재 6년)으로 바로잡음
- **20:51** · [`6bf49bfa`](https://github.com/holyjoekang/joyhouse/commit/6bf49bfabe4ba2a78a1e9a73d479b6eb9cfbbf46) — 중국관: 블로그 칼럼 97편 아카이브 추가, 다섯 번의 중국으로 본문 갱신
  - content/china.json: 네이버 블로그 중국 글 중 직접 겪은 비즈니스·문화 글 97편, 주제 7개
  - site.js R.chinaColumns: 주제 필터 칩 + 글 목록 렌더러
  - china.html: 히어로·챕터(2002~2022-) 갱신, 칼럼 섹션 추가
  - 3D 중국관 안내판 문구 갱신
- **10:36** · [`7f258d56`](https://github.com/holyjoekang/joyhouse/commit/7f258d56281bb57841ec2c4454679bfcdea77bdd) — 중국관: 북정회 가을밤 포토 에세이 추가
  - china-bukjunghoe.html: 업로드한 포토 에세이를 독립 페이지로 옮김(원래 디자인 유지, 상단에 중국관·Joyhouse 돌아가기 띠)
  - 공개 저장소이므로 회원 실명은 성+호칭으로, 근무처·가족 거주지·총영사 실명은 일반화
  - 사진 9장을 assets/photos/china-bukjunghoe-*.webp 로 분리
  - 중국관 2D 페이지에 에세이 카드, 3D 중국관 동쪽 벽에 카드 1장
- **10:01** · [`ec8c87f0`](https://github.com/holyjoekang/joyhouse/commit/ec8c87f06b3fc79a1bc93b8b39cb7d54b854485f) — 신앙 · 성경 이야기 코너 추가: 26편 (구약 12 · 신약 10 · 요나 4)
  - Google 문서(성경 에피소드 20선, 요나 1-4, 창세기 묵상, 성경 요약 체계도)를 바탕으로 이야기 글 26편
  - 신앙 목록에 네 번째 연재 '성경 이야기'와 주제 필터, 히어로 버튼
  - 3D 신앙 방 동쪽 벽(문 좌우)에 성경 이야기 카드 4장
  - 메트로폴리탄 미술관 Open Access(CC0) 명화 25장, fetch_photos.py에 met 소스 추가
- **09:27** · [`288d3279`](https://github.com/holyjoekang/joyhouse/commit/288d32795691788e9f12f88473115e09597adb9f) — 신앙 · 쉽게 읽는 성경 확장: 주제별 묶음 글 38편 추가 (총 42편)
  - Google 문서 4건(난해 구절 50선, 쉽게 풀이, 오해 구절 기획, 원어 관용구)을 주제별로 묶어 다시 씀
  - 주제 3개: 옛말·한자어 24, 오해하기 쉬운 구절 12, 유대 생활 관용구 6
  - 목록에 주제 필터 칩, 3D 신앙 방 서쪽 벽에 '전체 보기' 카드
  - Openverse 공개 사진 37장(+기존 사진 1장)과 출처 기록
- **08:51** · [`5a1062ab`](https://github.com/holyjoekang/joyhouse/commit/5a1062ab2241a8035aaaa428c9623a92da4ab0ad) — 신앙 목록: 연재 안 주제 필터 칩 추가 (쉽게 읽는 성경 확장 준비)
- **08:26** · [`0ef78d45`](https://github.com/holyjoekang/joyhouse/commit/0ef78d45d8cabe96d8868688586f321ef43c3fa6) — 신앙 방 추가: 말씀 노트·쉽게 읽는 성경·일과 신앙 12편 (2D·3D)
  - content/faith.json: 연재 3개, 글 12편(각 1,000~1,200자, 개역개정 짧은 인용)
  - faith.html / faith-post.html, site.js 렌더러·CSS, 메뉴·푸터
  - 홈 단면도 웨스트윙을 중국관 | 신앙으로 나누고 방 카드·바로가기 추가
  - 3D: 중국관 앞 별채 '신앙' 방(문·기와지붕·전시 카드 12장)
  - 공개 사진 12장(퍼블릭 도메인 명화 3, Unsplash 9)과 출처 기록

**PR 병합**: 20:59 [`6bf95a90`](https://github.com/holyjoekang/joyhouse/commit/6bf95a9011c66f7979eb85705d8e09f08c522dde) (Merge pull request #14) · 10:36 [`98aac59b`](https://github.com/holyjoekang/joyhouse/commit/98aac59b601d625b852c947ffa76b6dcdb8a87f1) (Merge pull request #13) · 10:01 [`53fbd945`](https://github.com/holyjoekang/joyhouse/commit/53fbd945328e68cb81992aa8a074f45c7c5f333c) (Merge pull request #12) · 09:27 [`01eac644`](https://github.com/holyjoekang/joyhouse/commit/01eac6447dca720fdafac83cc9de09679f97a069) (Merge pull request #11) · 08:27 [`85f0d2d7`](https://github.com/holyjoekang/joyhouse/commit/85f0d2d73ec9b5007687626d0a38fc0a09747031) (Merge pull request #10)

### v2026.10.20 — 덕수궁 모티프·아이디어 랩 30개

- **10:07** · [`c5d80ca7`](https://github.com/holyjoekang/joyhouse/commit/c5d80ca7531ff405acab9425b1a03fe6265b51bf) — 아이디어 랩: 나머지 27개 아이디어에 '프로그램 구성' 표 추가
  - 아이디어마다 표 2개(과정·운영 흐름·상품/요금·단계별 전개·기준 등)를 넣어 30개 모두 같은 깊이로 맞춤. 금액은 추정치.
- **09:59** · [`d9f5038d`](https://github.com/holyjoekang/joyhouse/commit/d9f5038dc9f49e7fd9f402904ae544376dd1a84d) — 아이디어 랩: 8·21·27번 보완, 상세 쪽에 '프로그램 구성' 표
  - 8번 '시니어 AI 아침데미'로 구체화: 4주 생활 과제 과정, 운영 방식, 선물 수강권·동창회 수업 수익원
  - 21번 중국 구매대행: 접수→견적→구매→검수→배송 주문 흐름, 서비스 등급(5~10%), 대행 데이터로 고르는 직수입
  - 27번 AX 컨설팅: AI 활용도 진단과 6단계 AX 성장 사다리, 8주 동반 프로그램, 진단→구축 전환 수익 구조
  - 상세 쪽: 아이디어에 details가 있으면 '프로그램 구성' 표를 그림(휴대폰은 표 안에서 가로 스크롤)
  - 3D 카드 제목·설명을 대장과 맞춤
- **09:54** · [`407140c8`](https://github.com/holyjoekang/joyhouse/commit/407140c8bea2fbbfd9f9dbf6dc09b3f516515b6a) — 아이디어 랩: 창업 아이디어 30개 섹션(2D 목록·상세 + 3D 별채)
  - content/ideas.json: 개인 노트의 아이디어 30개를 같은 틀(문제·해결·고객·비즈니스 모델 캔버스 9칸·수익 구조·시장·로드맵·검증 과제·왜 나인가)로 정리. 금액은 추정치 범위, 타인·타사 정보와 가족 정보 제외
  - ideas.html(테마 5개 필터, Keep121 특별 카드), idea.html?id=…(공통 상세 틀, 같은 테마 이전/다음)
  - 메뉴·푸터·홈 방 카드·홈 단면도(이스트윙 아이디어 랩)에 연결
  - 3D: 이스트윙 앞마당 별채 '아이디어 랩'(house.json·지붕), 사진 카드 30장(ideaCard 전시물) → 누르면 상세 쪽
  - 공개 사진 60장(Unsplash 54 · Openverse CC 6), 출처는 credits.json·fetch_photos.py에 기록
- **07:42** · [`191cf247`](https://github.com/holyjoekang/joyhouse/commit/191cf2472da42f143b21c3dba10eaaad9f1df626) — 3D Joyhouse를 덕수궁풍으로: 석조전 열주랑, 정관헌 정자, 돌담길
  - 정면 포르티코를 센트럴 정면 전체 이오니아식 열주랑(12주, 볼류트·치아 장식)으로 넓힘
  - 앞뜰 오른쪽에 정관헌 정자(가는 기둥·놋쇠 주두·난간·기와지붕·찻상)와 디딤돌
  - 대문 쪽 잔디길 양옆 생울타리를 기와 얹은 돌담길로, 열주랑 자리의 앞 화단 둘 제거
  - README에 덕수궁 모티프 기록
- **07:27** · [`0706f861`](https://github.com/holyjoekang/joyhouse/commit/0706f8617ad63d5d2ce2a3d42ebee79e6ad70b01) — 홈에 덕수궁풍 Joyhouse 단면도 내비게이션 추가
  - 웨스 앤더슨식 대칭 단면도(SVG): 방을 누르면 해당 쪽으로 이동, 마우스를 올리면 설명 표시
  - 석조전 대리석 몸채 + 정관헌식 기와지붕, 이오니아 기둥, 마당의 토리
  - 휴대폰에서는 단면도 글자를 숨기고 방 바로가기 칩 표시
  - About 문구를 덕수궁(석조전·정관헌) 서사로 수정

**PR 병합**: 10:07 [`46b992e0`](https://github.com/holyjoekang/joyhouse/commit/46b992e048161e2ab4f152e66303854882775879) (Merge pull request #9) · 10:00 [`53ae1a31`](https://github.com/holyjoekang/joyhouse/commit/53ae1a3160878fc6a673cb200956e9e1f7e7db79) (Merge pull request #8) · 09:55 [`a2b4b74c`](https://github.com/holyjoekang/joyhouse/commit/a2b4b74c578cbe2e1700619656b24c5201962f42) (Merge pull request #7) · 07:47 [`93794254`](https://github.com/holyjoekang/joyhouse/commit/93794254ade605ac2aa4a734329a66009189de74) (Merge pull request #6)

### v2026.10.19 — 2D 중심으로 전환·3D 최적화

- **10:17** · [`3d24004d`](https://github.com/holyjoekang/joyhouse/commit/3d24004d09ec7209ad7db030531fe796d7836560) — PC에서 다시 열 때 로딩 화면이 멈추던 것을 고쳤다
  - 캐시에서 다시 열면 기다릴 일이 없어 무거운 작업(정원·집 짓기, 셰이더 컴파일)이 한 덩어리로 이어 붙고,
  - 그동안 브라우저가 화면을 못 그려 '3D 엔진을 받는 중'에서 멈춘 것처럼 보였다. PC는 그림자·풀잎이 많아 더 길었다.
  - 단계마다 한 프레임 쉬어 로딩 문구가 실제로 바뀌게 한다
  - 첫 화면 셰이더를 compileAsync 로 막지 않고 미리 컴파일한다
  - 실사 텍스처 자리를 1×1 자리표시 텍스처로 미리 채워, 텍스처가 와도 재컴파일하지 않는다
  - 방 전시물은 무대 밖에서 꾸미고 compileAsync 한 뒤 방에 들인다
  - 후처리는 텍스처가 자리 잡고 브라우저가 한가할 때 붙인다
  - importmap 을 modulepreload 보다 앞에 둔다(예전 브라우저 호환)
- **09:06** · [`34df7a4c`](https://github.com/holyjoekang/joyhouse/commit/34df7a4c67e8556c86ea5a1d4c2058ce77cc9bb1) — 3D 첫 로딩을 가볍게: 첫 화면은 정원만, 방은 들어설 때 차례로
  - 첫 프레임 전에 받는 양 8.1MB(118건) → 0.5MB(42건). 그림·책 표지·실내 텍스처는 첫 화면 뒤로
  - 방 꾸미기를 미룬다: 집에 다가가면 그랜드 홀, 방에 들어서면 그 방과 이웃 방 먼저, 나머지는 하나씩
  - 텍스처를 바깥/실내로 나눠 바깥 것은 첫 프레임 뒤, 실내 것은 집에 들어설 때
  - 후처리(GTAO·빛번짐) 모듈은 첫 프레임 뒤에 동적으로 불러 붙인다
  - 그림자 지도는 정지한 해에 맞춰 한 번만 그리고 대문이 열리는 동안만 다시 그린다
  - 집 배치·연표 JSON을 함께 받고, three.js·main.js 를 modulepreload
  - 충돌 판정이 나중에 들어온 가구도 보도록 같은 배열을 쓴다
  - 로딩 화면(3d.html)
- **08:02** · [`f6724a92`](https://github.com/holyjoekang/joyhouse/commit/f6724a92f438a9e73f929ed95ea97bbc55d0e5ed) — 맵룸 도시를 여행 지도와 같은 102곳으로 맞추고, 여행지 카드를 들였다
  - sync_sources.py: cities.json 을 새로 만든다. 여행 지도 build_app.py 와 같은 규칙으로
  - 방문 횟수를 세고 '여행지' 쪽과 같은 순서로 놓는다(102곳, 순서·횟수 대조 일치).
  - globe_pins.json 도 여기서 만들어 3D 지구본도 102곳이 된다.
  - travel.html: '다시 가고 싶은 곳' 상위 네 도시를 Trip.com 사진·소개 카드로,
  - '자주 간 순서'는 102곳 전체를 나라와 함께 같은 순서로
  - 홈 숫자 '다녀간 도시' 63 → 102
  - 꼬리말·설명의 '한 사람의 60년을 방 하나하나에 담은 집'을 새 메인 메시지로
- **07:50** · [`70ee3dee`](https://github.com/holyjoekang/joyhouse/commit/70ee3deee49fbc4930ceb72d667bb63213bfe3b2) — 홈 메인 메시지를 '커리어 30년, 걸어온 길과 갈 길을 담다'로 바꿨다
- **03:49** · [`54753594`](https://github.com/holyjoekang/joyhouse/commit/5475359419703a10f8d1fefc0b823f2decc4ad61) — 2D 홈페이지로 전면 개편 — 3D 집은 3d.html 하위 쪽으로
  - index.html: 히어로 슬라이드, 방 소개, 커리어 연표, 최신 글, 최근 읽은 책, 여행 지도를 담은 2D 홈
  - 방마다 2D 쪽: gallery · library · blog · travel · studio · china · vision · family · credits
  - 목록은 assets/site/site.js가 content/·data/ JSON을 읽어 그린다(매일 동기화가 그대로 반영된다)
  - 자유 이용 사진 35장: Unsplash License + Flickr CC BY(Openverse). scripts/fetch_photos.py, assets/photos/credits.json
  - 기존 3D 첫 화면은 3d.html로 옮기고 '2D 홈' 링크를 달았다. 배포 캐시 무효화도 3d.html·2D 자산에 맞췄다

**PR 병합**: 10:18 [`917a6e8c`](https://github.com/holyjoekang/joyhouse/commit/917a6e8cda1106b7b95dcf3043317fd06d6a419b) (Merge pull request #5) · 09:07 [`1d32db01`](https://github.com/holyjoekang/joyhouse/commit/1d32db017da3f9cef1ec7df888c290418fdefa60) (Merge pull request #4) · 08:02 [`f47b1ae4`](https://github.com/holyjoekang/joyhouse/commit/f47b1ae45340eec0eb9a1b7399df7c357a0c2b51) (Merge pull request #3) · 07:51 [`a3db2f0c`](https://github.com/holyjoekang/joyhouse/commit/a3db2f0c8420030639f3fd3a51936ce32842dca5) (Merge pull request #2) · 06:59 [`643eb93d`](https://github.com/holyjoekang/joyhouse/commit/643eb93d8760ba0b9122a4a28392612f6d224bcc) (Merge pull request #1)

### v2026.10.18 — 프로젝트 시작·3D 기반 구현

- **18:23** · [`46828976`](https://github.com/holyjoekang/joyhouse/commit/468289764af98f9549448cca3992975a56749a6d) — 배포마다 브라우저 캐시를 무효화한다
  - GitHub Pages는 파일을 10분 캐시한다. 코드가 여러 ES 모듈이라 일부만 새것이 되면 예전 화면이 남거나 깨진다.
  - 배포 때 src/ 를 src-<커밋>/ 로 바꾸고 index.html 의 진입점을 맞춘다. 내용 JSON은 no-cache로 읽는다.
- **18:17** · [`8b9b740a`](https://github.com/holyjoekang/joyhouse/commit/8b9b740a20f114549a585f0a97c0df125cd0e54a) — 실사 표현 강화와 사이트 연결
  - 하늘: 대기 산란 Sky + 같은 하늘에서 뽑은 환경광, 늦은 오후 해와 4096 그림자
  - 재질: Poly Haven CC0 PBR 텍스처 10종(첫 화면 뒤에 도착), PC는 GTAO·빛번짐 후처리
  - 정원: 흔들리는 풀잎, 소나무·단풍·은행·느티나무, 회양목, 석등, 방지원도 연못과 애련정,
  - 로즈가든 장미 덤불과 토리 동상, 꽃담 기와, 먼 산
  - 실내: 방별 벽 빛깔, 징두리·걸레받이·몰딩·문틀, 창과 커튼, 샹들리에·한지등, 우물반자,
  - 카펫·가구, 고흐 원작 9점(퍼블릭 도메인)과 그림 조명
  - 바깥: 기단·코니스·층 띠, 바깥벽 판정을 세 점으로 고쳐 회랑 기단이 방에 들어오던 문제 수정
  - 사이트 연결: 포털 정보 판에 들어가기/새 탭 단추, 같은 출처는 집 안 화면(iframe), 나머지는 새 탭
  - (서재·여행 지도·블로그·Keep121·여행 일정표·네이버 원문·AI-Apps 소스·AI Studio)
  - 새로 채운 방: 오벌 오피스(AI-Apps 작업실 모니터 10대), 비전룸(Keep121 포스터 7장), 중국관
  - 방에 들어가면 들어온 문 안쪽에 선다
- **17:12** · [`f9401c5b`](https://github.com/holyjoekang/joyhouse/commit/f9401c5ba6dd6a97e44c814c0d65dcbfb71a449c) — Joyhouse 1단계 뼈대: 한옥 혼합 외관, 방 6곳, 3D UI, 데이터 동기화
  - 솟을대문·꽃담·박석 잔디길·연표 이정표·로즈가든, 센트럴 + 양 윙 + 회랑, 곡면 기와지붕
  - 그랜드 홀(고흐 9점), 블루룸(책장·표지 20권), 맵룸(지구본·도시 핀), 레드룸(블로그 가판대), 가족 방 2곳(잠금)
  - 화면 UI는 모두 three.js: 이름판, 방 바로가기 석판, 3D 정보 판, 미니맵
  - scripts/sync_sources.py: my-travel-map·mybookshelf·네이버 RSS → data/
  - GitHub Actions: 매일 06:00 KST 동기화 후 Pages 배포
- **17:10** · [`a3266a20`](https://github.com/holyjoekang/joyhouse/commit/a3266a20d45e6be81f06e63bd884c7dd50e18758) — Initial commit

## 설계 결정·되돌림

- 10/19: 2D를 기본 입구로 변경, 3D 투어 유지.
- 10/23: 캐시 및 초기 로딩 개선, 배포 버전 쿼리 충돌 수정, 정원 디자인 실험.
- 10/31: 판도라 대신 궁남지 도입; 기존 디자인 기록 유지.
- 11/30: 자연→집→서재 스크롤형 홈 실험 후 같은 날 기존 홈 복원.
- 12/01: Keep50+ 체험 상단의 중복 메뉴 제거, 아이디어 랩 복귀 링크 유지.
- 12/02: 가족 유산 자료 추가, 3D 방문자 공유 선택, 브라우저 암호 저장 제거. 공개 저장소에서 진정한 접근통제가 필요한 자료는 별도 인증 설계가 필요하다.

## 다음 발전 방향 (제안)

[전문 검토 및 업그레이드 제안](docs/joyhouse-professional-review-2026-12-02.md): 대표 사업 3개 집중, 검증 가능한 사례집, 아이디어 검증 대장, 앱 운영 현황, 개별 서비스 차별화, 검색·성능 측정, 서버 측 인증·권한 검토. 일정과 성과를 확정하지 않는다.

## 유지관리 원칙

새 기능마다 일자 버전에 무엇/왜/어떻게/영향/검증/커밋 링크를 기록한다. 자동 동기화, 실험, 되돌림, 보류를 구분한다. README의 현재 개요도 검토한다.
