# Joyhouse 날씨와 특집 테마

첫 화면은 한국 시간 기준으로 `content/season.json`의 첫 번째 일치하는 테마를 사용한다. 해당하는 날이 없으면 한옥 정원이 열린다. 날씨는 Open-Meteo에서 선택한 도시의 기온, 날씨 코드, 풍속, 낮과 밤을 15분마다 읽는다. 오류가 나면 시간대에 맞는 기본 하늘을 보여 주고 5분 후 다시 시도한다. 화면 아래의 날씨 버튼은 미리보기이며 ‘자동’으로 돌아갈 수 있다.

## 다음 절기 추가

하늘은 선택한 도시의 좌표와 한국 시각으로 태양 고도를 1분마다 계산한다. 고도 −6° 미만은 밤, 6° 이상은 낮, 그 사이는 새벽과 저녁으로 표현한다. 날씨 서버에 연결되지 않아도 이 시계는 작동한다.

1. `themes` 배열에 기존 항목을 복사하고 고유한 영문·숫자·하이픈 `id`를 정한다. `none`은 기본 투어용이다.
2. `name`, `eyebrow`, `title`, `homeLede`, `lede`, `gardenLabel`, `cta`를 바꾼다. `months`는 월 숫자의 배열이다. 특정 날짜만 쓰려면 `dates`에 매년 반복되는 MM-DD 문자열을 넣는다. 음력 절기는 해당 연도에 맞춰 날짜를 갱신한다.
3. `art`는 기본 한옥 풍경인 `starlight` 또는 `christmas`다. 한옥을 쓰는 경우 크리스마스 전용 `banner`, `decorations`, `village`를 빼고 시작한다. 새 조형물·효과는 `scripts/assets/weather-scene.js`와 `scripts/assets/season.js`에 추가한다. 기존 투어의 전용 장식은 `garden-entry.js`, `home-tours.js`, `hub-tour.js`에서 테마에 따라 불러온다.
4. `python scripts/build_living_lab.py`로 생성한다. `index.html#themes`에 특집과 일곱 장면이 추가된다. `index.html?season=christmas`와 `index.html?season=none`에서 각각 특별판과 일반 투어를 확인한다. 각 메뉴 및 마을의 크리스마스 장식은 주소에 `?season=christmas`를 붙일 때만 켜진다.
5. Playwright가 설치된 환경에서 `python tests/browser_weather.py`, `python tests/browser_courtyard.py`, `python tests/browser_living_lab.py`로 확인한다. 첫 번째 검사는 고정한 날짜와 예시 기상 응답을 사용한다.
