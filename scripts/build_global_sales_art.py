"""《AI 플러스 해외영업》 장별 장면 삽화(SVG)를 그린다.

각 장 '이 장의 이야기'의 핵심 장면 하나를 사이트 색(남색·금색·파랑)으로 단순하게 그린다.
생성물: assets/site/global-sales-art/ch01.svg … ch11.svg
설명(alt·캡션)은 scripts/global_sales_stories.py의 ART에 있다.
실행: python scripts/build_global_sales_art.py && python scripts/build_global_sales_book.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/site/global-sales-art"
W, H = 800, 400
INK, GOLD, BLUE, SKY, MUTE, PAPER, RED, GREEN, CREAM = "#14213d", "#c08a2e", "#2f6db0", "#dbe6f3", "#c3ccd7", "#f5f3ee", "#b04050", "#3f9a7a", "#fbf3e3"
FONT = "font-family=\"'Noto Sans KR',system-ui,sans-serif\""

def R(x, y, w, h, fill, rx=0, **a): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{_a(a)}/>'
def C(x, y, r, fill, **a): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"{_a(a)}/>'
def P(d, fill="none", **a): return f'<path d="{d}" fill="{fill}"{_a(a)}/>'
def L(x1, y1, x2, y2, stroke, w=2, **a): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round"{_a(a)}/>'
def T(x, y, s, size=16, fill=INK, weight=700, anchor="middle"): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {FONT}>{s}</text>'
def _a(a): return "".join(f' {k.replace("_", "-")}="{v}"' for k, v in a.items())

def person(x, y, body=INK, s=1.0, skin="#e9c9a8", hair=INK):
    """앉거나 선 사람(머리+어깨). (x,y)는 머리 중심."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + P("M-34 78 Q-34 30 0 30 Q34 30 34 78 Z", body) + C(0, 0, 22, skin) + P("M-22 -2 Q-20 -26 0 -25 Q20 -26 22 -4 Q12 -14 -4 -12 Q-16 -11 -22 -2 Z", hair) + "</g>")

def bubble(x, y, w, h, text, fill="#fff", tail="left", size=15, color=INK):
    tx = x + 24 if tail == "left" else x + w - 24
    return (R(x, y, w, h, fill, 12, stroke=MUTE, stroke_width=1.5) + P(f"M{tx - 8} {y + h} L{tx - (14 if tail == 'left' else -14)} {y + h + 16} L{tx + 8} {y + h} Z", fill, stroke=MUTE, stroke_width=1.5)
            + R(tx - 9, y + h - 2, 18, 4, fill) + T(x + w / 2, y + h / 2 + size / 3, text, size, color, 600))

def envelope(x, y, w, h, fill="#fff", flap=GOLD):
    return R(x, y, w, h, fill, 4, stroke=INK, stroke_width=2) + P(f"M{x} {y} L{x + w / 2} {y + h * .55} L{x + w} {y}", "none", stroke=flap, stroke_width=2.5)

def svg(body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><title>{title}</title>'
            + R(0, 0, W, H, PAPER) + body + "</svg>\n")

ART = {}

# 1장 · 밤 11시, 모니터 속 AI 초안과 빨간 표시
b = R(0, 300, W, 100, "#e8e2d6") + R(560, 40, 190, 130, SKY, 8)  # 창
b += C(700, 80, 22, "#fff7d6") + "".join(C(590 + i * 37, 130 - (i % 2) * 22, 2.5, "#fff") for i in range(4))
b += C(110, 80, 40, "#fff", stroke=INK, stroke_width=3) + L(110, 80, 110, 52, INK, 3) + L(110, 80, 128, 88, INK, 3) + T(110, 140, "23:00", 15)
b += R(250, 70, 300, 190, INK, 10) + R(262, 82, 276, 160, "#fff", 4) + R(375, 260, 50, 30, INK) + R(330, 288, 140, 10, INK, 4)
for i, (ok, w) in enumerate([(1, 190), (1, 150), (0, 210), (1, 170), (0, 120), (1, 200)]):
    y = 100 + i * 23
    b += R(296, y, w, 9, SKY if ok else "#f3d6db", 3) + (P(f"M276 {y + 4} l5 5 l9 -10", stroke=GREEN, stroke_width=3) if ok else T(282, y + 10, "?", 15, RED))
b += person(600, 250, BLUE, 1.0) + R(500, 298, 260, 14, GOLD, 3) + R(520, 270, 28, 30, "#fff", 4, stroke=INK, stroke_width=2) + P("M548 278 q12 2 0 14", stroke=INK, stroke_width=2)
b += bubble(590, 196, 170, 40, "출처가 어디지?", tail="left", size=15)
ART["ch01"] = b

