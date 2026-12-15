#!/usr/bin/env node
/**
 * Carousel Wanita — render JSON content into Instagram carousel PNGs.
 *
 * Usage:
 *   node render.js <content.json> [output-dir]
 *
 * Output: slide-01.png, slide-02.png, ... at exactly 1080x1350 (IG portrait 4:5).
 * See ../SKILL.md for the JSON format.
 */
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const FONT_DIR = path.resolve(__dirname, '..', 'assets', 'fonts');
const W = 1080;
const H = 1350;
const DEFAULT_HANDLE = '@coach_haslina.nasir';

// ---------- Themes (soft, feminine palettes) ----------
const THEMES = {
  blush:    { bg1: '#FDF3F3', bg2: '#F5D9DE', ink: '#4A2C33', muted: '#8A6870', accent: '#C9788A', soft: '#EFC3CC', card: 'rgba(255,255,255,.62)', line: 'rgba(201,120,138,.35)' },
  mauve:    { bg1: '#F6EDF1', bg2: '#E3CEDA', ink: '#3F2A37', muted: '#7D6474', accent: '#9C6B86', soft: '#D9BACB', card: 'rgba(255,255,255,.58)', line: 'rgba(156,107,134,.35)' },
  nude:     { bg1: '#FAF4EE', bg2: '#ECDCCD', ink: '#4B3A30', muted: '#85705F', accent: '#B98A6E', soft: '#E3CBB6', card: 'rgba(255,255,255,.6)',  line: 'rgba(185,138,110,.38)' },
  lavender: { bg1: '#F6F3FB', bg2: '#E1D8EF', ink: '#3A3150', muted: '#776E8E', accent: '#8E7BB5', soft: '#D3C7EA', card: 'rgba(255,255,255,.6)',  line: 'rgba(142,123,181,.35)' },
  peach:    { bg1: '#FFF5EF', bg2: '#FBDCCB', ink: '#4F3027', muted: '#8E6A5E', accent: '#DE8670', soft: '#F6C3B0', card: 'rgba(255,255,255,.6)',  line: 'rgba(222,134,112,.38)' },
  sage:     { bg1: '#F5F6F0', bg2: '#DDE3D3', ink: '#33392D', muted: '#6E7663', accent: '#8C9C78', soft: '#C9D3BB', card: 'rgba(255,255,255,.6)',  line: 'rgba(140,156,120,.4)'  },
  plum:     { bg1: '#4E2E3F', bg2: '#2C1823', ink: '#FBEFF2', muted: '#D9BFCB', accent: '#EAB4C3', soft: '#7A4A61', card: 'rgba(255,255,255,.08)', line: 'rgba(234,180,195,.35)', btnInk: '#2C1823' },
};

// ---------- CTA presets ----------
const CTAS = {
  kurus: {
    script: 'Jom sertai',
    title: 'Program *Kurus Cantik Sihat*',
    sub: 'bersama Coach Haslina',
    button: 'DM / Komen <b>CANTIK</b>',
    note: 'Saya akan bantu awak langkah demi langkah ♡',
  },
  coaching: {
    script: 'Jom sertai',
    title: 'Program *Coaching Online*',
    sub: 'bersama Coach Haslina',
    button: 'DM <b>CANTIK</b>',
    note: 'Bimbingan peribadi, dari rumah sahaja ♡',
  },
};

// ---------- helpers ----------
const esc = (s = '') =>
  String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// *text* -> italic accent, **text** -> bold, \n -> line break
function rich(s = '') {
  return esc(s)
    .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
    .replace(/\*(.+?)\*/g, '<em>$1</em>')
    .replace(/\n/g, '<br>');
}

