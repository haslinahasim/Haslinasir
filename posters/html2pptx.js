// Turn a landscape poster page (1920x1080 HTML) into an editable PowerPoint slide.
// Usage: node html2pptx.js <poster-dir> <out.pptx> <title> [page.html width height]
// Background and product photo panels become images; cards, badges and boxes become shapes;
// every piece of text becomes its own editable text box (Arial). 1 px = 1/144 in = 0.5 pt.
const path = require("path"), fs = require("fs");
const { chromium } = require("playwright");
const pptxgen = require("pptxgenjs");
const [, , DIR, OUT, TITLE, PAGE = "landscape.html", PW = "1920", PH = "1080"] = process.argv;
const W = +PW, H = +PH, TAG = path.basename(PAGE, ".html");
const ASSET = path.join(DIR, "ppt", TAG);
fs.mkdirSync(ASSET, { recursive: true });
const IN = (v) => v / 144, PT = (v) => v / 2;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
  await p.goto("file://" + path.resolve(DIR, PAGE));
  await p.waitForLoadState("networkidle");
  await p.evaluate(() => document.fonts.ready);

  const data = await p.evaluate(() => {
    const poster = document.querySelector(".poster"), P = poster.getBoundingClientRect();
    const R = (r) => ({ x: r.left - P.left, y: r.top - P.top, w: r.width, h: r.height });
    const hex = (c) => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const v = m[1].split(",").map((s) => parseFloat(s));
      if (v.length > 3 && v[3] === 0) return null; return v.slice(0, 3).map((n) => Math.round(n).toString(16).padStart(2, "0")).join("").toUpperCase(); };
    const INLINE = new Set(["SPAN", "B", "S", "I", "EM", "STRONG"]);
    const shapes = [], texts = [], panels = [], images = [], checks = [], strikes = [];
    let pi = 0;
    for (const el of poster.querySelectorAll("*")) {
      const cs = getComputedStyle(el), r = el.getBoundingClientRect();
      if (cs.display === "none" || r.width === 0 || r.height === 0) continue;
      if (el.classList.contains("ph")) { el.dataset.pi = pi; panels.push({ i: pi++, ...R(r) }); continue; }
      if (el.closest(".ph")) continue;
      if (el.tagName === "IMG") { images.push({ src: el.getAttribute("src"), alt: el.alt, ...R(r) }); continue; }
      // box shape
      let fill = hex(cs.backgroundColor);
      if (!fill && cs.backgroundImage.includes("gradient")) { const m = cs.backgroundImage.match(/rgba?\([^)]+\)/); fill = m && hex(m[0]); }
      const bw = parseFloat(cs.borderTopWidth) || 0, bc = bw ? hex(cs.borderTopColor) : null;
      const inlineRun = INLINE.has(el.tagName) && cs.display === "inline" && el.parentElement.closest(".poster") !== null && [...el.parentElement.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
      if ((fill || bc) && !inlineRun) shapes.push({ fill, line: bc, lw: bw, rad: parseFloat(cs.borderTopLeftRadius) || 0, cls: el.className, ...R(r) });
      if (el.tagName === "LI") { const b4 = getComputedStyle(el, "::before"); checks.push({ x: r.left - P.left, y: r.top - P.top + parseFloat(b4.top), d: parseFloat(b4.width), color: hex(b4.backgroundColor) }); }
      // text container = element with its own visible text node
      if (inlineRun) continue;
      const own = [...el.childNodes].filter((n) => (n.nodeType === 3 && n.textContent.trim()) || (n.nodeType === 1 && INLINE.has(n.tagName) && getComputedStyle(n).display === "inline"));
      if (!own.some((n) => n.nodeType === 3 && n.textContent.trim())) continue;
      const rng = document.createRange(); let box = null;
      for (const n of own) { rng.selectNodeContents(n); for (const q of rng.getClientRects()) { if (!q.width) continue;
        box = box ? { l: Math.min(box.l, q.left), t: Math.min(box.t, q.top), r: Math.max(box.r, q.right), b: Math.max(box.b, q.bottom) } : { l: q.left, t: q.top, r: q.right, b: q.bottom }; } }
      const runs = [];
      const style = (c) => ({ color: hex(c.color), size: parseFloat(c.fontSize), bold: parseInt(c.fontWeight) >= 600, cs: parseFloat(c.letterSpacing) || 0 });
      [...el.childNodes].forEach((n, k) => {
        let t = n.textContent.replace(/\s+/g, " "); if (k === 0) t = t.replace(/^ /, ""); if (k === el.childNodes.length - 1) t = t.replace(/ $/, "");
        if (!t) return;
        if (n.nodeType === 3) runs.push({ t, ...style(cs) });
        else if (n.nodeType === 1 && own.includes(n)) { const c = getComputedStyle(n); runs.push({ t, ...style(c), strike: n.tagName === "S", nowrap: c.whiteSpace === "nowrap" });
          if (n.tagName === "S") { const q = n.getBoundingClientRect(); strikes.push({ x: q.left - P.left, y: q.top - P.top + q.height * 0.52, w: q.width, color: hex(c.textDecorationColor), lw: parseFloat(c.textDecorationThickness) || 2 }); } }
      });
      if (el.tagName === "S") { strikes.push({ x: r.left - P.left, y: r.top - P.top + r.height * 0.52, w: r.width, color: hex(cs.textDecorationColor), lw: parseFloat(cs.textDecorationThickness) || 2 }); runs.forEach((u) => (u.strike = true)); }
      const lh = parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.15;
      texts.push({ runs, align: cs.textAlign === "center" ? "center" : cs.textAlign === "right" ? "right" : "left", lines: Math.round((box.b - box.t) / lh), lh,
        x: box.l - P.left, y: box.t - P.top, w: box.r - box.l, h: box.b - box.t, cls: el.className, cw: R(r) });
    }
    return { shapes, texts, panels, images, checks, strikes };
  });

  // background only
  await p.evaluate(() => document.querySelectorAll(".poster > *").forEach((e) => (e.style.visibility = "hidden")));
  await (await p.$(".poster")).screenshot({ path: path.join(ASSET, "bg.png") });
  await p.evaluate(() => document.querySelectorAll(".poster > *").forEach((e) => (e.style.visibility = "")));
  // photo panels without the badges that sit on top of them
  await p.evaluate(() => document.querySelectorAll(".q,.vp,.vpc1").forEach((e) => (e.style.visibility = "hidden")));
  for (const ph of data.panels) await (await p.$(`.ph[data-pi="${ph.i}"]`)).screenshot({ path: path.join(ASSET, `panel-${ph.i}.png`) });
  await b.close();

  const pres = new pptxgen();
  pres.defineLayout({ name: "POSTER", width: IN(W), height: IN(H) }); pres.layout = "POSTER"; pres.title = TITLE; pres.author = "Team Powerfit Malaysia";
  const s = pres.addSlide();
  s.background = { path: path.join(ASSET, "bg.png") };
  const shapeAt = (o) => {
    const opt = { x: IN(o.x), y: IN(o.y), w: IN(o.w), h: IN(o.h), fill: o.fill ? { color: o.fill } : { type: "none" },
      line: o.line ? { color: o.line, width: PT(o.lw) } : { type: "none" }, objectName: o.cls || "kotak" };
    if (o.rad) { opt.rectRadius = Math.min(IN(o.rad), IN(Math.min(o.w, o.h)) / 2); s.addShape(pres.shapes.ROUNDED_RECTANGLE, opt); }
    else s.addShape(pres.shapes.RECTANGLE, opt);
  };
  // draw boxes in document order, panels right after their card
  data.shapes.forEach(shapeAt);
  data.panels.forEach((ph) => s.addImage({ path: path.join(ASSET, `panel-${ph.i}.png`), x: IN(ph.x), y: IN(ph.y), w: IN(ph.w), h: IN(ph.h), altText: "Gambar produk" }));
  // badges (q, VP chips) must sit above the photo panels
  data.shapes.filter((o) => /\b(q|vp|vpc1)\b/.test(o.cls)).forEach(shapeAt);
  data.images.filter((i) => !/^pc-|f1-group/.test(path.basename(i.src))).forEach((i) =>
    s.addImage({ path: path.resolve(DIR, i.src), x: IN(i.x), y: IN(i.y), w: IN(i.w), h: IN(i.h), altText: i.alt }));
  data.checks.forEach((c) => {
    s.addShape(pres.shapes.OVAL, { x: IN(c.x), y: IN(c.y), w: IN(c.d), h: IN(c.d), fill: { color: c.color }, line: { type: "none" } });
    s.addText("✓", { isTextBox: true, x: IN(c.x), y: IN(c.y), w: IN(c.d), h: IN(c.d), margin: 0, align: "center", valign: "middle", fontFace: "Arial", fontSize: PT(14), bold: true, color: "FFFFFF" });
  });
  data.texts.forEach((t) => {
    t.runs = t.runs.filter((u) => u.size >= 1); // text shrunk to 0 px is hidden in the poster
    if (!t.runs.length || t.w < 2) return;
    const single = t.lines <= 1, pad = single ? Math.max(12, t.w * 0.08) : 6;
    let x = t.x, w = t.w + pad;
    if (t.align === "center") x -= pad / 2; else if (t.align === "right") x -= pad;
    const runs = t.runs.map((u) => ({ text: u.t, options: { color: u.color, fontSize: PT(u.size), bold: u.bold, charSpacing: u.cs ? PT(u.cs) : undefined } }));
    s.addText(runs, { isTextBox: true, x: IN(x), y: IN(t.y), w: IN(w), h: IN(t.h), margin: 0, align: t.align, valign: "middle", fontFace: "Arial",
      wrap: !single, lineSpacing: single ? undefined : PT(t.lh), objectName: t.cls || "teks" });
  });
  data.strikes.forEach((k) => s.addShape(pres.shapes.LINE, { x: IN(k.x), y: IN(k.y), w: IN(k.w), h: 0, line: { color: k.color || "E0262D", width: PT(k.lw) } }));
  await pres.writeFile({ fileName: OUT });
  console.log("wrote", OUT, data.texts.length, "text boxes,", data.shapes.length, "shapes,", data.panels.length, "photos");
})();