# 2장 · 작업대의 세 칸: 프롬프트 · 프로젝트 · 에이전트
b = R(60, 280, 680, 18, GOLD, 4) + R(80, 298, 16, 80, INK) + R(704, 298, 16, 80, INK)
labels = [("프롬프트", "그 자리에서 끝"), ("프로젝트", "맥락을 이어서"), ("에이전트", "정해진 시간에 반복")]
for i, (name, sub) in enumerate(labels):
    x = 90 + i * 215
    b += R(x, 90, 190, 190, "#fff", 10, stroke=MUTE, stroke_width=2) + T(x + 95, 250, name, 19) + T(x + 95, 272, sub, 13, "#5b6676", 400)
b += R(130, 120, 110, 60, SKY, 12) + P("M150 180 l-6 18 l20 -18", SKY) + "".join(R(144, 135 + j * 14, 80 - j * 18, 6, BLUE, 3) for j in range(3))
b += P("M335 130 h40 l10 12 h70 v84 h-120 Z", "#f3e3c3", stroke=GOLD, stroke_width=2) + "".join(R(350, 160 + j * 14, 90, 6, "#fff", 3) for j in range(3)) + T(395, 125, "화동", 13, GOLD)
b += R(560, 128, 80, 66, INK, 14) + C(585, 160, 8, "#9fd3ff") + C(615, 160, 8, "#9fd3ff") + L(600, 128, 600, 110, INK, 3) + C(600, 106, 6, GOLD)
b += C(660, 120, 20, "#fff", stroke=GOLD, stroke_width=3) + L(660, 120, 660, 108, GOLD, 2.5) + L(660, 120, 669, 124, GOLD, 2.5) + T(660, 160, "07:00", 12, GOLD)
ART["ch02"] = b

# 3장 · 세 권역에서 날아온 세 통의 메일, 한 뿌리
b = ""
for (x, y, name, tag) in [(110, 70, "화북", "인센티브"), (110, 175, "화동", "가격"), (110, 280, "화남", "권역")]:
    b += C(x, y + 22, 34, SKY) + T(x, y + 28, name, 16, BLUE) + envelope(x + 70, y + 4, 70, 44) + T(x + 105, y + 66, tag, 13, "#5b6676", 500)
    b += P(f"M{x + 150} {y + 26} C{x + 260} {y + 26} 380 200 430 200", stroke=GOLD, stroke_width=2.5, stroke_dasharray="6 6")
b += R(430, 170, 120, 60, INK, 8) + T(490, 207, "같은 뿌리", 17, "#fff")
b += L(550, 200, 600, 200, INK, 3)
for i, (lab, y) in enumerate([("지리 권역 2001", 110), ("제품 예외 2006", 170), ("프로젝트 2010", 230), ("온라인 2015", 290)]):
    b += R(600, y, 160, 40, ["#e3ecf7", "#d1def0", "#bfd0e8", "#f3d6db"][i], 6) + T(680, y + 26, lab, 14, RED if i == 3 else INK)
b += P("M600 130 v180", stroke=INK, stroke_width=3)
ART["ch03"] = b

# 4장 · 돋보기 아래 두 갈래 선: 시장은 크고 우리는 줄었다
b = R(70, 50, 460, 290, "#fff", 10, stroke=MUTE, stroke_width=2) + L(110, 300, 500, 300, MUTE, 2) + L(110, 300, 110, 80, MUTE, 2)
b += P("M120 220 L210 205 L300 185 L390 168 L480 140", stroke=BLUE, stroke_width=5) + P("M120 220 L210 228 L300 248 L390 252 L480 262", stroke=GOLD, stroke_width=5)
b += T(470, 128, "시장", 15, BLUE, 700, "end") + T(470, 288, "우리", 15, GOLD, 700, "end")
b += C(290, 205, 58, "rgba(255,255,255,.35)", stroke=INK, stroke_width=8) + L(332, 247, 385, 300, INK, 14)
b += R(570, 70, 180, 250, "#fff", 10, stroke=MUTE, stroke_width=2) + T(660, 102, "리서치 목차", 16)
for i, s in enumerate(["시장 성장", "HS 세번별 수출", "현지 브랜드", "커버리지", "AS 시간", "[미확인]"]):
    b += R(592, 122 + i * 30, 16, 16, "#fff", 3, stroke=INK, stroke_width=2) + (P(f"M595 {130 + i * 30} l4 5 l8 -9", stroke=GREEN, stroke_width=3) if i < 4 else "") + T(618, 136 + i * 30, s, 14, RED if i == 5 else INK, 500, "start")
ART["ch04"] = b

