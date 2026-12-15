# Builds 3 design options for the Skydive guide magnet from ONE shared content block.
# Content: only from VIDEO-QUEUE/skydive/FACTS.md (15/12/2026).
import pathlib
OUT = pathlib.Path(__file__).parent

KEY = lambda *k: '<span class=keys>' + '<span class=plus>+</span>'.join(f'<kbd>{x}</kbd>' for x in k) + '</span>'

CONTENT = f"""
<header class=hero>
  <div class=hero-in>
    <figure class=cover><img src="../../cover.jpg" width=810 height=1080 alt="גל ורובוט ליד מחשב נייד, והכיתוב: העובד החדש שלי, Skydive" fetchpriority=high></figure>
    <p class=by>מדריך עצמאי של גל, <bdi>vaknin.ai</bdi></p>
    <h1>מדריך הפעלה ל-<bdi>Skydive</bdi></h1>
    <p class=lede>מה צריך, איך מפעילים, אילו הרשאות לתת, קיצורי המקלדת, וכמה שעות בשבוע יש לכם בכל מנוי.</p>
  </div>
</header>

<main>
<section id=need class=card>
  <div class=bar><i></i><i></i><i></i><span>לפני שמתחילים</span></div>
  <div class=body>
  <h2>מה צריך</h2>
  <ul class=checks>
    <li><b>מק</b> עם אפליקציית <bdi>ChatGPT</bdi> למחשב. אין גרסת ווב, <bdi>iOS</bdi> או אנדרואיד. לפי <bdi>OpenAI</bdi>, גרסת <bdi>Windows</bdi> בדרך.</li>
    <li><b>מנוי <bdi>Pro</bdi></b> (<bdi>100</bdi>, <bdi>200</bdi> או <bdi>500</bdi>) מחוץ ל-<bdi>EEA</bdi>, בריטניה ושוויץ, <b>או מנוי <bdi>Business Premium</bdi></b> בכל מקום.</li>
    <li class=no>במנויי <bdi>Plus</bdi> ו-<bdi>Business Standard</bdi> הוא לא זמין.</li>
  </ul>
  </div>
</section>

<section id=start class=card>
  <div class=bar><i></i><i></i><i></i><span>הפעלה</span></div>
  <div class=body>
  <h2>הפעלה בארבעה צעדים</h2>
  <ol class=steps>
    <li><b>מעדכנים</b> את אפליקציית <bdi>ChatGPT</bdi> במק לגרסה האחרונה.</li>
    <li><b>מוצאים</b> את <bdi>Skydive</bdi> בתחתית הסרגל הצדדי, ליד הפרופיל שלכם.</li>
    <li><b>מאשרים</b> את ההרשאות שהוא מבקש (הסעיף הבא).</li>
    <li><b>זוכרים</b> את קיצור ברירת המחדל: {KEY('Control','Space')}</li>
  </ol>
  </div>
</section>

<section id=perm class=card>
  <div class=bar><i></i><i></i><i></i><span>הרשאות</span></div>
  <div class=body>
  <h2>אילו הרשאות לתת</h2>
  <p class=note><bdi>Skydive</bdi> מבקש שלוש הרשאות במק. המיקרופון הוא רשות.</p>
  <ul class=perms>
    <li><span class=pn><bdi>Screen Recording</bdi></span><span class=pd>הקלטת מסך</span></li>
    <li><span class=pn><bdi>Accessibility</bdi></span><span class=pd>נגישות</span></li>
    <li><span class=pn>מיקרופון</span><span class=pd>רשות</span></li>
  </ul>
  </div>
</section>

<section id=keys class=card>
  <div class=bar><i></i><i></i><i></i><span>קיצורי מקלדת</span></div>
  <div class=body>
  <h2>קיצורי המקלדת</h2>
  <dl class=kbd-list>
    <div><dt>{KEY('Control','Space')}</dt><dd>קיצור ברירת המחדל של <bdi>Skydive</bdi></dd></div>
    <div><dt>{KEY('Command','D')}</dt><dd>מעבר בין קול להקלדה, באותה שיחה</dd></div>
    <div><dt>{KEY('Esc')} <span class=x2>פעמיים, בתוך שנייה</span></dt><dd>עצירה. אפשר גם ללחוץ <bdi>Stop</bdi></dd></div>
  </dl>
  <p class=note>ובכל רגע, הזזת העכבר מחזירה לכם את השליטה.</p>
  </div>
</section>

<section id=hours class=card>
  <div class=bar><i></i><i></i><i></i><span>שעות בשבוע</span></div>
  <div class=body>
  <h2>כמה שעות בשבוע יש לכם</h2>
  <table class=hours>
    <thead><tr><th>מנוי</th><th>שעות בשבוע</th></tr></thead>
    <tbody>
      <tr><td><bdi>Pro 100</bdi></td><td><b>5</b></td></tr>
      <tr><td><bdi>Pro 200</bdi></td><td><b>10</b></td></tr>
      <tr><td><bdi>Pro 500</bdi></td><td><b>25</b><small>במצב <bdi>Fastest</bdi>: <bdi>2.7</bdi></small></td></tr>
      <tr><td><bdi>Business Premium</bdi></td><td><b>5</b></td></tr>
    </tbody>
  </table>
  <p class=warn><b>מה מוריד מהן:</b> המספרים נכונים רק אם <bdi>Skydive</bdi> מקבל את כל המכסה. המכסה משותפת עם <bdi>ChatGPT Work</bdi> ו-<bdi>Codex</bdi>, אז כל שימוש בהם מוריד מהשעות. ומצב <bdi>Fastest</bdi> שורף אותן מהר יותר: ב-<bdi>Pro 500</bdi> השעות יורדות מ-<bdi>25</bdi> ל-<bdi>2.7</bdi> בלבד.</p>
  </div>
</section>

<section id=try class=card>
  <div class=bar><i></i><i></i><i></i><span>5 משימות</span></div>
  <div class=body>
  <h2>5 משימות ראשונות לנסות</h2>
  <p class=note>כולן מתוך ריל ההשקה של <bdi>OpenAI</bdi>, שם דיברו איתו באנגלית. "this" ו-"that" מתייחסים למה שפתוח אצלכם על המסך. לחיצה מעתיקה את המשפט.</p>
  <ol class=tasks>
    <li><span class=td>להציג את היומן</span><button class=cp data-t="Let me see my calendar."><bdi lang=en>Let me see my calendar.</bdi></button></li>
    <li><span class=td>להפוך מתכון לרשימת מצרכים</span><button class=cp data-t="Can you read this recipe and make it a list with all the ingredients?"><bdi lang=en>Can you read this recipe and make it a list with all the ingredients?</bdi></button></li>
    <li><span class=td>לפתוח את המייל</span><button class=cp data-t="Can you open up my email?"><bdi lang=en>Can you open up my email?</bdi></button></li>
    <li><span class=td>להניח מסלול על מפת גבהים</span><button class=cp data-t="Can you overlay this on top of that elevation map?"><bdi lang=en>Can you overlay this on top of that elevation map?</bdi></button></li>
    <li><span class=td>הקלטת מסך של שלוש שניות, ואז לצרף אותה לתשובה במייל</span><button class=cp data-t="Take this and make a three-second screen recording. And then attach it to a reply to Kate's email."><bdi lang=en>Take this and make a three-second screen recording. And then attach it to a reply to Kate's email.</bdi></button></li>
  </ol>
  </div>
</section>

<section id=privacy class=card>
  <div class=bar><i></i><i></i><i></i><span>פרטיות</span></div>
  <div class=body>
  <h2>מה כדאי לדעת על פרטיות</h2>
  <ul class=checks>
    <li>לפי <bdi>OpenAI</bdi>, וידאו ואודיו מ-<bdi>Skydive</bdi> לא נשמרים ולא משמשים לאימון.</li>
    <li>אם בדיקת בטיחות מסמנת משהו, עלולים להישמר תמליל, תקציר טקסט של המסך ורישום של הפעולות.</li>
    <li>לפני שליחת הודעה או מחיקה לצמיתות, הוא עוצר לכמה שניות.</li>
  </ul>
  </div>
</section>
</main>

<footer class=foot>
  <p>המדריך עצמאי, ו-<bdi>OpenAI</bdi> לא קשורים אליו. הנתונים מהמקורות הרשמיים, נכון ל-<bdi>15/12/2026</bdi>, ומשפטי הדוגמה מריל ההשקה הרשמי. המקורות:
  <a href="https://openai.com/index/meet-skydive/" rel=noopener>הבלוג של <bdi>OpenAI</bdi></a> ו<a href="https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac" rel=noopener>דף העזרה</a>.</p>
  <p class=sig>גל, <bdi>vaknin.ai</bdi></p>
</footer>
"""