function fontFaces() {
  const f = (family, file, weight, style = 'normal') =>
    `@font-face{font-family:'${family}';src:url('file://${path.join(FONT_DIR, file)}') format('woff');font-weight:${weight};font-style:${style};}`;
  return [
    f('Playfair', 'PlayfairDisplay-500.woff', 500),
    f('Playfair', 'PlayfairDisplay-700.woff', 700),
    f('Playfair', 'PlayfairDisplay-500Italic.woff', 500, 'italic'),
    f('Playfair', 'PlayfairDisplay-500Italic.woff', 700, 'italic'),
    f('Poppins', 'Poppins-300.woff', 300),
    f('Poppins', 'Poppins-400.woff', 400),
    f('Poppins', 'Poppins-600.woff', 600),
    f('Poppins', 'Poppins-600.woff', 700),
    f('Vibes', 'GreatVibes-400.woff', 400),
  ].join('\n');
}

function css(t) {
  return `
${fontFaces()}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:${W}px;height:${H}px;overflow:hidden}
body{font-family:'Poppins',sans-serif;color:${t.ink};
  background:linear-gradient(160deg,${t.bg1} 0%,${t.bg2} 100%);position:relative;-webkit-font-smoothing:antialiased}
em{font-family:'Playfair';font-style:italic;color:${t.accent};font-weight:500}
b{font-weight:600}

/* decor */
.blob{position:absolute;border-radius:50%;filter:blur(2px);opacity:.55}
.b1{width:520px;height:520px;right:-180px;top:-140px;background:radial-gradient(circle at 35% 35%,${t.soft},transparent 70%)}
.b2{width:460px;height:460px;left:-200px;bottom:-120px;background:radial-gradient(circle at 60% 40%,${t.soft},transparent 70%)}
.arch{position:absolute;left:90px;right:90px;top:170px;bottom:150px;border:2px solid ${t.line};
  border-radius:440px 440px 28px 28px;pointer-events:none}
.spark{position:absolute;color:${t.accent};opacity:.7;font-size:34px;line-height:1}

/* header */
.hdr{position:absolute;top:56px;left:72px;right:72px;display:flex;align-items:center;justify-content:space-between;z-index:5}
.who{display:flex;align-items:center;gap:18px}
.ava{width:64px;height:64px;border-radius:50%;display:grid;place-items:center;
  background:linear-gradient(135deg,${t.accent},${t.soft});color:#fff;font-family:'Vibes';font-size:40px;
  box-shadow:0 0 0 4px ${t.bg1},0 0 0 6px ${t.line}}
.handle{font-size:30px;font-weight:600;letter-spacing:.3px}
.handle small{display:block;font-size:20px;font-weight:300;color:${t.muted};letter-spacing:1.5px;text-transform:uppercase;margin-top:2px}
.count{font-family:'Playfair';font-style:italic;font-size:30px;color:${t.muted}}

/* footer */
.ftr{position:absolute;bottom:56px;left:72px;right:72px;display:flex;align-items:center;justify-content:space-between;z-index:5}
.dots{display:flex;gap:10px}
.dots i{width:10px;height:10px;border-radius:10px;background:${t.line}}
.dots i.on{width:34px;background:${t.accent}}
.swipe{font-size:22px;letter-spacing:3px;text-transform:uppercase;color:${t.muted};font-weight:400}
.swipe span{color:${t.accent};font-size:28px;margin-left:8px}

/* content area */
.area{position:absolute;left:120px;right:120px;top:230px;bottom:190px;display:flex;flex-direction:column;justify-content:center;z-index:4}
.kicker{display:inline-block;align-self:flex-start;font-size:22px;letter-spacing:4px;text-transform:uppercase;font-weight:600;
  color:${t.accent};border:2px solid ${t.line};border-radius:100px;padding:10px 26px;margin-bottom:34px}
.script{font-family:'Vibes';color:${t.accent};font-size:84px;line-height:1;margin-bottom:6px}
.title{font-family:'Playfair';font-weight:700;line-height:1.12;font-size:96px;letter-spacing:-.5px}
.subtitle{margin-top:34px;font-size:34px;line-height:1.5;font-weight:300;color:${t.muted}}
.center{text-align:center;align-items:center}
.center .kicker{align-self:center}
.divider{width:120px;height:2px;background:${t.accent};opacity:.6;margin:34px 0}
.center .divider{margin:34px auto}

/* photo cover */
.photo{position:absolute;inset:0;background-size:cover;background-repeat:no-repeat;z-index:1}
.photo-fade{position:absolute;inset:0;z-index:2;background:
  linear-gradient(180deg,${t.bg1}F5 0%,${t.bg1}D0 10%,${t.bg1}00 22%,${t.bg1}00 46%,${t.bg1}E6 64%,${t.bg1} 76%,${t.bg2} 100%)}
.area-photo{position:absolute;left:100px;right:100px;bottom:150px;z-index:4;display:flex;flex-direction:column}
.area-photo .title{font-size:84px}
.area-photo .kicker{margin-bottom:24px;background:${t.bg1}}
.area-photo .subtitle{margin-top:20px;font-size:32px}
.photo-fade.compact{background:linear-gradient(180deg,${t.bg1}F5 0%,${t.bg1}D0 10%,${t.bg1}00 22%,${t.bg1}00 62%,${t.bg1}E6 76%,${t.bg1} 85%,${t.bg2} 100%)}
.area-photo.compact{bottom:140px}
.area-photo.compact .title{font-size:64px}
.area-photo.compact .kicker{margin-bottom:16px}
.area-photo.compact .subtitle{margin-top:12px;font-size:28px}

/* point slide */
.num{font-family:'Playfair';font-style:italic;font-size:200px;line-height:.9;color:${t.accent};opacity:.9}
.ptitle{font-family:'Playfair';font-weight:700;font-size:76px;line-height:1.15;margin-top:14px}
.body{margin-top:30px;font-size:38px;line-height:1.6;font-weight:300}
.card{background:${t.card};border:1.5px solid ${t.line};border-radius:36px;padding:44px 48px;margin-top:38px;
  backdrop-filter:blur(6px);box-shadow:0 20px 50px -30px rgba(80,40,50,.35)}
.card .body{margin-top:0}

/* list slide */
.list{list-style:none;margin-top:34px;display:flex;flex-direction:column;gap:22px}
.list li{display:flex;gap:22px;align-items:flex-start;font-size:33px;line-height:1.45;font-weight:300;
  background:${t.card};border:1.5px solid ${t.line};border-radius:26px;padding:24px 30px}
.list li .ic{flex:0 0 auto;width:44px;height:44px;border-radius:50%;background:${t.accent};color:#fff;
  display:grid;place-items:center;font-size:22px;font-weight:600;margin-top:2px}

/* quote slide */
.qmark{font-family:'Playfair';font-size:240px;line-height:.6;color:${t.accent};opacity:.5;height:110px}
.qtext{font-family:'Playfair';font-style:italic;font-weight:500;font-size:64px;line-height:1.3}
.qby{margin-top:36px;font-size:26px;letter-spacing:4px;text-transform:uppercase;color:${t.muted}}

/* cta slide */
.cta .title{font-size:84px}
.ctasub{font-size:36px;font-weight:300;color:${t.muted};margin-top:18px}
.btn{display:inline-block;margin-top:56px;padding:30px 64px;border-radius:100px;font-size:40px;font-weight:400;letter-spacing:1px;
  color:${t.btnInk || '#fff'};background:linear-gradient(135deg,${t.accent},${shade(t.accent)});box-shadow:0 22px 40px -18px ${t.accent}}
.btn b{font-weight:700;letter-spacing:4px}
.note{margin-top:34px;font-size:28px;color:${t.muted};font-weight:300}
`;
}

