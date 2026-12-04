"""Add the contact / collaboration page (contact.html) and link it everywhere.

Data: content/profile.json -> "contact". Rendering: living-lab.js `contact` route, static fallback by build_living_lab.py.
Idempotent; anchors must exist exactly once or the script stops.
Run: python scripts/add_contact_page.py && python scripts/build_living_lab.py
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
EMAIL = "joekang@naver.com"


def read(p): return (ROOT / p).read_text(encoding="utf-8")
def write(p, s): (ROOT / p).write_text(s, encoding="utf-8", newline="\n")


def replace_once(path, old, new, done_marker=None):
    s = read(path)
    if (done_marker or new) in s: return
    if s.count(old) != 1: raise SystemExit(f"{path}: anchor not found exactly once: {old[:70]!r}")
    write(path, s.replace(old, new))


def profile():
    p = json.loads(read("content/profile.json"))
    p["contact"] = {
        "email": EMAIL,
        "title": "함께 이야기해요",
        "lead": "해외·중국 사업, 스타트업, AI 활용에 관한 질문과 협업 제안을 이메일로 받습니다. 토리아빠가 직접 읽고 답합니다.",
        "topics": [
            {"id": "global", "title": "해외·중국 사업개발 상담", "text": "해외 진출, 중국 시장, 현지 법인 운영에서 막힌 질문을 함께 정리합니다.", "subject": "[Joyhouse] 해외·중국 사업 상담"},
            {"id": "mentoring", "title": "스타트업 멘토링", "text": "창업 아이디어와 사업 모델, 다음 검증 과제를 함께 점검합니다.", "subject": "[Joyhouse] 스타트업 멘토링", "more": "mentoring.html"},
            {"id": "ai", "title": "AI 실무 워크숍·강연", "text": "ChatGPT·Claude로 일과 삶을 바꾸는 실습형 수업을 함께 설계합니다.", "subject": "[Joyhouse] AI 워크숍·강연", "more": "learn.html"},
            {"id": "other", "title": "그 밖의 이야기", "text": "책, 여행, 다음 30년에 관한 이야기도 반갑습니다.", "subject": "[Joyhouse] 안부와 제안"}
        ],
        "checklist": ["어떤 분이신지(소속·역할)", "지금 풀고 싶은 문제", "이미 해 본 것과 자료", "원하는 형식과 시기"],
        "note": "답장 시점은 일정에 따라 달라질 수 있습니다. 첫 메일에는 영업 비밀이나 개인정보를 넣지 말아 주세요. 보내신 내용은 답장 외의 목적으로 쓰지 않습니다."
    }
    actions = [a for a in p["actions"] if a["href"] != "contact.html"]
    actions.insert(1, {"href": "contact.html", "label": "연락·협업 제안"})
    p["actions"] = actions
    write("content/profile.json", json.dumps(p, ensure_ascii=False, indent=2) + "\n")


def registry():
    r = json.loads(read("content/site-registry.json"))
    if not any(pg["href"] == "contact.html" for pg in r["pages"]):
        i = next(i for i, pg in enumerate(r["pages"]) if pg["href"] == "about.html")
        r["pages"].insert(i + 1, {"href": "contact.html", "title": "연락·협업 제안", "group": "about", "summary": "사업 상담, 멘토링, AI 워크숍·강연 제안을 이메일로 받습니다"})
    sub = r["subnavigation"]["about.html"]
    if ["contact.html", "연락·협업"] not in sub:
        sub.insert(1, ["contact.html", "연락·협업"])
    write("content/site-registry.json", json.dumps(r, ensure_ascii=False, indent=2) + "\n")


def builder():
    path = "scripts/build_living_lab.py"
    replace_once(path, ''' "updates.html": ("updates",''', ''' "contact.html": ("contact", "연락·협업 제안 · Joyhouse", "해외·중국 사업 상담, 스타트업 멘토링, AI 워크숍·강연 제안을 토리아빠(Joe Kang)에게 이메일로 보내 주세요."),
 "updates.html": ("updates",''')
    # JSON-LD email + ContactPage
    replace_once(path, '''"sameAs":profile["sameAs"],"knowsAbout":profile["knowsAbout"]}''',
                 '''"sameAs":profile["sameAs"],"knowsAbout":profile["knowsAbout"],"email":"mailto:"+profile["contact"]["email"]}''')
    replace_once(path, '''  ld=json_ld(profile,page) if page in ("home","about") else ""''',
                 '''  ld=json_ld(profile,page) if page in ("home","about","contact") else ""''')
    replace_once(path, ''' graph=[person,site] if page=="home" else [person,{"@type":"ProfilePage","url":BASE+"about.html","mainEntity":{"@id":BASE+"#person"}}]''',
                 ''' graph=[person,site] if page=="home" else [person,{"@type":"ContactPage" if page=="contact" else "ProfilePage","url":BASE+page+".html","mainEntity":{"@id":BASE+"#person"}}]''')
    # Static no-JS fallback: the address must work without JavaScript.
    replace_once(path, '''<p>{escape(description)}</p>
<nav aria-label="콘텐츠 바로가기">''', '''<p>{escape(description)}</p>{contact_fallback(profile) if page=="contact" else ""}
<nav aria-label="콘텐츠 바로가기">''')
    replace_once(path, '''def generate_pages(data,registry):''', '''def contact_fallback(profile):
 c=profile["contact"]
 return '<p><a class="lab-button" href="mailto:'+escape(c["email"],quote=True)+'">'+escape(c["email"])+'</a></p>'

def generate_pages(data,registry):''')
    # Shared footer (site.js) and home footer.
    replace_once(path, '''<li><a href="about.html">토리아빠 소개</a></li><li><a href="journal.html">기록의 방</a></li>''',
                 '''<li><a href="about.html">토리아빠 소개</a></li><li><a href="contact.html">연락·협업 제안</a></li><li><a href="journal.html">기록의 방</a></li>''')
    replace_once("scripts/courtyard_home.py", '''<nav aria-label="추가 안내"><a href="updates.html">변경 기록</a>''',
                 '''<nav aria-label="추가 안내"><a href="contact.html">연락·협업</a><a href="updates.html">변경 기록</a>''')


def renderer():
    path = "assets/site/living-lab.js"
    replace_once(path, '''function updates() {''', '''async function contact() {
  const c=(await getJSON("content/profile.json")).contact;
  const mail=(subject)=>"mailto:"+c.email+"?subject="+encodeURIComponent(subject);
  root.innerHTML=heading("CONTACT · WORK TOGETHER",c.title,c.lead)+
  '<section class="lab-contact-primary"><a class="lab-button" href="'+esc(mail("[Joyhouse] 문의"))+'">이메일 보내기</a><p class="lab-contact-address">'+esc(c.email)+' <button type="button" class="lab-button secondary" id="copy-email">주소 복사</button></p><p id="copy-email-status" role="status" aria-live="polite"></p></section>'+
  '<section class="lab-section">'+sectionHead("TOPICS","이런 이야기를 나눕니다")+'<div class="lab-contact-topics">'+c.topics.map(t=>'<article><h3>'+esc(t.title)+'</h3><p>'+esc(t.text)+'</p><div class="lab-card-actions"><a class="lab-link" href="'+esc(mail(t.subject))+'">이 주제로 메일 쓰기 →</a>'+(t.more?link(t.more,"먼저 살펴보기"):"")+'</div></article>').join("")+'</div></section>'+
  '<section class="lab-section lab-tinted">'+sectionHead("BEFORE YOU WRITE","메일에 담아 주시면 좋은 것")+'<ol class="lab-contact-checklist">'+c.checklist.map(x=>'<li>'+esc(x)+'</li>').join("")+'</ol>'+notice(c.note)+'</section>';
  document.getElementById("copy-email").addEventListener("click",async()=>{const s=document.getElementById("copy-email-status");try{await navigator.clipboard.writeText(c.email);s.textContent="주소를 복사했습니다.";}catch{s.textContent="자동 복사를 사용할 수 없습니다. 주소를 직접 선택해 복사해 주세요.";}});
}
function updates() {''')
    replace_once(path, "const routes={home,work,journal,lab,experiment,learn,lesson,about,updates,search};",
                 "const routes={home,work,journal,lab,experiment,learn,lesson,about,contact,updates,search};")
    # About page: add a contact action next to the blog link.
    replace_once(path, '''<div class="lab-actions">'+link("https://blog.naver.com/joekang","블로그에서 만나기","lab-button secondary")''',
                 '''<div class="lab-actions">'+link("contact.html","연락·협업 제안","lab-button")+link("https://blog.naver.com/joekang","블로그에서 만나기","lab-button secondary")''')
    css = "assets/site/living-lab.css"
    s = read(css)
    if "lab-contact-topics" not in s:
        write(css, s.rstrip("\n") + "\n/* contact page */\n" + """.lab-contact-primary{display:flex;flex-wrap:wrap;align-items:center;gap:14px 24px;margin:0 0 8px}
.lab-contact-address{margin:0;font-size:1.1rem;font-weight:700;display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.lab-contact-topics{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px}
.lab-contact-topics article{border:1px solid #d7ddd6;border-radius:8px;padding:22px;background:#fff}
.lab-contact-topics h3{margin:0 0 8px}.lab-contact-checklist{padding-left:1.3em;line-height:1.9}
""")


def main():
    profile(); registry(); builder(); renderer()
    print("Contact page wired: profile.json, site-registry.json, builder, living-lab.js route.")


if __name__ == "__main__":
    main()
