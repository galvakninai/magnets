# build.py - magnet "סיימתי" (06/12): the 5 rules from the carousel, Hebrew + English, copy per rule + copy all.
# Look matched to the carousel (IPO editorial: paper bg, white page, TA fonts, red = problem, green = rules).
# Fonts are taken from ../tashkif/index.html (already embedded there). Writes index.html next to this file.
import os, re, html
D = os.path.dirname(os.path.abspath(__file__))
T = open(os.path.join(D, '..', 'tashkif', 'index.html')).read()
FONTS = '\n'.join(l for l in re.findall(r"@font-face\{[^}]*\}", T) if re.search(r"'TA (BrutB|Modern|ModernB)'", l))
assert FONTS.count('@font-face') == 3, FONTS.count('@font-face')

# Hebrew = Gal's locked text from the carousel (COPY-v5-gal.md). English = faithful translation of it.
RULES = [
 dict(h='קודם בודקים. אחר כך משנים.', m='קודם בודקים.',
  he='לפני כל פעולת כתיבה במערכת קיימת, בדוק את כל הרכיבים הרלוונטיים. מנע כפילויות ודריסה של מידע קיים.',
  en='Before any write to an existing system, check every relevant component. Prevent duplicates and overwriting existing data.',
  g='פחות כפילויות, פחות תקלות ופחות פגיעה בעבודה שכבר בוצעה.'),
 dict(h='מגדירים הצלחה לפני שמתחילים.', m='מגדירים הצלחה',
  he='לפני תחילת המשימה, הגדר תנאי הצלחה מדידים וניתנים לאימות. בדוק כל תנאי לפני דיווח על השלמת המשימה.',
  en='Before starting the task, define success conditions that are measurable and verifiable. Check every condition before reporting the task as complete.',
  g='במקום לקבל ״הכול נראה טוב״, אני מקבל תוצאות שאפשר לאמת.'),
 dict(h='אותה תקלה? שיטת בדיקה אחרת.', m='שיטת בדיקה אחרת.',
  he='כאשר תיקון לא פתר את התקלה, חקור את מקור הבעיה. אם אותה גישה נכשלה פעמיים, עבור לגישה אחרת.',
  en='When a fix did not solve the problem, investigate the root cause. If the same approach has failed twice, switch to a different approach.',
  g='פחות ניסוי וטעייה, פחות בזבוז טוקנים ופחות זמן על אותה תקלה.'),
 dict(h='בודקים את מה שהלקוח רואה.', m='מה שהלקוח רואה.',
  he='לפני דיווח על סיום משימה במערכת פעילה, אמת את התוצאה בסביבה שבה המשתמש פועל ובדוק את הפעולה המבוקשת בפועל.',
  en='Before reporting a task in a live system as done, verify the result in the environment the user actually works in, and test the requested action for real.',
  g='בדיקה של חוויית המשתמש בפועל, ולא רק של הקוד שמאחוריה.'),
 dict(h='הבדיקה היא חלק מהמשימה.', m='הבדיקה',
  he='בצע בעצמך את כל הבדיקות שביכולתך לבצע. הצג תוצאות שניתנות לאימות וציין במפורש מה לא הצלחת לבדוק.',
  en='Run every check you are able to run yourself. Show results that can be verified, and state explicitly what you could not check.',
  g='פחות עבודה ידנית ודיווח מדויק יותר על מצב המשימה.'),
]
HEAD = {'he': '## כללי אימות לפני ״סיימתי״', 'en': '## Verification rules before "done"'}

def e(s): return html.escape(s, quote=False)
def head(r):
    h = e(r['h']); m = e(r['m']); assert m in h, r['m']
    return h.replace(m, '<mark>%s</mark>' % m, 1)

cards = ''
for i, r in enumerate(RULES, 1):
    cards += '''<article class="rule" style="--i:%d">
<div class="rn"><span class="no">%d</span><span class="of">מתוך 5</span></div>
<h3>%s</h3>
<div class="ins"><p class="t he" id="r%dhe">%s</p><p class="t en" dir="ltr" lang="en" id="r%den">%s</p>
<button class="cp" data-k="%d" type="button"><span class="lb">העתקה</span><i class="tk" aria-hidden="true">✓</i></button></div>
<p class="gain"><b>מה מרוויחים:</b> %s</p></article>\n''' % (i, i, head(r), i, e(r['he']), i, e(r['en']), i, e(r['g']))

