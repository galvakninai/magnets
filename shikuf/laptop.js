/* Hero laptop: real WebGL (three.js r183, MIT, vendored in ./vendor), model built in code.
   start(stage) resolves after the first rendered frame, rejects on any failure (the page then shows the lamp machine). */
import * as THREE from 'three';
import { RoundedBoxGeometry } from './vendor/RoundedBoxGeometry.js';

const REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches;
const D2R = Math.PI / 180;

/* ---- sizes (cm-ish units) ---- */
const BW = 30, BD = 21, BH = 1.0;            // base
const LT = 0.62, LD = 20.5;                   // lid thickness / depth
const HINGE_Z = -BD / 2 + 0.5;
const OPEN = 105 * D2R, CLOSED = 4 * D2R;
const REST_YAW = -0.13;
const MAX_DRAG = 35 * D2R;

/* ---- screen content ---- */
const ROWS = [
  { c: 'r', label: 'הוראות', text: 'פועל בלי לבקש רשות' },
  { c: 'g', label: 'כלים', text: 'לא מאשר לעצמו כלים מראש' },
  { c: 'r', label: 'סקריפטים', text: 'מוריד קובץ מהרשת ומריץ אותו' },
  { c: 'y', label: 'מפרסם', text: 'מזוהה, הקובץ לא חתום' },
];
const TITLE = 'שיקוף';
const LENS = {
  r: ['#FFC6B8', '#F03A28', '#6A0E06'],
  g: ['#B8FFC8', '#2FCB63', '#0E5A28'],
  y: ['#FFF4B0', '#FFC21E', '#7A5200'],
};
const SW = 1280, SH = 800;

const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const smooth = (a, b, v) => { const t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };

function rr(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}

