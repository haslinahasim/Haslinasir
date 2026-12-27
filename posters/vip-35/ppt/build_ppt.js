// Editable PowerPoint of the VIP 35% Lifetime poster (16:9, 13.333" x 7.5").
// Geometry is measured on the 3840x2160 poster: 288 px = 1 inch, font px / 4 = pt.
const path = require("path");
const pptxgen = require("pptxgenjs");
const D = __dirname, IMG = path.join(D, "..", "img");
const p = (v) => v / 288, pt = (v) => v / 4;

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.title = "VIP Program 35% Lifetime";
pres.author = "Team Powerfit Malaysia";

const YELLOW = "F2C14E", RED = "C8161D", CARD = "1B1B1D", FONT = "Arial";
const s = pres.addSlide();
s.background = { path: path.join(D, "bg.png") };

// header
s.addImage({ path: path.join(IMG, "logo-wdt.png"), x: p(123), y: p(130), w: p(261), h: p(128), altText: "WDT logo" });
s.addImage({ path: path.join(IMG, "logo-herbalife.png"), x: p(3485), y: p(158), w: p(234), h: p(64), altText: "Herbalife logo" });
s.addText("TEAM POWERFIT MALAYSIA · TOTAL NUTRITION", { isTextBox: true, x: p(820), y: p(82), w: p(2210), h: p(60), margin: 0,
  align: "center", fontFace: FONT, fontSize: 10.5, bold: true, color: "E8B84A", charSpacing: 4 });
s.addText([{ text: "VIP PROGRAM ", options: { color: "FFFFFF" } }, { text: "35%", options: { color: YELLOW } },
  { text: " LIFETIME", options: { color: "FFFFFF" } }],
  { isTextBox: true, x: p(520), y: p(140), w: p(2810), h: p(170), margin: 0, align: "center", valign: "middle", fontFace: FONT, fontSize: 40, bold: true });

// product cards
const XS = [114, 734, 1352, 1972], TOP = [348, 1228], BOT = [1188, 2070], PW = 580;
const P = [
  ["6X", "Formula 1", "Nutritional Shake", "144.16", "864.96", "f1-group"],
  ["2X", "Formula 3", "Soy & Whey Protein", "120.89", "241.78", "pc-0242"],
  ["2X", "Teamix 100g", "Lemon & Hibiscus", "208.82", "417.64", "pc-0106"],
  ["2X", "Herbal Aloe", "Concentrate", "155.12", "310.24", "pc-0006"],
  ["1X", "TC Formula", "Tablet", "184.89", "184.89", "pc-0077"],
  ["2X", "Omega 3", "Fish Oil", "142.22", "284.44", "pc-0065"],
  ["2X", "Niteworks", "Powder Mix", "286.66", "573.32", "pc-3150"],
  ["1X", "Mixed Fibre", "with Inulin", "138.02", "138.02", "pc-2864"],
];
P.forEach(([q, name, sub, unit, total, img], i) => {
  const r = Math.floor(i / 4), x0 = XS[i % 4], top = TOP[r], dy = r === 0 ? 0 : 882;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(x0 - 2), y: p(top - 2), w: p(PW + 4), h: p(BOT[r] - top + 4),
    fill: { color: CARD }, line: { color: "2C2C2E", width: 0.75 }, rectRadius: 0.09, objectName: `Kad ${name}` });
  s.addImage({ path: path.join(D, `panel-${img}.png`), x: p(x0), y: p(top), w: p(PW), h: p(510), altText: name });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(x0 + 24), y: p(top + 24), w: p(113), h: p(71), fill: { color: RED }, line: { color: RED, width: 0 }, rectRadius: 0.04 });
  s.addText(q, { isTextBox: true, x: p(x0 + 24), y: p(top + 24), w: p(113), h: p(71), margin: 0, align: "center", valign: "middle", fontFace: FONT, fontSize: 12.5, bold: true, color: "FFFFFF" });
  s.addText(name, { isTextBox: true, x: p(x0 + 38), y: p(875 + dy), w: p(520), h: p(82), margin: 0, valign: "middle", fontFace: FONT, fontSize: 18, bold: true, color: "FFFFFF" });
  s.addText(sub, { isTextBox: true, x: p(x0 + 38), y: p(952 + dy), w: p(520), h: p(40), margin: 0, valign: "middle", fontFace: FONT, fontSize: 8.5, color: "B9B9BD" });
  s.addShape(pres.shapes.LINE, { x: p(x0 + 38), y: p(1018 + dy), w: p(500), h: 0, line: { color: "38383B", width: 0.75 } });
  s.addText(`RM${unit} / unit`, { isTextBox: true, x: p(x0 + 38), y: p(1036 + dy), w: p(520), h: p(46), margin: 0, valign: "middle", fontFace: FONT, fontSize: 9.5, bold: true, color: "FFFFFF" });
  s.addText(`RM${total}`, { isTextBox: true, x: p(x0 + 38), y: p(1082 + dy), w: p(520), h: p(72), margin: 0, valign: "middle", fontFace: FONT, fontSize: 15.5, bold: true, color: YELLOW });
});