JS = """<p class=sr aria-live=polite id=live></p><script>
{const live=document.getElementById('live');
function fb(t){const a=document.createElement('textarea');a.value=t;a.setAttribute('readonly','');a.style.cssText='position:fixed;top:0;opacity:0';document.body.appendChild(a);a.select();a.setSelectionRange(0,t.length);let ok=false;try{ok=document.execCommand('copy')}catch(e){}a.remove();return ok}
document.querySelectorAll('.cp').forEach(b=>b.addEventListener('click',async()=>{
 let ok=false;try{await navigator.clipboard.writeText(b.dataset.t);ok=true}catch(e){ok=fb(b.dataset.t)}
 b.dataset.msg=ok?'הועתק':'לא הצלחתי להעתיק. לחצו לחיצה ארוכה על המשפט';b.classList.add('ok');live.textContent=b.dataset.msg;
 setTimeout(()=>b.classList.remove('ok'),ok?1400:4000)}))}
</script>"""

BASE = """*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:20px}
body{direction:rtl;-webkit-font-smoothing:antialiased;overflow-x:hidden}
bdi{unicode-bidi:isolate;white-space:nowrap}
.cp bdi{white-space:normal}
a{color:inherit}
:focus-visible{outline:3px solid var(--focus);outline-offset:3px;border-radius:8px}
main{display:grid;gap:var(--gap);padding:0 18px 40px;max-width:720px;margin:0 auto}
h1{text-wrap:balance}h2{text-wrap:balance}
ul,ol{list-style:none}
.checks li{position:relative;padding-inline-start:30px;margin-top:12px}
.checks li:before{content:"";position:absolute;inset-inline-start:0;top:.45em;width:16px;height:16px;border-radius:50%;background:var(--ok)}
.checks li.no:before{background:var(--nobg);box-shadow:inset 0 0 0 2px var(--no)}
.steps{counter-reset:s}
.steps li{counter-increment:s;position:relative;padding-inline-start:46px;margin-top:16px;min-height:34px}
.steps li:before{content:counter(s);position:absolute;inset-inline-start:0;top:-2px;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;font-weight:700}
.keys{display:inline-flex;align-items:center;gap:4px;direction:ltr;white-space:nowrap;vertical-align:middle}
kbd{font:600 14px/1 var(--latin);padding:7px 10px;border-radius:8px;min-width:30px;text-align:center}
.plus{opacity:.6;font-size:13px}
.perms li{display:grid;gap:2px;padding:14px 0;border-bottom:1px solid var(--line)}
.perms li:last-child{border:0}
.pn{font-weight:700}.pd{grid-column:1;opacity:.8;font-size:15px}
.tag{grid-row:1/3;grid-column:2;align-self:center;font-size:13px;font-weight:700;padding:5px 12px;border-radius:999px}
.kbd-list div{display:flex;flex-direction:column;gap:6px;padding:14px 0;border-bottom:1px solid var(--line)}
.kbd-list div:last-child{border:0}
.x2,.mouse{font-weight:700;font-size:15px}
.hours{width:100%;border-collapse:collapse;margin-top:6px}
.hours th{text-align:start;font-size:14px;font-weight:600;opacity:.75;padding:8px 0}
.hours td{padding:12px 0;border-top:1px solid var(--line)}
.hours td b{font-size:22px}
.hours td:first-child{width:58%;padding-inline-end:12px}
.hours small{display:block;font-size:14px;opacity:.8}
.warn{margin-top:16px;padding:14px 16px;border-radius:14px;font-size:15px}
.note{font-size:15px;opacity:.85;margin-bottom:6px}
.tasks{display:grid;gap:12px;margin-top:10px}
.tasks li{display:grid;gap:8px}
.td{font-weight:600}
.cp{all:unset;cursor:pointer;direction:ltr;text-align:left;font:500 15px/1.45 var(--latin);padding:12px 14px;border-radius:12px;min-height:44px;box-sizing:border-box;transition:transform .15s,background .2s}
.cp:active{transform:scale(.98)}
.cp:focus-visible{outline:3px solid var(--focus);outline-offset:3px}
.cp.ok{position:relative}.cp.ok:after{content:attr(data-msg);position:absolute;top:-10px;left:12px;font:700 12px Heebo;padding:3px 8px;border-radius:999px;background:var(--ok);color:#06231a}
.cover{margin:0 auto 26px;width:min(100%,400px);aspect-ratio:3/4;border-radius:22px;overflow:hidden}
.cover img{width:100%;height:100%;object-fit:cover;display:block}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.foot{max-width:720px;margin:0 auto;padding:10px 22px 56px;font-size:14px;text-align:center}
.foot p+p{margin-top:8px}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
"""

