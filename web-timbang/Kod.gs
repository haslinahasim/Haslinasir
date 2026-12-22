/**
 * Web timbang & leaderboard klien. Tampal semua kod ini dalam Apps Script (dari Google Sheet).
 * Langkah pasang: PANDUAN.md
 * @OnlyCurrentDoc
 *
 * Nota: fungsi tanpa "_" di hujung nama boleh dipanggil dari web, jadi jangan pulangkan data peribadi daripadanya.
 */
const HARI = [1, 5, 10, 15, 20, 25, 30];
const ZON = 'Asia/Kuala_Lumpur';
const HAD_PELIK = 5; // perubahan melebihi % ini perlu semakan coach

/* ---------- Pasang (coach jalankan sekali) ---------- */

function sediakan() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  ss.setSpreadsheetTimeZone(ZON);
  const cipta = (nama, tajuk) => {
    let s = ss.getSheetByName(nama);
    if (s) return null;
    s = ss.insertSheet(nama);
    s.getRange(1, 1, 1, tajuk.length).setValues([tajuk]).setFontWeight('bold')
      .setBackground('#8B5E3C').setFontColor('#FFFFFF');
    s.setFrozenRows(1);
    return s;
  };
  const t = cipta('Tetapan', ['Perkara', 'Nilai']);
  if (t) {
    t.getRange(2, 1, 2, 2).setValues([
      ['Tarikh Hari 1', new Date()],
      ['Kod group', 'SIHAT' + (100 + Math.floor(Math.random() * 900))]]);
    t.getRange('B2').setNumberFormat('dd/mm/yyyy');
  }
  const k = cipta('Klien', ['Nama', 'PIN', 'Papar nama', 'Daftar pada']);
  if (k) k.getRange('B:B').setNumberFormat('@');
  const r = cipta('Rekod', ['Masa', 'Nama', 'Kitaran', 'Hari', 'Berat (kg)', 'Status', 'Tempoh']);
  if (r) {
    r.getRange('F2:F').setDataValidation(SpreadsheetApp.newDataValidation()
      .requireValueInList(['OK', 'SEMAK', 'TOLAK'], true).build());
  }
  cipta('Leaderboard', ['Leaderboard']);
  tulisPapan_();
}

function onOpen() {
  SpreadsheetApp.getUi().createMenu('Leaderboard').addItem('Kemas kini', 'kemasKini').addToUi();
  kemasKini();
}

function onEdit(e) {
  const nama = e && e.range ? e.range.getSheet().getName() : '';
  if (nama === 'Rekod' || nama === 'Tetapan' || nama === 'Klien') kemasKini();
}