// resolve an image path (relative to the content JSON) to a file:// URL
function imgUrl(p, cfg) {
  if (/^(https?|file|data):/.test(p)) return p;
  return 'file://' + path.resolve(cfg._dir || '.', p);
}

// darken a #rrggbb colour a little for gradients
function shade(hex, amt = -28) {
  const n = parseInt(hex.slice(1), 16);
  const c = (v) => Math.max(0, Math.min(255, v + amt));
  const r = c(n >> 16), g = c((n >> 8) & 255), b = c(n & 255);
  return '#' + ((1 << 24) + (r << 16) + (g << 8) + b).toString(16).slice(1);
}

function chrome(i, total, handle, label, cfgAvatar = 'H') {
  const dots = Array.from({ length: total }, (_, k) => `<i class="${k === i ? 'on' : ''}"></i>`).join('');
  const last = i === total - 1;
  const initial = cfgAvatar;
  return `
  <div class="blob b1"></div><div class="blob b2"></div>
  <div class="hdr">
    <div class="who"><div class="ava">${esc(initial)}</div>
      <div class="handle">${esc(handle)}<small>${esc(label)}</small></div></div>
    <div class="count">${String(i + 1).padStart(2, '0')} / ${String(total).padStart(2, '0')}</div>
  </div>
  <div class="ftr">
    <div class="dots">${dots}</div>
    <div class="swipe">${last ? 'Save &amp; share <span>♡</span>' : 'Swipe <span>→</span>'}</div>
  </div>`;
}