// package box
const RX = 2621, RW = 1106;
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(RX), y: p(348), w: p(RW), h: p(679), fill: { color: "FFFFFF" }, line: { color: "FFFFFF", width: 0 }, rectRadius: 0.09, objectName: "Kotak pakej" });
s.addText("PAKEJ TURBO 4X · AUTO REJOIN PROGRAM 4 BULAN", { isTextBox: true, x: p(RX + 52), y: p(382), w: p(1010), h: p(150), margin: 0, valign: "top", fontFace: FONT, fontSize: 14.5, bold: true, color: CARD });
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(2672), y: p(551), w: p(556), h: p(64), fill: { color: YELLOW }, line: { color: YELLOW, width: 0 }, rectRadius: 0.03 });
s.addText("Untuk target turun 7–15 kg", { isTextBox: true, x: p(2672), y: p(551), w: p(556), h: p(64), margin: 0, align: "center", valign: "middle", fontFace: FONT, fontSize: 10, bold: true, color: CARD });
const BUL = [["Dapat 35% seumur hidup di Herbalife", 640], ["Tak perlu membeli tiap bulan", 718],
  ["Boleh buat Turbo 4X cycle untuk fokus target 5–15 kg", 796], ["Reshape badan dengan Total Nutrition", 930]];
BUL.forEach(([t, y]) => {
  s.addShape(pres.shapes.OVAL, { x: p(2674), y: p(y + 8), w: p(36), h: p(36), fill: { color: RED }, line: { color: RED, width: 0 } });
  s.addText("✓", { isTextBox: true, x: p(2674), y: p(y + 8), w: p(36), h: p(36), margin: 0, align: "center", valign: "middle", fontFace: FONT, fontSize: 6.5, bold: true, color: "FFFFFF" });
  s.addText(t, { isTextBox: true, x: p(2735), y: p(y), w: p(950), h: y === 796 ? p(110) : p(52), margin: 0, valign: "top", fontFace: FONT, fontSize: 10.5, bold: true, color: CARD });
});

// price box
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(RX), y: p(1106), w: p(RW), h: p(574), fill: { color: "121213" }, line: { color: YELLOW, width: 2 }, rectRadius: 0.09, objectName: "Kotak harga" });
s.addText("HARGA RETAIL", { isTextBox: true, x: p(2676), y: p(1176), w: p(500), h: p(56), margin: 0, valign: "middle", fontFace: FONT, fontSize: 10, bold: true, color: "FFFFFF" });
s.addText("RM4,428.15", { isTextBox: true, x: p(3121), y: p(1160), w: p(550), h: p(88), margin: 0, align: "right", valign: "middle", fontFace: FONT, fontSize: 18.5, bold: true, color: "FFFFFF" });
s.addShape(pres.shapes.LINE, { x: p(3233), y: p(1200), w: p(438), h: p(16), line: { color: "E0262D", width: 2.25 } });
s.addShape(pres.shapes.LINE, { x: p(2676), y: p(1275), w: p(995), h: 0, line: { color: "444444", width: 0.75, dashType: "dash" } });
s.addText("Harga VIP 35%", { isTextBox: true, x: p(2676), y: p(1328), w: p(420), h: p(56), margin: 0, valign: "middle", fontFace: FONT, fontSize: 11, bold: true, color: "FFFFFF" });
s.addText("RM3,015.29", { isTextBox: true, x: p(3011), y: p(1290), w: p(660), h: p(132), margin: 0, align: "right", valign: "middle", fontFace: FONT, fontSize: 29, bold: true, color: YELLOW });
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(2676), y: p(1436), w: p(995), h: p(110), fill: { color: RED }, line: { color: RED, width: 0 }, rectRadius: 0.03 });
s.addText("JIMAT RM1,412.86", { isTextBox: true, x: p(2676), y: p(1436), w: p(995), h: p(110), margin: 0, align: "center", valign: "middle", fontFace: FONT, fontSize: 14.5, bold: true, color: "FFFFFF" });
s.addText([{ text: "+ Sign up aktivasi member ", options: { color: "FFFFFF", fontSize: 10 } }, { text: "RM64.80", options: { color: YELLOW, bold: true, fontSize: 11.5 } },
  { text: " (jika belum sign up)", options: { color: "FFFFFF", fontSize: 10 } }],
  { isTextBox: true, x: p(2650), y: p(1570), w: p(1050), h: p(60), margin: 0, align: "center", valign: "middle", fontFace: FONT });

// free box + footnote
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(RX), y: p(1759), w: p(RW), h: p(203), fill: { color: "F4C0A9" }, line: { color: "F4C0A9", width: 0 }, rectRadius: 0.09 });
s.addText("FREE dalam group 4 bulan & all access semua program di TPFM", { isTextBox: true, x: p(RX + 60), y: p(1759), w: p(RW - 120), h: p(203), margin: 0, align: "center", valign: "middle", fontFace: FONT, fontSize: 12, bold: true, color: "3A1208" });
s.addText("Harga ikut senarai Herbalife 19 Mei 2026", { isTextBox: true, x: p(2800), y: p(2030), w: p(927), h: p(46), margin: 0, align: "right", valign: "middle", fontFace: FONT, fontSize: 7, color: "8A8A8E" });

pres.writeFile({ fileName: path.join(D, "..", "VIP-Program-35-Lifetime.pptx") }).then((f) => console.log("wrote", f));
