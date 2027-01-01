/* נייר - 6 אנימציות קולאז' מנייר, קובץ אחד, בלי תלויות.  vaknin.ai
   כל פריים הוא פונקציה של הזמן: seek(1.25) תמיד נותן אותה תמונה. לכן אפשר גם לנגן בדפדפן וגם לרנדר לווידאו.

   const s = Paper.create(document.body, { w: 1080, h: 1920 });
   s.desk();                                                                    // שולחן נייר עם פסים קרועים (לא חובה)
   s.title({ text: ['המחיר', '*ירד.*'], x: 540, y: 520, size: 130, at: 0.2 });   // 1. כותרת קרועה
   s.cutout({ src: 'mug.png', x: 540, y: 1000, w: 700, at: 0.9 });              // 2. גזיר מעופף
   s.bubble({ text: ['כמה זה עולה?'], x: 540, y: 700, at: 1.5 });               // 3. בועת נייר
   s.pen({ on: item, word: [1, 2], kind: 'circle', at: 2 });                    // 4. עט אדום
   s.letter({ text: ['שורה', 'שורה'], x: 540, y: 1000, at: 2.4 });              // 5. מכתב מתקפל
   s.stamp({ text: 'אושר', x: 700, y: 1200, at: 3.4 });                         // 6. חותמת
   s.play();

   x ו-y הם תמיד המרכז של הפריט. *מילה* = מרקר צהוב. until = מתי הפריט יוצא, exit = איך: 'fly' | 'fall' | 'tear'. */