THEMES = {
# A: macOS desktop - pastel iridescent wallpaper, white glass windows with traffic lights
'A': ("שולחן עבודה", "#d9ecf5", "https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;600;700;800&family=Inter:wght@500;600&display=swap", """
:root{--latin:Inter,Heebo,sans-serif;--focus:#5b6cff;--ok:#3ccf9b;--no:#e0567a;--nobg:#fff;--line:rgba(30,40,80,.1);--gap:18px}
body{font:400 17px/1.6 Heebo,sans-serif;color:#17203a;background:#cfe3f3}
body:before{content:"";position:fixed;inset:-20%;z-index:-1;background:
 radial-gradient(40% 35% at 15% 10%,#8fe0ea 0,transparent 70%),radial-gradient(45% 40% at 90% 20%,#c9b6f7 0,transparent 70%),
 radial-gradient(45% 40% at 20% 75%,#ffc9a8 0,transparent 70%),radial-gradient(50% 45% at 85% 85%,#9fd0ff 0,transparent 70%),#e8eef9;
 filter:saturate(1.1);animation:drift 22s ease-in-out infinite alternate}
@keyframes drift{to{transform:translate(4%,-3%) rotate(4deg)}}
.hero{padding:64px 22px 34px;text-align:center}
.by{font-weight:600;font-size:15px;color:#3b4766}
h1{font-weight:800;font-size:clamp(38px,10vw,64px);line-height:1.05;letter-spacing:-.02em;margin-top:14px}
h1 bdi{font-family:Inter;letter-spacing:-.04em}
.lede{max-width:520px;margin:16px auto 0;font-size:18px;color:#2c3757}
.hero{padding-top:28px}.cover{box-shadow:0 30px 60px -24px rgba(40,60,120,.55);border:6px solid rgba(255,255,255,.85)}
.toc a{background:rgba(255,255,255,.62);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border:1px solid rgba(255,255,255,.9);color:#17203a}
.card{background:rgba(255,255,255,.78);-webkit-backdrop-filter:blur(20px) saturate(1.4);backdrop-filter:blur(20px) saturate(1.4);border:1px solid rgba(255,255,255,.95);border-radius:16px;box-shadow:0 20px 50px -20px rgba(40,60,120,.35);overflow:hidden}
.bar{display:flex;align-items:center;gap:7px;height:38px;padding:0 14px;background:rgba(245,247,252,.9);border-bottom:1px solid var(--line);direction:ltr}
.bar i{width:12px;height:12px;border-radius:50%;background:#ff5f57}.bar i:nth-child(2){background:#febc2e}.bar i:nth-child(3){background:#28c840}
.bar span{flex:1;text-align:center;font-size:13px;font-weight:600;color:#5a6482;margin-right:45px;direction:rtl}
.body{padding:20px 20px 24px}
h2{font-size:24px;font-weight:800;margin-bottom:6px}
.steps li:before{background:linear-gradient(135deg,#7fd6e6,#b9a4f3);color:#fff}
kbd{background:#fff;border:1px solid #d5dbea;box-shadow:0 2px 0 #c7cee0;color:#17203a}
.tag{background:#eef0f6;color:#3b4766}.tag.must{background:#17203a;color:#fff}
.warn{background:linear-gradient(135deg,rgba(255,201,168,.45),rgba(201,182,247,.45))}
.cp{background:#f3f5fb;border:1px solid #e1e6f2;color:#17203a}.cp:hover{background:#e9eefa}
.foot{color:#2c3757}
.checks li{padding-inline-start:0}.checks li:before{display:none}
.checks li{padding-bottom:12px;border-bottom:1px solid var(--line)}.checks li:last-child{border:0;padding-bottom:0}
.checks li.no{color:#8a2340}
.steps li{padding-inline-start:30px}.steps li:before{background:none;color:#5b6cff;width:auto;height:auto;font-size:20px;font-weight:800;top:-1px;display:block}
.tag,.tag.must{background:none;padding:0;border-radius:0;font-size:14px;color:#5a6482}.tag.must{color:#17203a}
.warn{background:#f4f6fb;border-radius:10px}
.cp.ok:after{position:static;display:block;background:none;color:#17663f;padding:4px 0 0;font:600 13px Heebo;text-align:right;direction:rtl}
"""),
# B: morning light - warm cream editorial, big numerals, gradient only as a thin sun band
'B': ("אור בוקר", "#f6efe5", "https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700;900&family=Heebo:wght@400;500;600;700&family=Inter:wght@500;600&display=swap", """
:root{--latin:Inter,Heebo,sans-serif;--focus:#c06a32;--ok:#7bbf8e;--no:#c4553e;--nobg:#f6efe5;--line:rgba(90,60,30,.16);--gap:0}
body{font:400 17px/1.65 Heebo,sans-serif;color:#2a2118;background:#f6efe5}
.hero{position:relative;padding:70px 24px 40px;text-align:start;max-width:720px;margin:0 auto}
.hero:before{content:"";position:absolute;top:0;inset-inline:0;height:6px;background:linear-gradient(90deg,#8fe0ea,#c9b6f7,#ffc9a8)}
.by{font-weight:600;font-size:14px;letter-spacing:.04em;color:#8a6a4c}
h1{font:900 clamp(42px,11vw,72px)/1 'Frank Ruhl Libre',serif;margin-top:16px;color:#2a2118}
h1 bdi{font-family:Inter;font-weight:600;letter-spacing:-.045em;background:linear-gradient(100deg,#3fb3c8,#8a6fe0 55%,#f08a5d);-webkit-background-clip:text;background-clip:text;color:transparent}
.lede{margin-top:18px;font-size:19px;color:#4a3b2d;max-width:520px}
.toc{justify-content:flex-start}
.hero{padding-top:34px}.cover{margin-inline:0;border-radius:6px;box-shadow:0 24px 50px -28px rgba(90,60,30,.6)}
.toc a{border:1px solid var(--line);color:#4a3b2d;background:#fbf7f1}
main{counter-reset:sec;padding:0 24px 30px}
.card{counter-increment:sec;position:relative;padding:34px 0 30px;border-top:1px solid var(--line)}
.bar{display:flex;align-items:baseline;gap:12px;margin-bottom:6px}
.bar i{display:none}
.bar:before{content:"0" counter(sec);font:700 46px/1 'Frank Ruhl Libre',serif;color:#d9a77c}
.bar span{font-size:13px;font-weight:700;letter-spacing:.08em;color:#8a6a4c}
h2{font:700 28px/1.2 'Frank Ruhl Libre',serif;margin-bottom:8px}
.steps li:before{background:#2a2118;color:#f6efe5}
kbd{background:#fffaf3;border:1px solid #d9c7b1;box-shadow:0 2px 0 #d9c7b1;color:#2a2118}
.tag{background:#efe4d4;color:#6b4f35}.tag.must{background:#c06a32;color:#fff}
.hours td b{font-family:'Frank Ruhl Libre',serif;font-size:28px}
.warn{background:#fbe9db;border-inline-start:4px solid #f08a5d;border-radius:4px 14px 14px 4px}
.cp{background:#fffaf3;border:1px solid #e3d3bf;color:#2a2118}.cp:hover{background:#fff3e4}
.foot{color:#6b5640;border-top:1px solid var(--line);padding-top:26px}
"""),
# C: the orb - black, glowing wireframe sphere, iridescent-edged cards
'C': ("הכדור", "#05060b", "https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;600;700;800&family=Inter:wght@500;600;700&display=swap", """
:root{--latin:Inter,Heebo,sans-serif;--focus:#b9a4ff;--ok:#5fe3c0;--no:#ff7a9c;--nobg:transparent;--line:rgba(200,190,255,.14);--gap:16px}
body{font:400 17px/1.6 Heebo,sans-serif;color:#eef0ff;background:#05060b}
.hero{position:relative;padding:40px 22px 30px;text-align:center;overflow:hidden}
.hero canvas{position:absolute;top:-6%;left:50%;transform:translateX(-50%);width:min(130vw,640px);aspect-ratio:1;opacity:.75;pointer-events:none}
.hero-in{position:relative}.cover{position:relative;box-shadow:0 0 0 1px rgba(195,166,255,.5),0 0 70px -10px rgba(127,231,242,.45),0 0 120px -20px rgba(255,180,143,.4)}
.by{font-weight:600;font-size:15px;color:#a9acd0}
h1{font-weight:800;font-size:clamp(38px,10vw,64px);line-height:1.05;margin-top:12px}
h1 bdi{font-family:Inter;letter-spacing:-.04em;background:linear-gradient(90deg,#7fe7f2,#c3a6ff,#ffb48f);-webkit-background-clip:text;background-clip:text;color:transparent}
.lede{max-width:520px;margin:14px auto 0;font-size:18px;color:#c9cbe8}
.toc a{border:1px solid var(--line);color:#eef0ff;background:rgba(255,255,255,.04)}
.card{position:relative;border-radius:18px;background:#0c0e18;padding:1px}
.card:before{content:"";position:absolute;inset:0;border-radius:18px;padding:1px;background:linear-gradient(135deg,rgba(127,231,242,.6),rgba(195,166,255,.25) 40%,rgba(255,180,143,.5));-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}
.bar{display:flex;align-items:center;gap:8px;padding:16px 20px 0}
.bar i{display:none}
.bar span{font-size:13px;font-weight:700;letter-spacing:.06em;color:#9fe9f2}
.body{padding:6px 20px 22px}
h2{font-size:24px;font-weight:800;margin-bottom:6px}
.steps li:before{background:linear-gradient(135deg,#7fe7f2,#c3a6ff);color:#05060b}
kbd{background:#171a2b;border:1px solid #2d3150;box-shadow:0 2px 0 #2d3150;color:#eef0ff}
.tag{background:#1a1d30;color:#c9cbe8}.tag.must{background:#c3a6ff;color:#120b2b}
.warn{background:rgba(255,180,143,.1);border:1px solid rgba(255,180,143,.3)}
.cp{background:#131627;border:1px solid #262a45;color:#eef0ff}.cp:hover{background:#1a1e35}
.foot{color:#a9acd0}
"""),
}

