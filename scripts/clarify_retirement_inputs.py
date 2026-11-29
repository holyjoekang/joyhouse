"""Clarify contribution-period reference and use 10-million-won savings units."""
from pathlib import Path

path = Path(__file__).resolve().parents[1] / 'retirement-bridge.htm'
text = path.read_text(encoding='utf-8')
changes = [
 ('예상 총 국민연금 가입기간 (년)', '연금 수급 전 최종 예상 가입기간 (년)'),
 ('id="years" type="number" value="25" min="0" max="60" required>', 'id="years" type="number" value="25" min="0" max="60" aria-describedby="yearsHelp" required><p id="yearsHelp" class="hint">현재까지 인정된 가입기간 + 앞으로 납부할 예상 기간의 합계입니다. 은퇴 시 납부를 마치면 은퇴 시점의 총기간을, 이후 임의계속가입 등을 계획하면 그 기간까지 포함하세요. 연금 수급 전까지 납부 없이 기다리는 기간은 제외합니다. 이 값은 최소 10년 요건 확인에만 사용하며, 수급 시점을 바꾸어도 자동 조정되지 않습니다.</p>'),
 ('공백에 쓸 준비자금 (만원)</label><input id="savings" type="number" value="5000" min="0" max="10000000" required>', '공백에 쓸 준비자금 (1천만원 단위)</label><input id="savings" type="number" value="5" min="0" max="10000" step="1" aria-describedby="savingsHelp savingsAmount" required><output id="savingsAmount" for="savings" class="big" style="display:block;font-size:24px" aria-live="polite">0.5억원</output><small id="savingsHelp">1 입력 = 1천만원 · 10 입력 = 1억원<br>고용 종료 후 소득 공백에 사용할 총자금입니다.</small>'),
 ("function update(){let b=", "function update(){const rawSavings=$('savings').value,savingsUnits=Number(rawSavings);$('savingsAmount').textContent=rawSavings!==''&&Number.isInteger(savingsUnits)&&savingsUnits>=0&&savingsUnits<=10000?(savingsUnits/10).toLocaleString('ko-KR',{maximumFractionDigits:1})+'억원':'1천만원 단위의 0~10,000 정수를 입력하세요';let b="),
 ("s=+$('savings').value,ok=", "s=+$('savings').value*1000,ok="),
 ("['가입기간 년',t.years]", "['수급 전 최종 예상 가입기간 년',t.years]"),
 ("['준비자금 만원',t.s]", "['준비자금 천만원',t.s/1000],['준비자금 억원',t.s/10000],['준비자금 만원',t.s]")
]
for old,new in changes:
    if new in text:
        continue
    if text.count(old) != 1:
        raise SystemExit('Expected exactly one replacement: '+old[:65])
    text = text.replace(old,new,1)
path.write_text(text,encoding='utf-8')
print('Updated period guidance, savings units, live won display and CSV units.')