QM = '<span class="qm">״</span>'
cards = cards.replace('<p class="gain">', '<p class="gain">', 1)
import re as _re
cards = _re.sub(r'(<h3>.*?</h3>|<p class="gain">.*?</p>)', lambda m: m.group(0).replace('״', QM), cards)
ALL_HE = HEAD['he'] + '\n' + '\n'.join('%d. %s' % (i, r['he']) for i, r in enumerate(RULES, 1))
ALL_EN = HEAD['en'] + '\n' + '\n'.join('%d. %s' % (i, r['en']) for i, r in enumerate(RULES, 1))

TITLE = '״סיימתי״ זה דיווח. לא הוכחה.'
DESC = '5 כללי עבודה ל-CLAUDE.md, בעברית ובאנגלית, מוכנים להעתקה. כדי ש-Claude יבדוק את התוצאה לפני שהוא אומר סיימתי.'
URL = 'https://galvakninai.github.io/magnets/siyamti/'

page = '''<!doctype html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#E9E7E3"><title>%(title)s</title><meta name="description" content="%(desc)s">
<meta property="og:title" content="%(title)s"><meta property="og:description" content="%(desc)s"><meta property="og:url" content="%(url)s">
<meta property="og:type" content="website"><meta property="og:image" content="%(url)sog.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<style>%(fonts)s
:root{--bg:#E9E7E3;--page:#FFFFFF;--ink:#151515;--body:#454545;--mute:#7A7A7A;--card:#F4F2EE;--line:#E4E1DB;--ok:#16A34A;--okd:#0F7A36;--okmark:#A9E5BC;--bad:#DC2F24;--badmark:#FFB0A8}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);font-family:'TA Modern',sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased;-webkit-tap-highlight-color:transparent;font-size:18px;line-height:1.5}
b,strong{font-family:'TA ModernB';font-weight:normal}
.wrap{max-width:720px;margin:0 auto;padding:18px 14px 40px}
.sheet{background:var(--page);box-shadow:0 24px 50px rgba(0,0,0,.07);padding:22px 22px 30px}
.top{display:flex;justify-content:space-between;align-items:center;color:var(--mute);font-size:15px;padding-bottom:14px;border-bottom:2px solid var(--line)}
.qm{font-family:'TA Modern',Heebo,sans-serif}
h1 .qm{font-family:'TA Modern',sans-serif;font-weight:700}
.top bdi{direction:ltr;font-family:'TA ModernB';color:var(--ink);letter-spacing:.02em}
h1{font-family:'TA BrutB';font-weight:normal;font-size:clamp(38px,10.4vw,70px);line-height:1.02;margin:26px 0 16px;text-wrap:balance}
mark{color:inherit;background:linear-gradient(var(--okmark),var(--okmark)) no-repeat 100%% 58%% / 0%% 84%%;padding:0 4px;-webkit-box-decoration-break:clone;box-decoration-break:clone;animation:mk .7s cubic-bezier(.2,.7,.2,1) forwards}
h1 mark{animation-delay:.25s}
@keyframes mk{to{background-size:100%% 84%%}}
.lede{font-size:clamp(19px,4.6vw,23px);color:var(--body);max-width:34em}
.lede s{text-decoration:none;background:linear-gradient(var(--badmark),var(--badmark)) no-repeat 0 60%% / 100%% 70%%;padding:0 3px;color:var(--ink)}
.bar{position:sticky;top:0;z-index:5;margin:26px -22px 0;padding:12px 22px;background:rgba(255,255,255,.94);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);border-bottom:2px solid var(--line);display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.seg{display:inline-flex;border:2px solid var(--ink)}
.seg button{font:inherit;font-family:'TA ModernB';font-size:17px;padding:8px 16px;border:0;background:transparent;color:var(--ink);cursor:pointer;min-height:44px}
.seg button[aria-pressed=true]{background:var(--ink);color:#fff}
.all{font:inherit;font-family:'TA ModernB';font-size:17px;padding:10px 18px;min-height:44px;border:2px solid var(--ok);background:var(--ok);color:#fff;cursor:pointer;margin-inline-start:auto;display:inline-flex;gap:8px;align-items:center}
.all.done{background:var(--okd);border-color:var(--okd)}
.rules{display:grid;gap:18px;margin-top:22px}
.rule{border-top:2px solid var(--ink);padding-top:14px;opacity:0;transform:translateY(14px);animation:in .55s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:calc(.45s + var(--i) * .08s)}
@keyframes in{to{opacity:1;transform:none}}
.rn{display:flex;align-items:baseline;gap:8px;color:var(--mute);font-size:15px}
.rn .no{font-family:'TA BrutB';font-size:30px;line-height:1;color:var(--ink)}
.rule h3{font-family:'TA BrutB';font-weight:normal;font-size:clamp(25px,6.4vw,36px);line-height:1.1;margin:8px 0 12px;text-wrap:balance}
.rule h3 mark{animation:none;background-size:100%% 84%%}
.ins{background:var(--card);padding:16px 16px 14px;display:grid;gap:12px}
.ins .t{font-family:'TA ModernB';font-size:clamp(18px,4.5vw,21px);line-height:1.5;color:var(--ink)}
.ins .t.en{font-family:Georgia,'Times New Roman',serif;font-weight:400;text-align:left;line-height:1.55}
body.l-en .ins .t.he, body:not(.l-en) .ins .t.en{display:none}
.cp{justify-self:start;font:inherit;font-family:'TA ModernB';font-size:16px;min-height:44px;padding:8px 16px;border:2px solid var(--ink);background:var(--page);color:var(--ink);cursor:pointer;display:inline-flex;gap:8px;align-items:center}
.cp .tk,.all .tk{font-style:normal;display:none}
.cp.done{border-color:var(--ok);color:var(--okd)}
.cp.done .tk,.all.done .tk{display:inline}
.gain{margin-top:10px;font-size:17px;color:var(--body)}
.gain b{color:var(--ink)}
.how{margin-top:30px;background:var(--ink);color:#fff;padding:20px 20px 22px}
.how h2{font-family:'TA BrutB';font-weight:normal;font-size:clamp(24px,6vw,32px);line-height:1.1;margin-bottom:10px}
.how p{color:#D8D6D2;font-size:17px}
.how code{font-family:ui-monospace,Menlo,monospace;font-size:15px;background:rgba(255,255,255,.12);padding:1px 6px;direction:ltr;unicode-bidi:isolate}
.how .all{margin:16px 0 0;background:var(--okmark);border-color:var(--okmark);color:var(--ink)}
.how .all.done{background:#fff;border-color:#fff}
[data-signup-here]{margin-top:26px}
footer.sign{padding:26px 4px 6px;font-family:'TA ModernB';font-size:17px;display:flex;justify-content:space-between;align-items:center;color:var(--ink)}
footer.sign a{color:var(--ink);text-decoration:underline;text-underline-offset:4px}
/* signup strip, direction C (paper), Gal 06/12 */.vk-su{--vk-gold:#16A34A!important;margin:34px 0 10px!important}
.vk-su .vk-in{border-radius:0!important}
.vk-su form{border-radius:0!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
.vk-su input[type=text],.vk-su input[type=email],.vk-su .vk-go{border-radius:0!important;font-family:'TA Modern',sans-serif!important}
.vk-su .vk-cp b{font-family:'TA BrutB',sans-serif!important;font-weight:normal!important;letter-spacing:0}
.vk-su .vk-go{font-family:'TA ModernB',sans-serif!important;font-weight:normal!important}

/* C - נייר: רקע כרטיס ההוראה, גל בצבע על פס מרקר, כותרת מסומנת בירוק */
.vk-su{color:#151515!important}
.vk-su .vk-in{background:#F4F2EE!important;border-top:2px solid #151515}
.vk-su .vk-bg::after{right:0!important;left:0!important;top:auto!important;bottom:0;width:auto!important;height:10px!important;background:#16A34A!important;border-radius:0}
.vk-su img.vk-cut{filter:drop-shadow(0 8px 14px rgba(21,21,21,.12))!important}
.vk-su .vk-cp b{color:#151515!important;display:inline!important;background:linear-gradient(#A9E5BC,#A9E5BC) no-repeat 0 60%%/100%% 80%%;padding:0 4px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.vk-su .vk-cp span{color:#454545!important;margin-top:6px!important}
.vk-su form{background:#fff!important;border:0!important}
.vk-su input[type=text],.vk-su input[type=email]{background:#F4F2EE!important}
.vk-su .vk-go{background:#16A34A!important;color:#fff!important}
.vk-su .vk-ok{color:#454545!important}.vk-su .vk-msg{color:#DC2F24!important}.vk-su .vk-done{color:#151515!important}
@media (min-width:700px){.sheet{padding:34px 44px 40px}.bar{margin:30px -44px 0;padding:14px 44px}}
@media (prefers-reduced-motion:reduce){mark,.rule{animation:none!important}mark{background-size:100%% 84%%}.rule{opacity:1;transform:none}}
</style></head><body>
<main class="wrap"><div class="sheet">
<div class="top"><span>מהקרוסלה <span class="qm">״</span>סיימתי<span class="qm">״</span></span><bdi>VAKNIN.AI</bdi></div>
<h1><span class="qm">״</span>סיימתי<span class="qm">״</span> זה דיווח. <mark>לא הוכחה.</mark></h1>
<p class="lede">חמשת הכללים שהכנסתי ל-<bdi>CLAUDE.md</bdi>, כדי ש-<bdi>Claude</bdi> יבדוק את <b>התוצאה</b> ולא רק את <s>הקוד</s>. בעברית ובאנגלית, מוכנים להעתקה.</p>
<div class="bar" role="group" aria-label="שפה והעתקה">
<div class="seg"><button type="button" data-l="he" aria-pressed="true">עברית</button><button type="button" data-l="en" aria-pressed="false">English</button></div>
<button class="all" type="button"><span class="lb">העתקת כל 5 הכללים</span><i class="tk" aria-hidden="true">✓</i></button>
</div>
<section class="rules">
%(cards)s</section>
<section class="how"><h2>איפה מדביקים?</h2>
<p>בסוף הקובץ <code>CLAUDE.md</code> שבתיקיית הפרויקט, או ב-<code>~/.claude/CLAUDE.md</code> כדי שהכללים יחולו על כל הפרויקטים. <bdi>Claude Code</bdi> קורא את הקובץ הזה בתחילת כל שיחה.</p>
<button class="all" type="button"><span class="lb">העתקת כל 5 הכללים</span><i class="tk" aria-hidden="true">✓</i></button></section>
<div data-signup-here></div>
<footer class="sign"><span>גל · <bdi>vaknin.ai</bdi></span><a href="https://www.instagram.com/vaknin.ai/" rel="noopener">לאינסטגרם</a></footer>
</div></main>
<textarea id="all-he" hidden>%(allhe)s</textarea><textarea id="all-en" hidden>%(allen)s</textarea>
<script>(function(){"use strict";
var L="he";
document.querySelectorAll(".seg button").forEach(function(b){b.addEventListener("click",function(){L=b.dataset.l;document.body.classList.toggle("l-en",L==="en");
document.querySelectorAll(".seg button").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")});
document.querySelectorAll(".all .lb").forEach(function(s){s.textContent=L==="en"?"Copy all 5 rules":"העתקת כל 5 הכללים"});
document.querySelectorAll(".cp .lb").forEach(function(s){s.textContent=L==="en"?"Copy":"העתקה"})})});
function put(txt,el){if(navigator.clipboard&&window.isSecureContext){return navigator.clipboard.writeText(txt).then(function(){return true},function(){return old(txt)})}return Promise.resolve(old(txt))}
function old(txt){var t=document.createElement("textarea");t.value=txt;t.setAttribute("readonly","");t.style.position="fixed";t.style.opacity="0";document.body.appendChild(t);t.select();var ok=false;try{ok=document.execCommand("copy")}catch(e){}document.body.removeChild(t);return ok}
function flash(b,ok){var s=b.querySelector(".lb"),o=s.textContent;s.textContent=ok?(L==="en"?"Copied":"הועתק"):(L==="en"?"Select and copy manually":"לא הצליח, סמנו והעתיקו ידנית");b.classList.toggle("done",ok);setTimeout(function(){s.textContent=o;b.classList.remove("done")},1800)}
document.querySelectorAll(".cp").forEach(function(b){b.addEventListener("click",function(){var el=document.getElementById("r"+b.dataset.k+L);put(el.textContent,el).then(function(ok){flash(b,ok)})})});
document.querySelectorAll(".all").forEach(function(b){b.addEventListener("click",function(){put(document.getElementById("all-"+L).value).then(function(ok){flash(b,ok)})})});
})();</script>
<script src="../_shared/signup.js" defer></script>
<script>document.addEventListener('DOMContentLoaded',function(){var i=document.querySelector('.vk-cut');if(i)i.src='gal-cut-siyamti.png'});</script>
</body></html>''' % dict(title=e(TITLE), desc=e(DESC), url=URL, fonts=FONTS, cards=cards, allhe=e(ALL_HE), allen=e(ALL_EN))

assert chr(8212) not in page and chr(8211) not in page
open(os.path.join(D, 'index.html'), 'w').write(page)
print('ok', len(page))