ORB = """<script>
(()=>{const h=document.querySelector('.hero');const c=document.createElement('canvas');h.prepend(c);
const x=c.getContext('2d');let W;const fit=()=>{const r=c.getBoundingClientRect();W=r.width*devicePixelRatio;c.width=c.height=W};fit();addEventListener('resize',fit);
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function draw(t){x.clearRect(0,0,W,W);const R=W*.36,cx=W/2,cy=W/2;x.lineWidth=W/300;x.globalCompositeOperation='lighter';
 for(let i=0;i<22;i++){const a=i/22*Math.PI+t*.00025;x.beginPath();
  for(let j=0;j<=64;j++){const p=j/64*Math.PI*2;const px=Math.cos(p)*Math.cos(a),pz=Math.cos(p)*Math.sin(a),py=Math.sin(p);
   const tilt=.5+Math.sin(t*.0004)*.15;const yy=py*Math.cos(tilt)-pz*Math.sin(tilt);const sx=cx+px*R*(1+.06*Math.sin(p*3+t*.001)),sy=cy+yy*R;j?x.lineTo(sx,sy):x.moveTo(sx,sy)}
  const hue=180+i*7;x.strokeStyle=`hsla(${hue},90%,72%,.55)`;x.shadowColor=`hsla(${hue},90%,65%,.9)`;x.shadowBlur=W/40;x.stroke()}
 if(!still)requestAnimationFrame(draw)}requestAnimationFrame(draw)})();
</script>"""