(function (G) {
'use strict';
const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const p = (t, at, dur) => cl((t - at) / dur);
// העקומות שנותנות תחושת נייר: נכנס מהר ועוצר רך, עם קפיצה קטנה בסוף
const E = { out: x => 1 - (1 - x) ** 3, in: x => x * x * x, io: x => x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2, back: x => 1 + 2.3 * (x - 1) ** 3 + 1.3 * (x - 1) ** 2 };
// אקראיות עם זרע קבוע: קרע שנראה טבעי, אבל זהה בכל רינדור
const rng = s => () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const COLORS = { desk: '#d2cec4', cream: '#f4f0e6', page: '#ebe5d6', ink: '#2b2826', red: '#b3211b', navy: '#39434f', grey: '#8f8b80', sage: '#6f7f6f', marker: '#ddd23a' };
const FONTS = { title: '"Frank Ruhl Libre", "FR", serif', label: 'Heebo, "HB", sans-serif' };
// כשמרנדרים לרקע ירוק אין צל: צל על ירוק משאיר כתם אחרי ההסרה
const SHADOW = G.__KEY__ ? 'drop-shadow(0 0 0 transparent)' : 'drop-shadow(5px 11px 11px rgba(30,24,18,.4))';

const mk = (parent, css, html) => { const e = document.createElement('div'); Object.assign(e.style, { position: 'absolute' }, css); if (html != null) e.innerHTML = html; parent && parent.append(e); return e; };
const esc = s => String(s).replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
// אנגלית ומספרים בתוך עברית נעטפים, כדי שהסדר לא יתהפך
const LATIN = /[A-Za-z0-9₪$€#@](?:[A-Za-z0-9₪$€%+\-.,:\/#@&']*[A-Za-z0-9₪$€%])?(?: +[A-Za-z0-9$€#@](?:[A-Za-z0-9₪$€%+\-.,:\/#@&']*[A-Za-z0-9₪$€%])?)*/g;
const rich = s => esc(s).replace(LATIN, m => `<bdi dir="ltr">${m}</bdi>`);

function grain(seed) {             // סיבי נייר: רעש זרוע, פעם אחת
  const n = 400, c = document.createElement('canvas'); c.width = c.height = n;
  const x = c.getContext('2d'), d = x.createImageData(n, n), r = rng(seed), g = new Float32Array(n * n).map(() => r() + r() + r() - 1.5);
  for (let i = 0; i < n * n; i++) {
    const v = (g[i] + g[(i + 1) % (n * n)] + g[(i + n) % (n * n)] + g[(i + n + 1) % (n * n)]) / 2;
    d.data[i * 4] = d.data[i * 4 + 1] = d.data[i * 4 + 2] = v > 0 ? 255 : 40; d.data[i * 4 + 3] = Math.min(38, Math.abs(v) * 26);
  }
  x.putImageData(d, 0, 0); return `url(${c.toDataURL()})`;
}

function create(root, opt = {}) {
  const W = opt.w || 1080, H = opt.h || 1920, C = { ...COLORS, ...opt.colors }, F = { ...FONTS, ...opt.fonts }, R = rng(opt.seed || 7), TEX = grain(3);
  const stage = mk(root, { left: 0, top: 0, width: W + 'px', height: H + 'px', overflow: 'hidden', color: C.ink, direction: 'rtl' });
  const world = mk(stage, { inset: 0 });
  const items = [], busy = [], sfx = [];
  const col = c => C[c] || c;

  // קו קרוע לאורך צלע אחת
  const edge = (len, amp, step = 13) => { const n = Math.max(2, Math.round(len / step)), o = []; let d = 0; for (let i = 0; i <= n; i++) { d = d * .6 + (R() * 2 - 1) * amp * .7; o.push([len * i / n, d]); } return o; };
  const torn = (w, h, amp, pad) => {
    const q = [...edge(w, amp).map(([a, d]) => [a, pad + d]), ...edge(h, amp).map(([a, d]) => [w - pad + d, a]), ...edge(w, amp).map(([a, d]) => [w - a, h - pad + d]), ...edge(h, amp).map(([a, d]) => [pad + d, h - a])];
    return q.map(([x, y]) => [cl(x, pad * .3, w - pad * .3), cl(y, pad * .3, h - pad * .3)]);
  };
  const poly = pts => `polygon(${pts.map(([x, y]) => `${x.toFixed(1)}px ${y.toFixed(1)}px`).join(',')})`;
  // דף: שכבת שמנת קרועה שמציצה מתחת לצבע. זה מה שעושה את הקרע אמין
  function sheet(parent, w, h, color, { amp = 7, rip = false } = {}) {
    const e = mk(parent, { left: 0, top: 0, width: w + 'px', height: h + 'px', filter: SHADOW });
    const a = mk(e, { inset: 0 }), b = mk(e, { inset: 0 });
    mk(a, { inset: 0, background: `${C.cream}`, clipPath: poly(torn(w, h, amp, 9)) });
    mk(b, { inset: 0, background: `${TEX}, ${col(color)}`, clipPath: poly(torn(w, h, amp * .8, 17)) });
    if (rip) { const J = edge(h + 40, 20, 20); e._rip = z => { [a, b].forEach((q, i) => { const x = w + 40 - (w + 110) * z + i * 16; q.style.clipPath = z >= 1 ? 'none' : `polygon(${w + 60}px -20px,${J.map(([y, d]) => `${(x + d).toFixed(1)}px ${y - 20}px`).join(',')},${w + 60}px ${h + 20}px)`; }); e.style.opacity = z > 0 ? 1 : 0; }; }
    return e;
  }

  // שורות טקסט: כל מילה היא אלמנט, *מילה* מקבלת מרקר
  function lines(parent, text, { size, font = F.title, weight = 900, color = C.ink, align = 'center', gap = 1.08 }) {
    const box = mk(parent, { whiteSpace: 'nowrap', textAlign: align, fontFamily: font, fontWeight: weight, fontSize: size + 'px', lineHeight: gap, color, direction: 'rtl' }), words = [], marks = [];
    (Array.isArray(text) ? text : [text]).forEach(l => {
      const row = document.createElement('div'); row.className = 'pl'; box.append(row);
      String(l).split(/(\*[^*]+\*)/).forEach(part => {
        if (!part) return; const hot = /^\*.+\*$/.test(part); let host = row;
        if (hot) { host = document.createElement('span'); Object.assign(host.style, { padding: '0 .14em', background: `linear-gradient(${C.marker},${C.marker}) 100% 62%/100% 74% no-repeat`, color: C.ink }); row.append(host); marks.push(host); }
        let word = null;
        const tmp = document.createElement('div'); tmp.innerHTML = rich(hot ? part.slice(1, -1) : part);
        [...tmp.childNodes].forEach(n => (n.nodeType === 3 ? n.textContent.split(/([ \t\n]+)/) : [n]).forEach(q => {
          if (q === '') return; if (typeof q === 'string' && /^[ \t\n]+$/.test(q)) { word = null; return host.append(q); }
          if (word) return word.append(q);                     // "ל-16:00" היא מילה אחת
          word = document.createElement('span'); word.style.display = 'inline-block'; word.append(q); word.dataset.tok = ''; host.append(word); word._mark = hot ? host : null; words.push(word);
        }));
      });
    });
    return { box, words, marks, size,
      // טקסט ארוך מדי מתכווץ לרוחב המותר. pad = ריפוד כולל, ביחס לגודל האות
      fit(max, pad) { box.style.fontSize = size + 'px'; this.size = size * Math.min(1, max / (box.offsetWidth + pad * size)); box.style.fontSize = this.size + 'px'; return this.size; },
      draw(t, at, step = .07) {
      words.forEach((w, i) => { const z = E.out(p(t, at + i * step, .34)); Object.assign(w.style, { opacity: cl(z * 1.6), filter: z < .995 ? `blur(${(1 - z) * 10}px)` : 'none', transform: z < .999 ? `translateY(${(1 - z) * .24}em)` : 'none' }); });
      marks.forEach(m => { const i = words.findIndex(w => w._mark === m); m.style.backgroundSize = `${E.out(p(t, at + i * step + .08, .36)) * 100}% 74%`; });
    }, end: (at, step = .07) => at + words.length * step + .44 };
  }

  // המעטפת של כל פריט: מיקום לפי מרכז, סיבוב, כניסה ויציאה
  function add(o, build) {
    const out = mk(world, { left: 0, top: 0, width: W + 'px', height: H + 'px', zIndex: o.z ?? items.length + 1, pointerEvents: 'none' }), body = mk(out, {});
    const it = { o, out, body, w: 0, h: 0, el: body }; items.push(it);
    Object.assign(it, build(body, it));
    it.layout = () => { it.measure && it.measure(); body.style.left = it.fix ? 0 : o.x - it.w / 2 + 'px'; body.style.top = it.fix ? 0 : o.y - it.h / 2 + 'px'; body.style.width = it.w + 'px'; body.style.height = it.h + 'px'; };
    it.box = i => {
      if (Array.isArray(i)) { const q = i.map(k => it.box(k)), x = Math.min(...q.map(a => a[0])), y = Math.min(...q.map(a => a[1])); return [x, y, Math.max(...q.map(a => a[0] + a[2])) - x, Math.max(...q.map(a => a[1] + a[3])) - y]; }
      if (i != null && !(it.text && it.text.words[i])) throw Error(`אין מילה מספר ${i} בפריט. הספירה מתחילה מ-0`);
      const e = i == null ? body : it.text.words[i]; let x = 0, y = 0, n = e; while (n && n !== out) { x += n.offsetLeft; y += n.offsetTop; n = n.offsetParent; } return [x, y, e.offsetWidth, e.offsetHeight]; };
    if (o.exit === 'tear' && o.until != null) sound(o.until, 'tear');
    busy.push([o.at, it.done || o.at + .8]); if (o.until != null) busy.push([o.until, o.until + .6]);
    return it;
  }
  function leave(it, t) {
    const { o, out, body } = it, k = o.until == null ? 0 : t - o.until, kind = o.exit || 'fly';
    out.style.display = t < o.at - .02 || k >= (kind === 'tear' ? .56 : .5) ? 'none' : 'block'; if (out.style.display === 'none') { it.halves && it.halves.forEach(h => h.remove()); it.halves = null; body.style.display = 'block'; return false; }
    out.style.transformOrigin = `${o.x}px ${o.y}px`;
    if (kind === 'tear') {          // נקרע לשניים: שני עותקים, כל אחד חתוך בצד שלו של אותו קו
      if (k > 0 && !it.halves) {
        const x0 = o.x, J = it.J = it.J || edge(H, 26, 26), side = i => `polygon(${i ? W + 400 : -400}px -200px,${J.map(([y, d]) => `${(x0 + d).toFixed(1)}px ${y}px`).join(',')},${i ? W + 400 : -400}px ${H + 200}px)`;
        it.halves = [0, 1].map(i => { const h = mk(out, { inset: 0, clipPath: side(i), transformOrigin: `${x0}px ${H}px` }); h.append(body.cloneNode(true)); return h; }); body.style.display = 'none';
      }
      if (k <= 0 && it.halves) { it.halves.forEach(h => h.remove()); it.halves = null; body.style.display = 'block'; }
      if (it.halves) { const a = E.out(p(k, 0, .2)), f = E.in(p(k, .13, .42)); it.halves.forEach((h, i) => { const s = i ? 1 : -1; h.style.transform = `translate(${s * (a * 12 + f * W)}px,${f * 160}px) rotate(${s * (a * 1.6 + f * 16)}deg)`; }); return false; }
      out.style.transform = 'none'; return true;
    }
    const z = E.in(p(k, 0, .5));
    out.style.transform = z <= 0 ? 'none' : kind === 'fall' ? `translateY(${z * H * 1.15}px) rotate(${-14 * z}deg)` : `translateX(${(o.exitTo === 'right' ? 1 : -1) * z * W * 1.25}px) rotate(${-4 * z}deg)`;
    return true;
  }
  const sound = (t, kind) => t >= 0 && sfx.push([+t.toFixed(3), kind]);

  const S = {
    w: W, h: H, colors: C, stage, world, items, sfx,
    /* רקע: שולחן נייר ושני פסים קרועים למטה. bands: [] = בלי פסים */
    desk({ at = -1, bands = ['grey', 'navy', 'red'], top = .7 } = {}) {
      const bg = mk(stage, { inset: 0, background: `${TEX}, ${C.desk}` }); stage.prepend(bg);
      const B = bands.map((c, i) => { const h = H * (1 - top) + 160, y = H * top + i * H * (1 - top) / bands.length, e = mk(bg, { left: -50 + 'px', top: y + 'px', width: W + 100 + 'px', height: h + 'px' }); sheet(e, W + 100, h, c, { amp: 9 }); return e; });
      mk(stage, { inset: 0, pointerEvents: 'none', zIndex: 999, background: 'radial-gradient(ellipse at 50% 42%,transparent 58%,rgba(30,22,12,.28))' });
      items.push({ o: { at }, layout() {}, draw: t => B.forEach((e, i) => { e.style.transform = `translateY(${(1 - E.out(p(t, at + i * .09, .6))) * H * .5}px) rotate(${[-.8, .9, -.6][i % 3]}deg)`; }), bg: true });
      if (at >= 0) busy.push([at, at + .9]); return S;
    },
    sun(o) {
      const { r = 260, at = 0, color = 'red' } = o;
      return add({ z: 0, at, ...o }, b => ({ w: 2 * r, h: 2 * r, d: mk(b, { inset: 0, borderRadius: '50%', background: `${TEX}, ${col(color)}`, filter: SHADOW }), draw(t) { b.style.transform = `translateY(${(1 - E.out(p(t, at, .8))) * H * .3}px) scale(${.7 + .3 * E.back(p(t, at, .8))})`; } }));
    },

    /* 1. כותרת קרועה: פס נייר נקרע פנימה מימין לשמאל, והמילים עולות עליו */
    title(o) {
      const { text, size = 130, strip = 'navy', rot = -1.2, at } = o; sound(at, 'tear');
      return add(o, (b, it) => {
        const dark = it.dark = ['navy', 'red', 'grey', 'ink', 'sage'].includes(strip), T = lines(b, text, { size, gap: o.gap, color: strip && dark ? C.cream : C.ink, align: o.align }); let s = null;
        return { text: T, done: T.end(at + (strip ? .22 : 0)), measure() { const f = T.fit(o.max || W * .88, strip ? 1.1 : 0), px = strip ? f * .55 : 0, py = strip ? f * .34 : 0; it.w = T.box.offsetWidth + 2 * px; it.h = T.box.offsetHeight + 2 * py; Object.assign(T.box.style, { left: px + 'px', top: py + 'px', zIndex: 2 }); if (strip) { s && s.remove(); s = sheet(b, it.w, it.h, strip, { rip: true }); } },
          draw(t) { if (s) s._rip(E.io(p(t, at, .46))); T.draw(t, at + (strip ? .22 : 0)); b.style.transform = `rotate(${rot}deg)`; } };
      });
    },

    /* 2. גזיר מעופף: התמונה שלכם (PNG עם רקע שקוף) עם שוליים של מספריים. בלי src נכנס מטוס נייר */
    cutout(o) {
      const { w = 600, from = 'left', rot = 0, at, dur = .95 } = o; sound(at, 'whoosh');
      const D = { left: [-1, .1, -9], right: [1, .1, 9], top: [.1, -1, 7], bottom: [-.1, 1, -7] }[from];
      return add(o, (b, it) => {
        const id = 'cut' + items.length + '_' + Math.round(R() * 1e6), r = o.edge ?? 7;
        b.innerHTML = `<svg width="0" height="0" style="position:absolute"><filter id="${id}" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="${r}" result="d"/><feFlood flood-color="${C.cream}"/><feComposite in2="d" operator="in" result="e"/><feMerge><feMergeNode in="e"/><feMergeNode in="SourceGraphic"/></feMerge></filter></svg>` +
          (o.src ? `<img src="${esc(o.src)}" style="display:block;width:${w}px;filter:url(#${id}) ${SHADOW}">` : `<div style="width:${w}px;filter:url(#${id}) ${SHADOW}">${o.svg || PLANE(C)}</div>`);
        const pic = b.lastElementChild;
        return { done: at + dur + .2, measure() { it.w = w; it.h = pic.offsetHeight; },
          draw(t) { const z = E.out(p(t, at, dur)), h = cl((t - at - dur * .6) / .8), q = t - at; b.style.transform = `translate(${(1 - z) * D[0] * (W / 2 + w) + h * Math.sin(q * 1.7) * 5}px,${(1 - z) * D[1] * H * .7 + h * Math.sin(q * 2.1) * 8}px) rotate(${rot + (1 - z) * D[2] + h * Math.sin(q * 2.1 + 1) * 1.1}deg)`; } };
      });
    },

    /* 3. בועת נייר: קופצת מתוך הזנב שלה, כמו מישהו שהדביק אותה עכשיו */
    bubble(o) {
      const { text, size = 92, tail = 'left', rot = 0, color = 'cream', at } = o; sound(at, 'pop');
      return add(o, (b, it) => {
        const T = lines(b, text, { size, gap: o.gap, weight: 800, font: o.font || F.title }), skin = mk(b, { left: 0, top: 0 }); b.append(T.box);
        return { text: T, done: T.end(at + .2), measure() {
          const f = T.fit(o.max || W * .82, 1.4), px = f * .7, py = f * .5, w = it.w = T.box.offsetWidth + 2 * px, h = it.h = T.box.offsetHeight + 2 * py, c = 16, j = () => R() * 8 - 4, tx = tail === 'left' ? w * .2 : w * .8, s = tail === 'left' ? -1 : 1, d = f * .95;
          Object.assign(T.box.style, { left: px + 'px', top: py + 'px' }); it.tip = [tx + s * d * .5, h + d];
          const P = [[c, j()], [w * .5, j()], [w - c, j()], [w + j(), c], [w + j(), h - c], [w - c, h + j()], [tx + d * .42, h], it.tip, [tx - d * .42, h], [c, h + j()], [j(), h - c], [j(), c]], q = P.map(a => a.map(v => v.toFixed(1)).join(' ')).join('L');
          skin.innerHTML = `<svg width="${w}" height="${h}" style="overflow:visible;position:absolute;left:0;top:0;filter:${SHADOW}"><path d="M${q}Z" fill="${col(color)}" stroke="${C.cream}" stroke-width="9" stroke-linejoin="round"/></svg>`;
        }, draw(t) { const z = p(t, at, .48), k = E.back(z); b.style.transformOrigin = it.tip ? `${it.tip[0]}px ${it.tip[1]}px` : '0 100%'; b.style.transform = `rotate(${rot + (1 - k) * (tail === 'left' ? -14 : 14)}deg) scale(${Math.max(.001, k)})`; T.draw(t, at + .2, .06); } };
      });
    },

    /* 4. עט אדום: מצייר סביב מה שכבר על הדף. on = פריט, word = מספר המילה בו (0 = הראשונה), kind = circle | underline | arrow | cross */
    pen(o) {
      const { on, word, kind = 'circle', at, dur = .55, width = 10 } = o;
      // על פס כהה עט אדום נעלם, ולכן שם הוא צהוב. על מילה עם מרקר הוא תמיד אדום
      const w0 = [].concat(word ?? 0)[0], lit = on && on.text && on.text.words[w0] && on.text.words[w0]._mark, color = o.color || (on && on.dark && !lit ? 'marker' : 'red'); sound(at, 'pen');
      const q = { x: W / 2, y: H / 2, z: 90, ...o, until: o.until ?? (on && on.o.until), exit: o.exit || (on && on.o.exit) };
      if (on) { q.x = on.o.x; q.y = on.o.y; q.exitTo = on.o.exitTo; }
      return add(q, (b, it) => ({ w: W, h: H, done: at + dur, measure() {
        q.x0 = q.x; const [x, y, w, h] = o.box || on.box(word), cx = x + w / 2, cy = y + h / 2, rx = w / 2 * 1.16 + 18, ry = h / 2 * .94 + 8, f = n => n.toFixed(1);
        const d = kind === 'circle' ? `M${f(cx - rx * .75)} ${f(cy - ry * .78)}C${f(cx - rx * .1)} ${f(cy - ry * 1.28)} ${f(cx + rx * 1.12)} ${f(cy - ry * 1.02)} ${f(cx + rx)} ${f(cy + ry * .08)}C${f(cx + rx * .9)} ${f(cy + ry * 1.14)} ${f(cx - rx * .95)} ${f(cy + ry * 1.2)} ${f(cx - rx)} ${f(cy + ry * .02)}C${f(cx - rx * 1.03)} ${f(cy - ry * .75)} ${f(cx - rx * .25)} ${f(cy - ry * 1.16)} ${f(cx + rx * .42)} ${f(cy - ry * 1.02)}`
          : kind === 'underline' ? `M${f(x + w + 10)} ${f(y + h * .98)}C${f(cx + w * .2)} ${f(y + h * .93)} ${f(cx - w * .2)} ${f(y + h * 1.04)} ${f(x - 8)} ${f(y + h * .97)}`
          : kind === 'cross' ? `M${f(x - 8)} ${f(y + h * .12)}L${f(x + w + 8)} ${f(y + h * .9)}M${f(x + w + 6)} ${f(y + h * .1)}L${f(x - 6)} ${f(y + h * .92)}`
          : `M${f(x + w + 190)} ${f(y - 130)}C${f(x + w + 150)} ${f(y - 10)} ${f(x + w + 110)} ${f(cy)} ${f(x + w + 26)} ${f(cy)}M${f(x + w + 74)} ${f(cy - 40)}L${f(x + w + 24)} ${f(cy)}L${f(x + w + 78)} ${f(cy + 36)}`;
        const parts = d.split(/(?=M)/); b.innerHTML = `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" style="position:absolute;left:0;top:0;overflow:visible"><g fill="none" stroke="${col(color)}" stroke-width="${width}" stroke-linecap="round" stroke-linejoin="round" ${kind === 'circle' ? `transform="rotate(-3 ${cx} ${cy})"` : ''}>${parts.map(a => `<path d="${a}" pathLength="1"/>`).join('')}</g></svg>`;
        it.P = [...b.querySelectorAll('path')]; it.fix = true;
      }, draw(t) { const n = it.P.length; it.P.forEach((e, i) => { const z = E.io(p(t, at + dur * i / n, dur / n)); Object.assign(e.style, { strokeDasharray: '1 1', strokeDashoffset: 1 - z, opacity: z > 0 ? 1 : 0 }); }); } }));
    },

    /* 5. מכתב מתקפל: כל שורה היא קיפול. הראשון נוחת, והשאר נפתחים ממנו למטה */
    letter(o) {
      const { text, size = 96, rot = 0, color = 'page', at, step = .42 } = o, L = Array.isArray(text) ? text : [text]; sound(at, 'whoosh'); L.slice(1).forEach((_, i) => sound(at + .5 + i * step, 'unfold'));
      return add(o, (b, it) => {
        b.style.perspective = '1800px'; b.style.filter = SHADOW; const T = [], P = []; let host = b;
        L.forEach((l, i) => { const e = mk(host, { left: 0, transformOrigin: '50% 0', transformStyle: 'preserve-3d' }), face = mk(e, { inset: 0, background: `linear-gradient(${i ? 'rgba(40,30,15,.17),transparent 26%' : 'transparent,transparent'}), ${TEX}, ${col(color)}`, borderBottom: i < L.length - 1 ? '2px solid rgba(60,45,25,.2)' : 0 }), shade = mk(e, { inset: 0, background: '#1e160c', zIndex: 3 }); T.push(lines(e, l, { size, weight: 700 })); T[i].box.style.zIndex = 2; P.push({ e, face, shade }); host = e; });
        const done = at + .5 + L.length * step + .6;
        return { text: { words: T.flatMap(x => x.words) }, texts: T, done, measure() {
          const f = Math.min(...T.map(x => x.fit(o.max || W * .84, 1.7))); T.forEach(x => { x.box.style.fontSize = f + 'px'; });
          const w = o.w || Math.max(...T.map(x => x.box.offsetWidth)) + f * 1.7, h = f * (o.fold || 2.1); it.w = w; it.h = h * L.length;
          P.forEach((q, i) => { Object.assign(q.e.style, { width: w + 'px', height: h + 'px', top: i ? h - 1 + 'px' : 0 }); Object.assign(T[i].box.style, { left: 0, width: w + 'px', top: (h - T[i].box.offsetHeight) / 2 + 'px' }); });
        }, draw(t) {
          const z = E.back(p(t, at, .5)); b.style.transform = `translateX(${(1 - z) * -(W / 2 + it.w)}px) rotate(${rot + (1 - z) * -7}deg)`;
          P.forEach((q, i) => { if (!i) q.shade.style.opacity = 0; else { const u = E.back(p(t, at + .5 + (i - 1) * step, .46)); q.e.style.transform = u >= .9999 && p(t, at + .5 + (i - 1) * step, .46) >= 1 ? 'none' : `rotateX(${-(1 - u) * 176}deg)`; q.e.style.visibility = u > .02 ? 'visible' : 'hidden'; q.shade.style.opacity = cl(1 - u) * .45; } T[i].draw(t, at + (i ? .5 + (i - 1) * step + .24 : .3), .06); });
        } };
      });
    },

    /* 6. חותמת: נופלת, פוגעת, וכל הדף רועד רגע */
    stamp(o) {
      const { text, sub, size = 130, rot = -7, color = 'red', at } = o; sound(at + .15, 'stamp');
      return add({ z: 95, ...o }, (b, it) => {
        const scrap = o.strip ? mk(b, { left: 0, top: 0 }) : null;       // strip: 'cream' = פיסת נייר מתחת, לחותמת שיושבת על צילום
        const box = mk(b, { border: `.085em solid ${col(color)}`, borderRadius: '.12em', padding: '.1em .34em', color: col(color), whiteSpace: 'nowrap', textAlign: 'center', direction: 'rtl', lineHeight: 1.12, fontFamily: F.label, fontWeight: 900, fontSize: size + 'px' }, `<div class="pl">${rich(text)}</div>${sub ? `<div class="pl" style="font-size:.42em;font-weight:700">${rich(sub)}</div>` : ''}`);
        if (!G.__KEY__) { box.style.maskImage = INK(rng(21)); box.style.maskSize = '320px 320px'; }        // דיו לא אחיד
        return { stampBox: box, done: at + .6, measure() { box.style.fontSize = size + 'px'; const m = o.max || W * .7; if (box.offsetWidth > m) box.style.fontSize = size * m / box.offsetWidth + 'px'; it.w = box.offsetWidth; it.h = box.offsetHeight; if (scrap) { const g = it.w * .09; scrap.replaceChildren(); Object.assign(scrap.style, { left: -g + 'px', top: -g + 'px' }); sheet(scrap, it.w + 2 * g, it.h + 2 * g, o.strip); } },
          draw(t) { const z = p(t, at, .17), k = t - at - .17, h = k > 0 ? Math.exp(-k * 15) * Math.sin(k * 70) : 0; b.style.opacity = cl(z * 2.2); b.style.transform = z >= 1 ? `rotate(${rot}deg)` : `rotate(${rot}deg) scale(${1 + 1.6 * (1 - E.in(z))})`; S.shake += h * 10; } };
      });
    },

    shake: 0,
    layout() { items.forEach(i => i.layout()); return S; },
    seek(t) { S.shake = 0; items.forEach(i => { if (i.bg) return i.draw(t); if (leave(i, t)) i.draw(t); }); world.style.transform = Math.abs(S.shake) > .02 ? `translate(${S.shake.toFixed(2)}px,${(S.shake * .6).toFixed(2)}px)` : 'none'; },
    busy: t => busy.some(([a, b]) => t >= a - .03 && t <= b + .03),
    get end() { return Math.max(...busy.map(b => b[1]), 1); },
    ready: () => Promise.all([document.fonts.ready, ...[...stage.querySelectorAll('img')].map(i => i.decode().catch(() => 0))]).then(() => { S.layout(); S.seek(0); return S; }),
    /* ניגון בדפדפן. כשמרנדרים לווידאו, render.mjs קורא ל-seek בעצמו */
    play({ duration = S.end + 1, loop = true } = {}) {
      G.seek = S.seek; G.busy = S.busy; G.DURATION = duration; G.SFX = sfx;
      G.ready = S.ready().then(() => { if (G.__RENDER__) return 1; const t0 = performance.now(); let on = true; S.stop = () => { on = false; }; (function f(n) { if (!on) return; const t = (n - t0) / 1000; S.seek(loop ? t % duration : Math.min(t, duration)); requestAnimationFrame(f); })(t0); return 1; });
      return S;
    },
  };
  return S;
}
const INK = r => { const n = 320, c = document.createElement('canvas'); c.width = c.height = n; const x = c.getContext('2d'); x.fillStyle = '#000'; x.fillRect(0, 0, n, n); x.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 900; i++) { x.globalAlpha = .25 + r() * .6; x.beginPath(); x.arc(r() * n, r() * n, .5 + r() * r() * 3.2, 0, 7); x.fill(); } return `url(${c.toDataURL()})`; };
const PLANE = C => `<svg viewBox="0 0 600 330" style="display:block;width:100%"><path d="M590 20L14 150L196 196Z" fill="#fffdf6"/><path d="M590 20L196 196L232 312Z" fill="#cfc8b6"/><path d="M590 20L232 312L300 222Z" fill="#a9a290"/><path d="M590 20L300 222L470 290Z" fill="#f1ecdf"/><path d="M590 20L196 196M590 20L300 222" stroke="#8f8b80" stroke-width="2" fill="none"/><path d="M60 148L330 84" stroke="${C.red}" stroke-width="13"/></svg>`;
G.Paper = { create, COLORS, EASE: E, rich };
})(typeof window !== 'undefined' ? window : globalThis);