# 5장 · 신축 아파트 현관마다 똑같은 저가 도어락, 경쟁 세 겹
b = R(60, 60, 330, 300, "#e3e8ef", 6) + R(60, 40, 330, 24, MUTE, 4)
for r in range(3):
    for c in range(3):
        x, y = 85 + c * 105, 85 + r * 92
        b += R(x, y, 70, 78, "#fff", 4, stroke=INK, stroke_width=2) + R(x + 48, y + 30, 12, 20, RED if (r + c) % 4 else BLUE, 3)
b += T(225, 385, "건설사 일괄 납품 · 고를 기회 없음", 14, INK, 600)
b += C(590, 200, 150, "#e9eef5") + C(590, 200, 100, "#d1def0") + C(590, 200, 52, BLUE)
b += T(590, 206, "직접", 16, "#fff") + T(590, 128, "간접", 16, GOLD) + T(590, 70, "잠재", 16, INK)
b += C(590, 200, 101, "none", stroke=GOLD, stroke_width=4, stroke_dasharray="10 8")
ART["ch05"] = b

# 6장 · 세 갈래 문 중 하나만 불이 켜졌다
b = R(0, 320, W, 80, "#e8e2d6")
for i, (lab, lit, note) in enumerate([("AS 지원 강화", True, "지금 한다"), ("2·3선 도시", False, "6/30 재검토"), ("온라인 스토어", False, "6/30 재검토")]):
    x = 110 + i * 220
    b += R(x, 90, 140, 230, CREAM if lit else "#d9dee6", 8, stroke=INK, stroke_width=3) + C(x + 116, 210, 7, GOLD if lit else "#8f9aab")
    if lit: b += P(f"M{x} 320 L{x - 40} 395 L{x + 180} 395 L{x + 140} 320 Z", "#fdf1d6")
    b += T(x + 70, 76, lab, 17, INK if lit else "#5b6676") + R(x + 20, 120, 100, 30, "#fff" if lit else "#eef1f5", 6) + T(x + 70, 141, note, 13, GREEN if lit else "#5b6676", 600)
b += P("M150 230 l22 -22 l10 10 l-22 22 Z M172 208 a14 14 0 1 1 10 10", INK) + T(180, 280, "부품·교육 공동 부담", 12, INK, 500)
ART["ch06"] = b

# 7장 · 겹쳐 그린 채널 도면과 빨간 충돌점
b = R(60, 40, 680, 320, "#1f3561", 10)
for i in range(0, 680, 40): b += L(60 + i, 40, 60 + i, 360, "#2a4677", 1)
for i in range(0, 320, 40): b += L(60, 40 + i, 740, 40 + i, "#2a4677", 1)
layers = [("① 지리 권역", "M120 100 h200 v180 h-200 Z M320 100 h200 v180 h-200 Z M520 100 h160 v180 h-160 Z", "#9fc0e8"),
          ("② 제품 예외", "M150 130 h140 v60 h-140 Z", GOLD), ("③ 프로젝트", "M260 220 C340 150 470 160 560 230", "#ffffff"), ("④ 온라인", "M110 300 C300 240 500 320 690 250", "#f3a1ae")]
for i, (lab, d, col) in enumerate(layers):
    b += P(d, stroke=col, stroke_width=3 if i else 2, stroke_dasharray="" if i != 2 else "8 6") + T(80 + i * 165, 345, lab, 14, col, 600, "start")
for (x, y) in [(320, 190), (468, 175), (520, 268), (290, 268)]:
    b += C(x, y, 11, RED, stroke="#fff", stroke_width=3)
b += T(720, 70, "충돌 4곳", 16, "#ffd9df", 700, "end")
ART["ch07"] = b

# 8장 · 가격표는 가장 높은데 저울은 가장 가볍다
b = R(0, 330, W, 70, "#e8e2d6")
for i, (name, price, keep, col) in enumerate([("A", "$100", 27.0, BLUE), ("B", "$108", 24.3, RED), ("C", "$102", 31.1, GREEN)]):
    x = 120 + i * 200
    b += P(f"M{x} 34 h90 l20 26 l-20 26 h-90 Z", "#fff", stroke=INK, stroke_width=2) + C(x + 92, 60, 5, INK) + T(x + 45, 68, f"{name} {price}", 18)
    hgt = keep * 6
    b += R(x + 15, 330 - hgt, 80, hgt, col, 6) + T(x + 55, 320 - hgt, f"${keep}", 17) + T(x + 55, 352, "실제 남는 돈", 12, "#5b6676", 500)