function slideBody(s, cfg, t) {
  switch (s.type) {
    case 'cover':
      if (s.image) return `
      <div class="photo" style="background-image:url('${imgUrl(s.image, cfg)}');background-position:${s.imagePosition || '50% 25%'}"></div>
      <div class="photo-fade${s.compact ? ' compact' : ''}"${s.fadeStart != null ? ` style="background:linear-gradient(180deg,${t.bg1}F5 0%,${t.bg1}D0 10%,${t.bg1}00 22%,${t.bg1}00 ${s.fadeStart}%,${t.bg1}E6 ${s.fadeStart + 12}%,${t.bg1} ${s.fadeStart + 20}%,${t.bg2} 100%)"` : ''}></div>
      <div class="area-photo center${s.compact ? ' compact' : ''}"${s.textBottom != null ? ` style="bottom:${s.textBottom}px"` : ''}>
        ${s.kicker ? `<div class="kicker">${rich(s.kicker)}</div>` : ''}
        ${s.script ? `<div class="script">${rich(s.script)}</div>` : ''}
        <div class="title" data-fit="330"${s.titleSize ? ` style="font-size:${s.titleSize}px"` : ''}>${rich(s.title)}</div>
        ${s.subtitle ? `<div class="subtitle"${s.subSize ? ` style="font-size:${s.subSize}px"` : ''}>${rich(s.subtitle)}</div>` : ''}
      </div>`;
      return `
      <div class="arch"></div>
      <span class="spark" style="left:150px;top:300px">✦</span>
      <span class="spark" style="right:160px;top:420px;font-size:24px">✦</span>
      <span class="spark" style="right:190px;bottom:250px">✧</span>
      <div class="area center">
        ${s.kicker ? `<div class="kicker">${rich(s.kicker)}</div>` : ''}
        ${s.script ? `<div class="script">${rich(s.script)}</div>` : ''}
        <div class="title" data-fit="600">${rich(s.title)}</div>
        ${s.subtitle ? `<div class="divider"></div><div class="subtitle">${rich(s.subtitle)}</div>` : ''}
      </div>`;
    case 'point':
      return `
      <span class="spark" style="right:140px;top:250px">✦</span>
      <div class="area">
        <div class="num">${esc(s.number != null ? String(s.number).padStart(2, '0') : '✦')}</div>
        <div class="ptitle" data-fit="330">${rich(s.title)}</div>
        <div class="card"><div class="body" data-fit="440">${rich(s.body)}</div></div>
      </div>`;
    case 'list':
      return `
      <div class="area">
        ${s.kicker ? `<div class="kicker">${rich(s.kicker)}</div>` : ''}
        <div class="ptitle" data-fit="260">${rich(s.title)}</div>
        <ul class="list" data-fit="640">${(s.items || [])
          .map((it, k) => `<li><span class="ic">${s.numbered === false ? '✓' : k + 1}</span><span>${rich(it)}</span></li>`)
          .join('')}</ul>
      </div>`;
    case 'quote':
      return `
      <div class="arch"></div>
      <div class="area center">
        <div class="qmark">“</div>
        <div class="qtext" data-fit="560">${rich(s.text)}</div>
        ${s.by ? `<div class="qby">— ${rich(s.by)}</div>` : ''}
      </div>`;
    case 'text':
      return `
      <div class="area${s.center ? ' center' : ''}">
        ${s.kicker ? `<div class="kicker">${rich(s.kicker)}</div>` : ''}
        ${s.title ? `<div class="ptitle" data-fit="300">${rich(s.title)}</div>` : ''}
        <div class="body" data-fit="560">${rich(s.body)}</div>
      </div>`;
    case 'cta': {
      const base = CTAS[s.variant || cfg.cta] || CTAS.kurus;
      const c = { ...base, ...s };
      return `
      <div class="arch"></div>
      <span class="spark" style="left:160px;top:320px">✦</span>
      <span class="spark" style="right:170px;top:380px;font-size:24px">✧</span>
      <span class="spark" style="left:200px;bottom:260px;font-size:26px">✦</span>
      <div class="area center cta">
        ${c.lead ? `<div class="subtitle" style="margin:0 0 30px">${rich(c.lead)}</div>` : ''}
        <div class="script">${rich(c.script)}</div>
        <div class="title" data-fit="330">${rich(c.title)}</div>
        <div class="ctasub">${rich(c.sub)}</div>
        <div><div class="btn">${c.button}</div></div>
        ${c.note ? `<div class="note">${rich(c.note)}</div>` : ''}
      </div>`;
    }
    default:
      throw new Error(`Unknown slide type: ${s.type}`);
  }
}