for k, (name, theme_color, font, css) in THEMES.items():
    d = OUT / k
    d.mkdir(exist_ok=True)
    html = f"""<!doctype html><html lang=he dir=rtl><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>מדריך הפעלה ל-Skydive | vaknin.ai</title>
<meta name=description content="מדריך בעברית ל-Skydive של OpenAI: מה צריך, איך מפעילים, אילו הרשאות לתת, קיצורי המקלדת וכמה שעות בשבוע יש בכל מנוי.">
<meta property=og:title content="מדריך הפעלה ל-Skydive | vaknin.ai"><meta property=og:image content="https://galvakninai.github.io/magnets/skydive/og.jpg"><meta property=og:locale content=he_IL><meta property=og:description content="מה צריך, איך מפעילים, אילו הרשאות לתת, קיצורי המקלדת וכמה שעות בשבוע יש בכל מנוי."><meta property=og:image:width content=1080><meta property=og:image:height content=1080><meta property=og:image:alt content="גל ורובוט ליד מחשב נייד, והכיתוב: העובד החדש שלי, Skydive"><meta name=twitter:image content="https://galvakninai.github.io/magnets/skydive/og.jpg">
<meta name=theme-color content="{theme_color}">
<link rel=preconnect href="https://fonts.googleapis.com"><link rel=preconnect href="https://fonts.gstatic.com" crossorigin>
<link href="{font}" rel=stylesheet>
<style>{BASE}{css}</style>
<body class="opt-{k}">
{CONTENT}
{JS}{ORB if k == 'C' else ''}
</body></html>"""
    (d / 'index.html').write_text(html, encoding='utf8')
    print(k, name, len(html))

FINAL = OUT.parent / 'index.html'
html = (OUT / 'A' / 'index.html').read_text(encoding='utf8').replace('../../cover.jpg', 'cover.jpg')
html = html.replace('<meta name=description', '<link rel=canonical href="https://galvakninai.github.io/magnets/skydive/">\n<meta property=og:url content="https://galvakninai.github.io/magnets/skydive/"><meta property=og:type content=website><meta name=twitter:card content=summary_large_image>\n<meta name=description',1)
html = html.replace('</body>', '<script src="../_shared/signup.js" defer></script>\n</body>', 1)
FINAL.write_text(html, encoding='utf8'); print('final', len(html))