b += P("M665 150 h110 M720 150 v160 M675 310 h90", stroke=INK, stroke_width=4) + P("M665 150 l-18 50 h36 Z M775 150 l-18 30 h36 Z", "#fff", stroke=INK, stroke_width=2)
b += T(720, 380, "표면 1위 = 마진 꼴찌", 15, RED)
ART["ch08"] = b

# 9장 · 계약서 위 돋보기와 빨간 깃발, 날짜가 붙은 기록
b = R(90, 40, 300, 330, "#fff", 6, stroke=INK, stroke_width=2) + T(240, 80, "대리점 계약서", 20)
for i in range(8):
    b += R(120, 105 + i * 30, 240 - (i % 3) * 40, 9, "#dde3ea", 3)
b += R(115, 160, 250, 26, "#f8e1e4", 4) + R(115, 250, 250, 26, "#f8e1e4", 4) + T(372, 179, "준거법", 13, RED, 700, "start") + T(372, 269, "해지", 13, RED, 700, "start")
b += C(300, 210, 60, "rgba(219,230,243,.45)", stroke=INK, stroke_width=7) + L(342, 252, 390, 300, INK, 12)
b += L(450, 70, 450, 330, MUTE, 3)
for i, (d, s, col) in enumerate([("06월", "4회 정시 결제", GREEN), ("09-15", "지연 시작", GOLD), ("10-20", "독촉 · 무응답", GOLD), ("11-30", "미수 $172k", RED)]):
    y = 90 + i * 70
    b += C(450, y, 10, col) + T(475, y + 5, d, 14, INK, 700, "start") + T(545, y + 5, s, 14, "#45546b", 500, "start")
b += P("M640 340 v-70 l60 16 l-60 16", RED, stroke=INK, stroke_width=2) + T(670, 365, "법무 이관", 14, RED)
ART["ch09"] = b

# 10장 · 한 사람과 두 명의 AI 담당, 나머지는 아직 꺼져 있다
b = C(400, 210, 150, "#e9eef5") + person(400, 170, INK, 1.25)
bots = [(170, 110, "채널 감시자", True), (630, 110, "오케스트레이터", True), (150, 290, "", False), (650, 290, "", False), (260, 360, "", False), (540, 360, "", False)]
for x, y, lab, on in bots:
    col = BLUE if on else "#c9d1dc"
    b += R(x - 34, y - 26, 68, 52, col, 12) + C(x - 13, y - 4, 6, "#e6f2ff" if on else "#eef1f5") + C(x + 13, y - 4, 6, "#e6f2ff" if on else "#eef1f5") + L(x, y - 26, x, y - 40, col, 3) + C(x, y - 43, 4, GOLD if on else col)
    if lab: b += T(x, y + 48, lab, 14) + P(f"M{x + (40 if x < 400 else -40)} {y + 10} Q{(x + 400) / 2} {y + 70} {400 + (-60 if x < 400 else 60)} 190", stroke=GOLD, stroke_width=2.5, stroke_dasharray="6 5")
b += T(400, 300, "결정과 발송은 사람이", 15, INK)
ART["ch10"] = b

# 11장 · 13주 달력과 깃발
b = R(70, 60, 520, 280, "#fff", 10, stroke=INK, stroke_width=2) + R(70, 60, 520, 44, INK, 10) + R(70, 90, 520, 14, INK) + T(330, 90, "13주 · 매주 화요일 07–09시 회의 금지", 16, "#fff")
for i in range(14):
    x, y = 90 + (i % 7) * 70, 130 + (i // 7) * 100
    done = i < 13
    b += R(x, y, 56, 78, CREAM if i == 0 else "#f1f5fa", 6, stroke=MUTE, stroke_width=1.5) + T(x + 28, y + 24, f"{i}주", 13, "#5b6676", 600)
    if done: b += R(x + 10, y + 40, 36, 22, GOLD if i in (0, 11, 12, 13) else BLUE, 4)
b += P("M680 340 C640 260 700 200 660 120", stroke=GOLD, stroke_width=4, stroke_dasharray="2 10") + L(660, 120, 660, 40, INK, 4) + P("M660 40 l70 18 l-70 18 Z", RED)
b += T(700, 110, "경영진 보고", 15, INK, 700, "start")
ART["ch11"] = b

def main():
    from global_sales_stories import ART as META
    OUT.mkdir(parents=True, exist_ok=True)
    for k, body in ART.items():
        (OUT / f"{k}.svg").write_text(svg(body, META[k][0]), encoding="utf-8", newline="\n")
    print(f"Drew {len(ART)} chapter illustrations into {OUT.relative_to(ROOT)}")

if __name__ == "__main__":
    import sys; sys.path.insert(0, str(Path(__file__).parent)); main()