function kemasKini() {
  if (SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Leaderboard')) tulisPapan_();
}

/* ---------- Web ---------- */

function doGet() {
  return HtmlService.createHtmlOutput(HALAMAN)
    .setTitle('Timbang & leaderboard')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

function daftar(p) {
  const nama = rapi_(p && p.nama), pin = String((p && p.pin) || '');
  if (!/^[\p{L}][\p{L} .'’@\/-]{1,39}$/u.test(nama)) throw new Error('Nama mesti 2 hingga 40 huruf, tanpa nombor.');
  if (!/^\d{4}$/.test(pin)) throw new Error('PIN mesti 4 angka.');
  return kunci_(() => {
    if (kecil_(p.kod) !== kecil_(tetapan_().kod)) throw new Error('Kod group tidak betul. Semak dalam WhatsApp group.');
    const s = sheet_('Klien');
    if (klien_().some(k => kecil_(k.nama) === kecil_(nama))) {
      throw new Error('Nama ini sudah didaftarkan. Kalau itu anda, pilih "Saya sudah daftar". Kalau bukan, tambah nama bapa.');
    }
    const baris = s.getLastRow() + 1;
    s.getRange(baris, 2).setNumberFormat('@');
    s.getRange(baris, 1, 1, 4).setValues([[nama, pin, p.papar ? 'Ya' : 'Tidak', new Date()]]);
    return keadaan_(nama);
  });
}

function masuk(p) {
  return keadaan_(sahkan_(p).nama);
}

function hantar(p) {
  const kg = Math.round(Number(String((p && p.berat) || '').replace(',', '.')) * 10) / 10;
  if (!(kg >= 25 && kg <= 350)) throw new Error('Semak berat anda. Contoh: 72.4');
  return kunci_(() => {
    const nama = sahkan_(p).nama, i = info_();
    if (i.belumMula) throw new Error('Program belum bermula. Jumpa pada ' + i.mula + '.');
    const semua = rekod_(), r = semua[kecil_(nama)] || {};
    const k = i.kitaran, t = i.titik, asas = asas_(r, k), asal = r[k + '-1'];
    // Tiada berat mula, atau berat mula baru dimasukkan dalam tempoh ini: simpan sebagai Hari 1.
    const keHari1 = t === 1 || asas === null || (asal && asal.tempoh === t);
    const slot = [[k, keHari1 ? 1 : t]];
    if (t === 1 && k > 1 && asas_(r, k - 1) !== null && !r[(k - 1) + '-30']) slot.push([k - 1, 30]);
    const lepas = sebelum_(r, slot[0][0], slot[0][1]);
    const ubah = lepas === null ? 0 : Math.abs(lepas - kg) / lepas * 100;
    if (ubah > HAD_PELIK && !p.sah) return { sahkan: true, lepas: lepas, berat: kg };
    slot.forEach(x => {
      const ada = r[x[0] + '-' + x[1]];
      const status = ada && ada.berat === kg && ada.status === 'OK' ? 'OK' : ubah > HAD_PELIK ? 'SEMAK' : 'OK';
      const s = sheet_('Rekod');
      s.getRange(ada ? ada.baris : s.getLastRow() + 1, 1, 1, 7)
        .setValues([[new Date(), nama, x[0], x[1], kg, status, t]]);
    });
    tulisPapan_();
    return keadaan_(nama);
  });
}

function papan(p) {
  const nama = sahkan_(p).nama, i = info_();
  const k = Number(p.kitaran), h = Number(p.hari);
  if (HARI.indexOf(h) < 1 || !(k >= 1 && k <= i.kitaran)) throw new Error('Pilihan tidak sah.');
  return papanUmum_(nama, k, h);
}

/* ---------- Kiraan ---------- */

function info_() {
  const t = tetapan_();
  const hariIni = Utilities.formatDate(new Date(), ZON, 'yyyy-MM-dd');
  const d = Math.round((Date.parse(hariIni) - Date.parse(t.mula)) / 864e5);
  const tarikh = n => new Date(Date.parse(t.mula) + n * 864e5).toISOString().slice(0, 10).split('-').reverse().join('/');
  if (d < 0) return { belumMula: true, mula: tarikh(0) };
  const kitaran = Math.floor(d / 30) + 1, hari = d % 30 + 1;
  const titik = HARI.filter(h => h <= hari).pop();
  const depan = HARI.filter(h => h > hari)[0] || 31;
  return { kitaran: kitaran, hari: hari, titik: titik, depan: depan === 31 ? 1 : depan,
    tarikhDepan: tarikh((kitaran - 1) * 30 + depan - 1) };
}

function ok_(r, k, h) {
  const x = r[k + '-' + h];
  return x && x.status === 'OK' ? x.berat : null;
}

/** Berat mula kitaran: Hari 1, atau Hari 30 kitaran sebelumnya. */
function asas_(r, k) {
  const b = ok_(r, k, 1);
  return b !== null ? b : k > 1 ? ok_(r, k - 1, 30) : null;
}

function sebelum_(r, k, h) {
  const n = Object.keys(r).map(x => r[x])
    .filter(x => x.status === 'OK' && (x.kitaran < k || (x.kitaran === k && x.hari < h)))
    .sort((a, b) => b.kitaran - a.kitaran || b.hari - a.hari)[0];
  return n ? n.berat : null;
}

function kira_(k, h) {
  const semua = rekod_(), turun = [], usaha = [], belum = [], semak = [];
  klien_().forEach(c => {
    const r = semua[kecil_(c.nama)] || {}, a = asas_(r, k), x = r[k + '-' + h];
    if (x && x.status === 'SEMAK') { semak.push(c); return; }
    const b = ok_(r, k, h);
    if (a === null || b === null) { belum.push(c); return; }
    const d = { nama: c.nama, papar: c.papar, mula: a, kini: b, kg: Math.round((a - b) * 10) / 10,
      pct: Math.round((a - b) / a * 1e4) / 100 };
    (d.kg > 0 ? turun : usaha).push(d);
  });
  const ikutNama = (a, b) => a.nama.localeCompare(b.nama);
  turun.sort((a, b) => b.pct - a.pct || ikutNama(a, b));
  turun.forEach((d, i) => { d.no = i && turun[i - 1].pct === d.pct ? turun[i - 1].no : i + 1; });
  usaha.sort(ikutNama);
  return { turun: turun, usaha: usaha, belum: belum, semak: semak };
}

/** Untuk klien lain: % sahaja. Kg bersama % membolehkan berat sebenar dikira balik. */
function papanUmum_(nama, k, h) {
  const p = kira_(k, h), saya = d => kecil_(d.nama) === kecil_(nama);
  const n = d => d.papar || saya(d) ? d.nama : 'Peserta';
  return { kitaran: k, hari: h,
    turun: p.turun.map(d => ({ no: d.no, nama: n(d), pct: d.pct, saya: saya(d) })),
    usaha: p.usaha.map(d => ({ nama: n(d), saya: saya(d) })) };
}

function keadaan_(nama) {
  const i = info_();
  if (i.belumMula) return { nama: nama, info: i };
  const r = rekod_()[kecil_(nama)] || {}, k = i.kitaran, asas = asas_(r, k), sejarah = [];
  HARI.forEach(h => {
    const x = r[k + '-' + h], b = h === 1 && !x ? asas : x ? x.berat : null;
    if (b !== null) sejarah.push({ hari: h, berat: b, status: x ? x.status : 'OK' });
  });
  const lama = i.titik === 1 && k > 1;
  const t = r[k + '-' + i.titik], asal = r[k + '-1'];
  return { nama: nama, info: i, sejarah: sejarah,
    sudah: Boolean(t || (asal && asal.tempoh === i.titik)),
    papan: i.titik === 1 && !lama ? null : papanUmum_(nama, lama ? k - 1 : k, lama ? 30 : i.titik) };
}

/* ---------- Data ---------- */

function sheet_(n) {
  const s = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(n);
  if (!s) throw new Error('Web belum siap dipasang. Coach perlu jalankan "sediakan".');
  return s;
}

function data_(n) {
  return sheet_(n).getDataRange().getValues().slice(1);
}

function rapi_(s) { return String(s || '').trim().replace(/\s+/g, ' '); }
function kecil_(s) { return rapi_(s).toLowerCase(); }

function tetapan_() {
  const v = {};
  data_('Tetapan').forEach(b => { v[b[0]] = b[1]; });
  const d = v['Tarikh Hari 1'];
  if (!d || typeof d.getTime !== 'function') throw new Error('Tarikh Hari 1 dalam sheet Tetapan tidak sah.');
  if (!rapi_(v['Kod group'])) throw new Error('Kod group dalam sheet Tetapan kosong.');
  const zon = SpreadsheetApp.getActiveSpreadsheet().getSpreadsheetTimeZone();
  return { mula: Utilities.formatDate(d, zon, 'yyyy-MM-dd'), kod: v['Kod group'] };
}

function klien_() {
  return data_('Klien').filter(b => rapi_(b[0])).map(b => ({
    nama: rapi_(b[0]), pin: String(b[1]).padStart(4, '0'), papar: kecil_(b[2]) === 'ya' }));
}

function rekod_() {
  const semua = {};
  data_('Rekod').forEach((b, i) => {
    if (!rapi_(b[1])) return;
    const n = kecil_(b[1]);
    (semua[n] = semua[n] || {})[b[2] + '-' + b[3]] = { baris: i + 2, kitaran: Number(b[2]), hari: Number(b[3]),
      berat: Number(b[4]), status: String(b[5]).trim().toUpperCase(), tempoh: Number(b[6]) };
  });
  return semua;
}

function sahkan_(p) {
  const n = kecil_(p && p.nama), cache = CacheService.getScriptCache();
  const id = 'pin-' + Utilities.base64Encode(n, Utilities.Charset.UTF_8).slice(0, 200);
  const cuba = Number(cache.get(id) || 0);
  if (cuba >= 5) throw new Error('Terlalu banyak cubaan. Cuba lagi selepas 15 minit.');
  const k = klien_().filter(x => kecil_(x.nama) === n)[0];
  if (!k || k.pin !== String(p.pin || '')) {
    cache.put(id, String(cuba + 1), 900);
    throw new Error('Nama atau PIN tidak betul. Lupa PIN? Tanya coach.');
  }
  if (cuba) cache.remove(id);
  return k;
}

function kunci_(fn) {
  const l = LockService.getScriptLock();
  if (!l.tryLock(20000)) throw new Error('Ramai sedang hantar. Cuba lagi sebentar.');
  try { return fn(); } finally { SpreadsheetApp.flush(); l.releaseLock(); }
}

/** Sheet untuk coach sahaja: ada berat sebenar. */
function tulisPapan_() {
  const s = sheet_('Leaderboard'), i = info_(), b = [];
  const tambah = x => b.push(x.concat(['', '', '', '', '', '']).slice(0, 6));
  if (i.belumMula) tambah(['Program bermula ' + i.mula]);
  else {
    const lama = i.titik === 1 && i.kitaran > 1;
    const k = lama ? i.kitaran - 1 : i.kitaran, h = lama ? 30 : i.titik, p = kira_(k, h);
    tambah(['Kitaran ' + k + ', Hari ' + h]);
    if (h === 1) {
      tambah(['Sudah timbang', p.turun.length + p.usaha.length]);
    } else {
      tambah(['No', 'Nama', 'Turun (%)', 'Turun (kg)', 'Berat mula', 'Berat kini']);
      p.turun.concat(p.usaha).forEach(d => tambah([d.no || '', d.nama, d.pct, d.kg, d.mula, d.kini]));
    }
    tambah(['']);
    tambah(['Perlu semakan coach (tukar Status dalam sheet Rekod)', p.semak.length]);
    p.semak.forEach(c => tambah(['', c.nama]));
    tambah(['Belum timbang', p.belum.length]);
    p.belum.forEach(c => tambah(['', c.nama]));
  }
  s.clearContents();
  s.getRange(1, 1, b.length, 6).setValues(b);
}

/* ---------- Halaman ---------- */

const HALAMAN = `<!DOCTYPE html>
<html lang="ms"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Poppins:wght@400;600&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
body{margin:0;background:#F7F0E6;color:#3E2A1C;font:16px/1.55 Poppins,Arial,sans-serif;border-top:10px solid #8B5E3C}
main{max-width:520px;margin:auto;padding:32px 20px 48px}
h1,h2{font-family:'Playfair Display',Georgia,serif;line-height:1.12;margin:0 0 12px;text-wrap:balance}
h1{font-size:38px}h2{font-size:28px}
p{margin:0 0 18px}
label{display:block;font-weight:600;margin:0 0 6px}
input:not([type=checkbox]),select{width:100%;height:54px;font:inherit;font-size:18px;padding:0 16px;margin:0 0 18px;border:2px solid #D9C6AF;border-radius:14px;background:#FFFDF9;color:inherit}
#berat{height:84px;font-size:42px;font-weight:600;text-align:center}
.cek{display:flex;gap:12px;align-items:flex-start;font-weight:400;margin-bottom:22px}
.cek input{width:24px;height:24px;flex:none;accent-color:#8B5E3C}
button{width:100%;min-height:54px;font:600 17px Poppins,Arial,sans-serif;border:2px solid #8B5E3C;border-radius:14px;background:#8B5E3C;color:#fff;margin:0 0 12px;padding:8px 16px;cursor:pointer}
button.dua{background:transparent;color:#74492A}
button:disabled{opacity:.55}
:focus-visible{outline:3px solid #C99A4B;outline-offset:2px}
.kecil{font-size:14px;color:#74492A}
#ralat{background:#FBE3DC;color:#7C2314;border-radius:14px;padding:12px 16px}
.result{background:#8B5E3C;color:#fff;border-radius:20px;padding:24px;margin:0 0 24px;text-align:center}
.result strong{display:block;font:700 56px/1.1 'Playfair Display',Georgia,serif}
.result p{margin:6px 0 0}
ol,ul{list-style:none;margin:0 0 20px;padding:0}
li{display:flex;align-items:center;gap:12px;background:#FFFDF9;border:2px solid #E9DCCB;border-radius:14px;padding:9px 14px;margin:0 0 8px}
li b{flex:none;width:34px;height:34px;border-radius:50%;background:#E9DCCB;display:grid;place-items:center;font-size:14px}
li span{flex:1;overflow-wrap:anywhere}
li.top b{background:#C99A4B}li.top{border-color:#C99A4B}
li.saya{border-color:#8B5E3C;background:#F1E2CF;font-weight:600}
</style></head><body><main>
<p id="ralat" role="alert" hidden></p>

<section id="s-mula"><h1>Jom timbang hari ini</h1>
<p>Masukkan berat anda dan lihat result serta kedudukan anda terus.</p>
<button type="button" id="pilih-lama">Saya sudah daftar</button>
<button type="button" id="pilih-baru" class="dua">Saya klien baru</button></section>

<form id="s-akaun" hidden><h2 id="t-akaun"></h2>
<label for="nama">Nama</label><input id="nama" autocomplete="name" maxlength="40" required>
<label for="pin">PIN 4 angka</label><input id="pin" type="password" inputmode="numeric" maxlength="4" autocomplete="off" required>
<div id="baru"><p class="kecil">Cipta PIN sendiri dan ingat. Jangan guna PIN bank.</p>
<label for="kod">Kod group</label><input id="kod" autocomplete="off">
<label class="cek"><input id="papar" type="checkbox"><span>Saya setuju nama saya dipapar pada leaderboard. Kalau tidak, saya dipapar sebagai "Peserta".</span></label>
<p class="kecil">Coach menyimpan nama dan berat anda untuk program ini. Klien lain hanya nampak % turun, bukan berat anda.</p></div>
<button>Teruskan</button><button type="button" class="dua" id="balik">Kembali</button></form>

<form id="s-berat" hidden><h2 id="t-berat"></h2><p id="n-berat"></p>
<label for="berat">Berat anda (kg)</label><input id="berat" inputmode="decimal" placeholder="72.4" autocomplete="off" required>
<button>Lihat result saya</button><button type="button" class="dua" id="langkau">Lihat leaderboard dahulu</button></form>

<section id="s-sah" hidden><h2>Betul ke berat ini?</h2><p id="n-sah"></p>
<button type="button" id="sah-ya">Ya, betul</button><button type="button" id="sah-tidak" class="dua">Tidak, betulkan</button></section>

<section id="s-result" hidden><h2 id="t-result"></h2>
<div class="result"><p id="r-atas"></p><strong id="r-besar"></strong><p id="r-bawah"></p></div>
<p id="n-depan"></p>
<button type="button" id="tukar" class="dua">Masukkan berat</button>
<div id="b-papan"><h2>Leaderboard</h2>
<label for="pilih">Hari timbang</label><select id="pilih"></select>
<ol id="senarai"></ol><button type="button" id="semua" class="dua">Lihat semua klien</button>
<div id="b-usaha"><h2>Teruskan usaha!</h2><ul id="usaha"></ul></div></div>
<button type="button" id="keluar" class="dua">Keluar</button></section>
</main>
<script>
{
const $ = id => document.getElementById(id);
const skrin = ['s-mula', 's-akaun', 's-berat', 's-sah', 's-result'];
const HARI = [5, 10, 15, 20, 25, 30];
let akaun = null, k = null, baru = false, papar10 = true, papanKini = null, sibuk = false;

const tunjuk = id => { skrin.forEach(s => { $(s).hidden = s !== id; }); $('ralat').hidden = true; scrollTo(0, 0); };
const ralat = m => { $('ralat').textContent = m; $('ralat').hidden = false; scrollTo(0, 0); };
const panggil = (fn, data, siap) => {
  if (sibuk) return;
  sibuk = true; $('ralat').hidden = true;
  const btn = [...document.querySelectorAll('button')]; btn.forEach(b => { b.disabled = true; });
  const tamat = () => { sibuk = false; btn.forEach(b => { b.disabled = false; }); };
  google.script.run
    .withSuccessHandler(r => { tamat(); siap(r); })
    .withFailureHandler(e => { tamat(); ralat(String(e.message || e).replace(/^(Error: )+/, '')); })[fn](data);
};

const bukaAkaun = b => {
  baru = b;
  $('t-akaun').textContent = b ? 'Daftar klien baru' : 'Selamat kembali';
  $('baru').hidden = !b; $('kod').required = b;
  tunjuk('s-akaun'); $('nama').focus();
};
const bukaBerat = () => {
  const mula = k.sejarah.length === 0;
  $('t-berat').textContent = mula ? 'Berat mula anda' : 'Timbang Hari ' + k.info.titik;
  $('n-berat').textContent = mula ? 'Ini berat asas untuk kira result anda.' : 'Timbang waktu pagi sebelum makan supaya bacaan konsisten.';
  $('langkau').hidden = !k.papan;
  tunjuk('s-berat'); $('berat').focus();
};
const terima = r => {
  if (r.sahkan) {
    $('n-sah').textContent = 'Berat lepas ' + r.lepas + ' kg, sekarang ' + r.berat + ' kg. Bezanya besar, jadi coach akan semak dahulu sebelum masuk leaderboard.';
    tunjuk('s-sah'); return;
  }
  k = r; $('berat').value = ''; result();
};
const result = () => {
  tunjuk('s-result');
  const i = k.info, s = k.sejarah || [], akhir = s[s.length - 1], asas = s[0];
  $('t-result').textContent = 'Hai ' + k.nama;
  let a = 'Berat mula anda', b = asas ? asas.berat + ' kg' : 'Belum ada', c = 'Disimpan. Result keluar pada timbangan seterusnya.';
  if (i.belumMula) { a = 'Pendaftaran berjaya'; b = i.mula; c = 'Program bermula pada tarikh ini.'; }
  else if (!asas) c = 'Masukkan berat anda untuk mula.';
  else if (s.some(x => x.status === 'SEMAK')) { a = 'Berat diterima'; b = 'Semakan'; c = 'Coach sedang semak berat anda.'; }
  else if (akhir.hari > 1) {
    const kg = Math.round((asas.berat - akhir.berat) * 10) / 10;
    const no = k.papan && k.papan.hari === akhir.hari && k.papan.turun.find(x => x.saya);
    a = 'Hari 1 hingga Hari ' + akhir.hari;
    if (kg > 0) { b = '-' + kg + ' kg'; c = 'Turun ' + (kg / asas.berat * 100).toFixed(2) + '%' + (no ? '. Kedudukan ' + no.no + ' daripada ' + (k.papan.turun.length + k.papan.usaha.length) + ' klien.' : '.'); }
    else { b = 'Teruskan!'; c = 'Belum turun kali ini. Tanya coach dalam group untuk langkah seterusnya.'; }
  }
  $('r-atas').textContent = a; $('r-besar').textContent = b; $('r-bawah').textContent = c;
  $('n-depan').textContent = i.belumMula ? '' : 'Timbang seterusnya: Hari ' + i.depan + ', ' + i.tarikhDepan;
  $('tukar').hidden = Boolean(i.belumMula);
  $('tukar').textContent = k.sudah ? 'Betulkan berat saya' : 'Masukkan berat';
  $('b-papan').hidden = !k.papan;
  if (!k.papan) return;
  $('pilih').replaceChildren();
  for (let n = i.kitaran; n >= 1; n--) for (const h of [...HARI].reverse()) {
    if (n === i.kitaran && h > i.titik) continue;
    const o = new Option((i.kitaran > 1 ? 'Kitaran ' + n + ', ' : '') + 'Hari ' + h, n + '-' + h);
    o.selected = n === k.papan.kitaran && h === k.papan.hari;
    $('pilih').add(o);
  }
  papar10 = true; lukis(k.papan);
};
const baris = (d, kelas) => {
  const li = document.createElement('li');
  li.className = kelas + (d.saya ? ' saya' : '');
  if (d.no) { const b = document.createElement('b'); b.textContent = d.no; li.append(b); }
  const s = document.createElement('span'); s.textContent = d.nama + (d.saya ? ' (anda)' : ''); li.append(s);
  if (d.no) { const p = document.createElement('div'); p.textContent = d.pct.toFixed(2) + '%'; li.append(p); }
  return li;
};
const lukis = p => {
  papanKini = p;
  const t = papar10 ? p.turun.filter(d => d.no <= 10) : p.turun;
  $('senarai').replaceChildren(...t.map(d => baris(d, d.no <= 3 ? 'top' : '')));
  if (!p.turun.length) { const li = document.createElement('li'); li.textContent = 'Belum ada result untuk hari ini.'; $('senarai').append(li); }
  $('usaha').replaceChildren(...p.usaha.map(d => baris(d, '')));
  $('b-usaha').hidden = papar10 || !p.usaha.length;
  $('semua').hidden = p.turun.length === t.length && papar10 && !p.usaha.length;
  $('semua').textContent = papar10 ? 'Lihat semua klien' : 'Lihat Top 10 sahaja';
};

$('pilih-lama').onclick = () => bukaAkaun(false);
$('pilih-baru').onclick = () => bukaAkaun(true);
$('balik').onclick = () => tunjuk('s-mula');
$('s-akaun').onsubmit = e => {
  e.preventDefault();
  const a = { nama: $('nama').value, pin: $('pin').value };
  panggil(baru ? 'daftar' : 'masuk', { ...a, kod: $('kod').value, papar: $('papar').checked }, r => {
    akaun = a; k = r; $('pin').value = '';
    try { localStorage.setItem('nama', r.nama); } catch (x) {}
    if (r.info.belumMula || r.sudah) result(); else bukaBerat();
  });
};
const kirim = sah => panggil('hantar', { ...akaun, berat: $('berat').value, sah }, terima);
$('s-berat').onsubmit = e => { e.preventDefault(); kirim(false); };
$('sah-ya').onclick = () => kirim(true);
$('sah-tidak').onclick = bukaBerat;
$('langkau').onclick = result;
$('tukar').onclick = bukaBerat;
$('semua').onclick = () => { papar10 = !papar10; lukis(papanKini); };
$('pilih').onchange = () => {
  const [a, b] = $('pilih').value.split('-');
  panggil('papan', { ...akaun, kitaran: a, hari: b }, lukis);
};
$('keluar').onclick = () => { akaun = k = null; $('berat').value = ''; tunjuk('s-mula'); };
try { $('nama').value = localStorage.getItem('nama') || ''; } catch (x) {}
}
</script></body></html>`;