function pageHtml(s, i, total, cfg, t) {
  return `<!doctype html><html><head><meta charset="utf-8"><style>${css(t)}</style></head>
<body>${chrome(i, total, cfg.handle, cfg.label, cfg.avatar || 'H')}${slideBody(s, cfg, t)}
<script>
  // shrink any [data-fit] element until it fits within its max height (px)
  document.fonts.ready.then(() => {
    document.querySelectorAll('[data-fit]').forEach(el => {
      const max = +el.dataset.fit;
      let fs = parseFloat(getComputedStyle(el).fontSize);
      const kids = el.querySelectorAll('li');
      while (el.scrollHeight > max && fs > 18) {
        fs -= 2;
        if (kids.length) kids.forEach(k => k.style.fontSize = fs + 'px'); else el.style.fontSize = fs + 'px';
      }
    });
    document.body.dataset.ready = '1';
  });
</script></body></html>`;
}

async function main() {
  const [input, outArg] = process.argv.slice(2);
  if (!input) {
    console.error('Usage: node render.js <content.json> [output-dir]');
    process.exit(1);
  }
  const cfg = JSON.parse(fs.readFileSync(input, 'utf8'));
  cfg.handle = cfg.handle || DEFAULT_HANDLE;
  if (!cfg.handle.startsWith('@')) cfg.handle = '@' + cfg.handle;
  cfg.label = cfg.label || 'Coach Haslina';
  cfg.cta = cfg.cta || 'kurus';
  cfg._dir = path.dirname(path.resolve(input));
  const t = THEMES[cfg.theme] || THEMES.nude;

  const slides = [...(cfg.slides || [])];
  if (!slides.length) throw new Error('No slides in content file');
  if (slides[slides.length - 1].type !== 'cta') slides.push({ type: 'cta' });

  const out = path.resolve(outArg || path.join(path.dirname(input), 'carousel-output'));
  fs.mkdirSync(out, { recursive: true });

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  const files = [];
  for (let i = 0; i < slides.length; i++) {
    const htmlFile = path.join(out, `.slide-${i + 1}.html`);
    fs.writeFileSync(htmlFile, pageHtml(slides[i], i, slides.length, cfg, t));
    await page.goto('file://' + htmlFile);
    await page.waitForSelector('body[data-ready="1"]', { timeout: 15000 });
    const png = path.join(out, `slide-${String(i + 1).padStart(2, '0')}.png`);
    await page.screenshot({ path: png, clip: { x: 0, y: 0, width: W, height: H } });
    fs.unlinkSync(htmlFile);
    files.push(png);
  }
  await browser.close();
  console.log(`Rendered ${files.length} slides (${W}x${H}) to ${out}`);
  files.forEach((f) => console.log('  ' + f));
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