/* ---- screen canvas ---- */
function makeScreen() {
  const cv = document.createElement('canvas');
  cv.width = SW; cv.height = SH;
  const ctx = cv.getContext('2d');
  const MR = SW - 84;                        // right margin x (RTL start edge)

  function draw(st) {
    ctx.clearRect(0, 0, SW, SH);
    ctx.fillStyle = '#0B0A08';
    ctx.fillRect(0, 0, SW, SH);
    let g = ctx.createRadialGradient(SW * 0.8, 0, 0, SW * 0.8, 0, SW * 0.75);
    g.addColorStop(0, 'rgba(217,179,107,.16)'); g.addColorStop(1, 'rgba(217,179,107,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, SW, SH);

    // desktop menu bar (the notch sits in its middle)
    ctx.fillStyle = 'rgba(0,0,0,.55)'; ctx.fillRect(0, 0, SW, 40);
    ctx.fillStyle = 'rgba(255,255,255,.55)';
    [[1186, 22], [1224, 18]].forEach(([x, w]) => { rr(ctx, x - w / 2, 13, w, 14, 4); ctx.fill(); });
    [[34, 16], [86, 52], [158, 40], [218, 46]].forEach(([x, w]) => { rr(ctx, x, 14, w, 12, 4); ctx.fill(); });

    // terminal window with the three window dots
    const WX = 36, WY = 62, WW = SW - 72, WH = SH - 84;
    ctx.save();
    ctx.shadowColor = 'rgba(0,0,0,.7)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 12;
    ctx.fillStyle = '#121010'; rr(ctx, WX, WY, WW, WH, 22); ctx.fill();
    ctx.restore();
    ctx.save(); rr(ctx, WX, WY, WW, WH, 22); ctx.clip();
    ctx.fillStyle = '#2A2622'; ctx.fillRect(WX, WY, WW, 58);
    ctx.fillStyle = 'rgba(0,0,0,.5)'; ctx.fillRect(WX, WY + 58, WW, 2);
    ctx.restore();
    ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(255,255,255,.12)'; rr(ctx, WX, WY, WW, WH, 22); ctx.stroke();
    ['#FF5F57', '#FEBC2E', '#28C840'].forEach((c, i) => {
      ctx.fillStyle = c; ctx.beginPath(); ctx.arc(WX + 34 + i * 34, WY + 29, 11, 0, 6.2832); ctx.fill();
    });
    ctx.direction = 'ltr'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.font = '600 26px Assistant, sans-serif';
    ctx.fillStyle = 'rgba(255,255,255,.5)';
    ctx.fillText('~/skill', SW / 2, WY + 30);

    ctx.direction = 'rtl'; ctx.textAlign = 'right';
    let cursor = null;                        // {x,y}

    // title
    const TY = 196;
    const tn = st.title;
    if (tn > 0) {
      ctx.font = '700 92px Head, Assistant, sans-serif';
      ctx.fillStyle = '#D9B36B';
      const s = TITLE.slice(0, tn);
      ctx.fillText(s, MR, TY);
      cursor = { x: MR - ctx.measureText(s).width - 14, y: TY };
      ctx.fillStyle = 'rgba(217,179,107,.4)';
      ctx.fillRect(84, TY + 66, SW - 168, 3);
    } else cursor = { x: MR - 14, y: TY };

    // rows
    ROWS.forEach((r, i) => {
      const rs = st.rows[i];
      if (!rs || !rs.show) return;
      const cy = 346 + i * 104;
      const dr = 27, dx = MR - dr;
      const lg = ctx.createRadialGradient(dx - 8, cy - 9, 2, dx, cy, dr * 1.1);
      const L = LENS[r.c];
      lg.addColorStop(0, L[0]); lg.addColorStop(0.4, L[1]); lg.addColorStop(1, L[2]);
      ctx.save();
      ctx.shadowColor = L[1]; ctx.shadowBlur = 26;
      ctx.fillStyle = lg;
      ctx.beginPath(); ctx.arc(dx, cy, dr, 0, 6.2832); ctx.fill();
      ctx.restore();
      ctx.beginPath(); ctx.arc(dx, cy, dr, 0, 6.2832);
      ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(0,0,0,.55)'; ctx.stroke();

      ctx.font = '700 60px Head, Assistant, sans-serif';
      ctx.fillStyle = '#F7F2E8';
      const lr = dx - dr - 26;
      ctx.fillText(r.label, lr, cy + 2);
      const lw = ctx.measureText(r.label).width;
      const tr = lr - lw - 40;
      ctx.font = '500 46px Assistant, sans-serif';
      ctx.fillStyle = '#C4BBAA';
      const s = r.text.slice(0, rs.chars);
      if (s) ctx.fillText(s, tr, cy + 4);
      const w = s ? ctx.measureText(s).width : 0;
      if (rs.typing) cursor = { x: tr - w - 14, y: cy + 2 };
      if (i < ROWS.length - 1) {
        ctx.fillStyle = 'rgba(217,179,107,.12)'; ctx.fillRect(84, cy + 52, SW - 168, 2);
      }
    });

    // finished: prompt line below the report
    if (st.done) cursor = { x: MR - 14, y: 346 + 3 * 104 + 96 };
    if (st.cursor && cursor) {
      ctx.fillStyle = '#D9B36B';
      ctx.fillRect(cursor.x - 22, cursor.y - 28, 22, 56);
    }

    // soft glass glare
    g = ctx.createLinearGradient(0, 0, SW * 0.7, SH);
    g.addColorStop(0, 'rgba(255,255,255,.05)'); g.addColorStop(0.35, 'rgba(255,255,255,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, SW, SH);
  }
  return { cv, draw };
}

/* ---- keyboard deck texture (keys, trackpad hint, speaker grills) ---- */
function makeDeck() {
  const PW = 2048, PHYS_W = 29, PHYS_D = 20, PH = Math.round(PW * PHYS_D / PHYS_W);
  const cv = document.createElement('canvas'); cv.width = PW; cv.height = PH;
  const ctx = cv.getContext('2d');
  const k = PW / PHYS_W;                      // px per cm
  const kbW = 26.2, kbX = (PHYS_W - kbW) / 2, kbY = 1.0;
  const rows = [
    { h: 1.0, w: [1.5, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1.5] },
    { h: 1.7, w: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2] },
    { h: 1.7, w: [1.5, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1.5] },
    { h: 1.7, w: [1.75, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2.25] },
    { h: 1.7, w: [2.25, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2.75] },
    { h: 1.7, w: [1.25, 1.25, 1.25, 1.5, 5.5, 1.5, 0.9167, 0.9167, 0.9167] },
  ];
  const kbH = rows.reduce((a, r) => a + r.h, 0);
  const u = kbW / 15, gap = 0.14;
  // well
  ctx.fillStyle = '#050506';
  rr(ctx, (kbX - 0.25) * k, (kbY - 0.25) * k, (kbW + 0.5) * k, (kbH + 0.5) * k, 0.3 * k); ctx.fill();
  let y = kbY;
  rows.forEach((r) => {
    let x = kbX;
    r.w.forEach((wu) => {
      const w = wu * u;
      const px = (x + gap / 2) * k, py = (y + gap / 2) * k, pw = (w - gap) * k, ph = (r.h - gap) * k;
      const g = ctx.createLinearGradient(0, py, 0, py + ph);
      g.addColorStop(0, '#1A1B1E'); g.addColorStop(1, '#0D0E10');
      ctx.fillStyle = g; rr(ctx, px, py, pw, ph, 0.16 * k); ctx.fill();
      ctx.fillStyle = 'rgba(255,255,255,.07)'; ctx.fillRect(px + 0.16 * k, py + 1.5, pw - 0.32 * k, 2.5);
      x += w;
    });
    y += r.h;
  });
  // speaker grills
  ctx.fillStyle = 'rgba(8,8,10,.85)';
  [[0.3, 0.9], [PHYS_W - 1.2, 0.9]].forEach(([gx]) => {
    for (let yy = kbY; yy < kbY + kbH; yy += 0.17)
      for (let xx = gx; xx < gx + 0.9; xx += 0.17) {
        ctx.beginPath(); ctx.arc(xx * k, yy * k, 2.6, 0, 6.2832); ctx.fill();
      }
  });
  // trackpad hint
  const tw = 11.8, th = 7.0, tx = (PHYS_W - tw) / 2, ty = PHYS_D - 1.2 - th;
  ctx.fillStyle = 'rgba(255,255,255,.028)'; rr(ctx, tx * k, ty * k, tw * k, th * k, 0.3 * k); ctx.fill();
  ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(0,0,0,.22)'; rr(ctx, tx * k, ty * k, tw * k, th * k, 0.3 * k); ctx.stroke();
  // finger notch at the front edge
  ctx.fillStyle = 'rgba(0,0,0,.18)'; rr(ctx, (PHYS_W / 2 - 1.6) * k, (PHYS_D - 0.28) * k, 3.2 * k, 0.28 * k, 0.12 * k); ctx.fill();
  return cv;
}

/* ---- warm studio environment for the metal ---- */
function makeEnv(renderer) {
  const pm = new THREE.PMREMGenerator(renderer);
  const s = new THREE.Scene();
  s.add(new THREE.Mesh(new THREE.BoxGeometry(80, 50, 80), new THREE.MeshBasicMaterial({ color: 0x0c0a08, side: THREE.BackSide })));
  const panel = (w, h, x, y, z, col, kk) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(kk), side: THREE.DoubleSide }));
    m.position.set(x, y, z); m.lookAt(0, 4, 0); s.add(m);
  };
  panel(26, 10, -6, 20, 12, 0xf4f6fa, 7);     // warm top softbox
  panel(7, 22, 24, 6, -12, 0xe6e8ee, 5);      // brass rim, behind right
  panel(6, 20, -26, 6, 4, 0xb8ccff, 2.2);     // cool steel strip, left
  panel(60, 26, 0, 16, -28, 0xdcd0c0, 0.8);   // big soft back-top wall (lit by the top face)
  panel(40, 8, 0, 3, 30, 0xf2f3f6, 0.9);      // front fill
  panel(44, 44, 0, -18, 0, 0x5c5e66, 0.4);    // warm floor bounce
  const rt = pm.fromScene(s, 0.03);
  pm.dispose();
  s.traverse((o) => { if (o.geometry) o.geometry.dispose(); if (o.material) o.material.dispose(); });
  return rt.texture;
}

function blobTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const x = c.getContext('2d');
  const g = x.createRadialGradient(128, 128, 0, 128, 128, 128);
  g.addColorStop(0, 'rgba(0,0,0,.75)'); g.addColorStop(0.5, 'rgba(0,0,0,.35)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  x.fillStyle = g; x.fillRect(0, 0, 256, 256);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

export async function start(stage) {
  const canvas = stage.querySelector('canvas');
  const fontsReady = Promise.all([
    document.fonts.load('700 100px Head', TITLE),
    document.fonts.load('700 60px Head', 'הוראות כלים'),
    document.fonts.load('500 46px Assistant', 'פועל בלי לבקש רשות'),
  ]).catch(() => {}).then(() => document.fonts.ready);

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setClearColor(0x000000, 0);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  const maxAniso = renderer.capabilities.getMaxAnisotropy();
  let dead = false;
  canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); dead = true; running = false; if (window.__laptopFail) window.__laptopFail(); });

  const scene = new THREE.Scene();
  scene.environment = makeEnv(renderer);
  scene.environmentIntensity = 1.0;
  const camera = new THREE.PerspectiveCamera(22, 1, 20, 400);

  const key = new THREE.DirectionalLight(0xfff6ee, 2.4); key.position.set(-14, 24, 18); scene.add(key);
  const rim = new THREE.DirectionalLight(0xd9b36b, 0.5); rim.position.set(24, 10, -20); scene.add(rim);

  // silver aluminum (the warm studio light still gives it a soft brass sheen)
  const alu = new THREE.MeshStandardMaterial({ color: 0xd2d6dc, metalness: 1, roughness: 0.3 });
  const aluDark = new THREE.MeshStandardMaterial({ color: 0x8e9197, metalness: 1, roughness: 0.38 });
  const glass = new THREE.MeshPhysicalMaterial({ color: 0x040405, roughness: 0.14, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.1, envMapIntensity: 0.5 });

  const rig = new THREE.Group(); scene.add(rig);
  const laptop = new THREE.Group(); laptop.position.z = 4; rig.add(laptop);

  const base = new THREE.Mesh(new RoundedBoxGeometry(BW, BH, BD, 6, 0.45), alu);
  base.position.y = BH / 2; laptop.add(base);

  const deckTex = new THREE.CanvasTexture(makeDeck());
  deckTex.colorSpace = THREE.SRGBColorSpace; deckTex.anisotropy = maxAniso;
  const deck = new THREE.Mesh(new THREE.PlaneGeometry(29, 20), new THREE.MeshStandardMaterial({
    map: deckTex, transparent: true, metalness: 0.15, roughness: 0.55, envMapIntensity: 0.25, depthWrite: false,
    polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
  }));
  deck.rotation.x = -Math.PI / 2; deck.position.y = BH + 0.004; laptop.add(deck);

  const hinge = new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.4, 24, 32).rotateZ(Math.PI / 2), aluDark);
  hinge.position.set(0, BH + 0.05, HINGE_Z); laptop.add(hinge);

  const lid = new THREE.Group(); lid.position.set(0, BH + 0.02, HINGE_Z); laptop.add(lid);
  const shell = new THREE.Mesh(new RoundedBoxGeometry(BW, LT, LD, 6, 0.28), alu);
  shell.position.set(0, LT / 2, LD / 2 - 0.25); lid.add(shell);

  const GD = 19.9, GW = 29.4, GZ = 0.3;
  const gl = new THREE.Mesh(new THREE.PlaneGeometry(GW, GD), glass);
  gl.rotation.x = Math.PI / 2; gl.position.set(0, -0.004, GZ + GD / 2); lid.add(gl);

  const scr = makeScreen();
  const screenTex = new THREE.CanvasTexture(scr.cv);
  screenTex.colorSpace = THREE.SRGBColorSpace; screenTex.anisotropy = maxAniso;
  const screenMat = new THREE.MeshBasicMaterial({ map: screenTex, toneMapped: false });
  const DW = 28.4, DH = 17.75;
  const disp = new THREE.Mesh(new THREE.PlaneGeometry(DW, DH), screenMat);
  // thin bezels: the display reaches close to the top edge, with the camera notch cutting into it
  const DTOP = GZ + GD - 0.32;
  disp.rotation.x = Math.PI / 2; disp.position.set(0, -0.012, DTOP - DH / 2); lid.add(disp);

  const notchShape = new THREE.Shape();
  { const w = 3.0, h = 0.62, r = 0.22, x0 = -w / 2;
    notchShape.moveTo(x0, 0); notchShape.lineTo(x0, h - r); notchShape.quadraticCurveTo(x0, h, x0 + r, h);
    notchShape.lineTo(-x0 - r, h); notchShape.quadraticCurveTo(-x0, h, -x0, h - r); notchShape.lineTo(-x0, 0); notchShape.lineTo(x0, 0); }
  const notch = new THREE.Mesh(new THREE.ShapeGeometry(notchShape, 8), new THREE.MeshBasicMaterial({ color: 0x030304, side: THREE.DoubleSide }));
  // shape y runs down from the display top edge
  notch.rotation.x = -Math.PI / 2; notch.position.set(0, -0.02, DTOP + 0.02); lid.add(notch);

  const cam = new THREE.Mesh(new THREE.CircleGeometry(0.13, 20), new THREE.MeshBasicMaterial({ color: 0x1b1d24 }));
  cam.rotation.x = Math.PI / 2; cam.position.set(0, -0.026, DTOP - 0.3); lid.add(cam);

  const blob = new THREE.Mesh(new THREE.PlaneGeometry(52, 38), new THREE.MeshBasicMaterial({ map: blobTexture(), transparent: true, depthWrite: false }));
  blob.rotation.x = -Math.PI / 2; blob.position.set(0, -0.03, -1.5); laptop.add(blob);

  /* ---- sizing ---- */
  let aspect = 1;
  function resize() {
    const w = stage.clientWidth, h = stage.clientHeight;
    if (!w || !h) return;
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(w, h, false);
    aspect = w / h;
    camera.aspect = aspect;
    const tf = Math.tan(camera.fov * D2R / 2);
    const needW = 37.5, needH = 27;
    const dist = Math.max(needH / (2 * tf), needW / (2 * tf * aspect));
    const el = 13 * D2R;
    camera.position.set(0, 8.4 + dist * Math.sin(el), dist * Math.cos(el));
    camera.lookAt(0, 8.4, 0);
    camera.updateProjectionMatrix();
    needRender = true;
  }
  let needRender = true;

  /* ---- state ---- */
  const OPEN_AT = 0.35, OPEN_DUR = 1.25, TYPE_AT = OPEN_AT + OPEN_DUR + 0.25;
  let T = REDUCE ? 99 : 0;
  let dragOff = 0, dragTarget = 0, dragging = false, startX = 0, startOff = 0, pid = null;
  let lastKey = '';

  function screenState(t) {
    const tt = t - TYPE_AT;
    const st = { title: 0, rows: [], done: false, cursor: false };
    if (tt < 0) return st;
    st.title = Math.min(TITLE.length, Math.floor(tt / 0.1) + 1);
    ROWS.forEach((r, i) => {
      const t0 = 0.75 + i * 1.4;
      if (tt < t0) { st.rows.push({ show: false, chars: 0, typing: false }); return; }
      const c = Math.max(0, Math.floor((tt - t0 - 0.3) / 0.034));
      const chars = Math.min(r.text.length, c);
      st.rows.push({ show: true, chars, typing: chars < r.text.length });
    });
    st.done = st.rows.length === ROWS.length && st.rows[ROWS.length - 1].chars === ROWS[ROWS.length - 1].text.length;
    st.cursor = Math.floor(t * 2) % 2 === 0;
    return st;
  }
  function finalState() {
    return { title: TITLE.length, rows: ROWS.map((r) => ({ show: true, chars: r.text.length, typing: false })), done: true, cursor: false };
  }
  function updateScreen() {
    const st = REDUCE ? finalState() : screenState(T);
    const k = JSON.stringify(st);
    if (k !== lastKey) { lastKey = k; scr.draw(st); screenTex.needsUpdate = true; needRender = true; }
  }

  function pose(dt) {
    const p = REDUCE ? 1 : clamp((T - OPEN_AT) / OPEN_DUR, 0, 1);
    const e = ease(p);
    lid.rotation.x = -(CLOSED + (OPEN - CLOSED) * e);
    const b = REDUCE ? 1 : smooth(0.25, 0.8, p);
    screenMat.color.setScalar(b);
    const idle = REDUCE ? 0 : smooth(0.9, 1, p);
    const sway = idle * Math.sin(T * 0.55) * 0.035;
    const k = dragging ? 10 : 3.2;
    dragOff += (dragTarget - dragOff) * (1 - Math.exp(-dt * k));
    rig.rotation.y = REST_YAW - 0.28 * (1 - e) + sway + dragOff;
    rig.rotation.x = idle * Math.sin(T * 0.43) * 0.012;
  }

  /* ---- drag (horizontal only; vertical scroll stays with the page via touch-action:pan-y) ---- */
  if (!REDUCE) {
    canvas.addEventListener('pointerdown', (e) => {
      if (!e.isPrimary || (e.pointerType === 'mouse' && e.button !== 0)) return;
      dragging = true; pid = e.pointerId; startX = e.clientX; startOff = dragTarget;
      try { canvas.setPointerCapture(pid); } catch (_) {}
      stage.classList.add('drag');
    });
    canvas.addEventListener('pointermove', (e) => {
      if (!dragging || e.pointerId !== pid) return;
      dragTarget = clamp(startOff + (e.clientX - startX) * 0.0075, -MAX_DRAG, MAX_DRAG);
    });
    const end = (e) => {
      if (!dragging || e.pointerId !== pid) return;
      dragging = false; dragTarget = 0; stage.classList.remove('drag');
      try { canvas.releasePointerCapture(pid); } catch (_) {}
    };
    canvas.addEventListener('pointerup', end);
    canvas.addEventListener('pointercancel', end);
    canvas.addEventListener('lostpointercapture', end);
  }

  /* ---- loop (paused off screen) ---- */
  let running = false, raf = 0, last = 0, visible = true;
  function frame(now) {
    if (!running || dead) return;
    raf = requestAnimationFrame(frame);
    // wall-clock time (cap only long gaps such as a backgrounded tab), so slow devices still open the lid on schedule
    const dt = Math.min(0.25, Math.max(0, (now - last) / 1000)); last = now;
    if (!REDUCE) T += dt;
    pose(dt); updateScreen();
    renderer.render(scene, camera);
  }
  function setRun(on) {
    if (on === running || dead) return;
    running = on;
    if (on) { last = performance.now(); raf = requestAnimationFrame(frame); } else cancelAnimationFrame(raf);
  }

  await fontsReady;
  resize();
  new ResizeObserver(resize).observe(stage);
  addEventListener('orientationchange', resize);

  pose(0); updateScreen();
  renderer.render(scene, camera);          // first frame (throws here if GL is unusable)
  stage.classList.add('on');

  if (REDUCE) {
    // static pose: render again whenever the size changes
    new ResizeObserver(() => { pose(0); renderer.render(scene, camera); }).observe(stage);
  } else {
    new IntersectionObserver((en) => { visible = en[0].isIntersecting; setRun(visible); }, { threshold: 0.01 }).observe(stage);
    setRun(true);
  }
  window.__laptop = { setT: (t) => { T = t; }, get T() { return T; } };
}
