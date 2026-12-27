import os
OUT = os.path.dirname(os.path.abspath(__file__))
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
CSS = '''
*{margin:0;padding:0;box-sizing:border-box}body{background:#ccc}
.poster{width:1240px;height:1754px;position:relative;overflow:hidden;background:#F4ECDF;font-family:Poppins,sans-serif;color:#2E1C14;padding:80px 90px}
h1{font-family:'Playfair Display',serif;font-size:96px;line-height:1.02;color:#5A3620}
h2{font-family:'Playfair Display',serif;font-size:64px;color:#5A3620;line-height:1.1}
.tag{display:inline-block;background:#8B5A2B;color:#fff;font-weight:700;font-size:26px;padding:10px 26px;border-radius:40px;letter-spacing:1px}
.sub{font-size:30px;color:#6A4A32;margin-top:14px}
.card{background:#fff;border-radius:28px;padding:28px 34px;box-shadow:0 8px 24px rgba(90,54,32,.10)}
.row{display:flex;gap:28px;align-items:center;margin-bottom:22px}
.time{flex:0 0 220px;background:#E8D7BE;border-radius:22px;padding:18px 16px;text-align:center}
.time b{display:block;font-size:34px;color:#5A3620}.time span{font-size:22px;color:#6A4A32}
.body{flex:1;font-size:31px;line-height:1.4}
.body b{color:#8B5A2B}
.body .h{font-weight:700;font-size:34px;color:#2E1C14;margin-bottom:4px}
.karbo{border:4px solid #C08A2E;background:#FFF8EA}
.badge{display:inline-block;background:#C08A2E;color:#fff;font-size:19px;font-weight:700;padding:4px 14px;border-radius:20px;margin-left:8px;vertical-align:middle}
.foot{position:absolute;left:90px;right:90px;bottom:50px;font-size:20px;color:#8A6A52;display:flex;justify-content:space-between}
img.pc{height:380px;object-fit:contain;filter:drop-shadow(0 12px 14px rgba(60,30,10,.25))}
ul{padding-left:30px}li{margin-bottom:10px}
'''
def page(n, body):
    open(os.path.join(OUT, f'p-{n:02d}.html'), 'w').write(
        f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body><div class="poster">{body}'
        f'<div class="foot"><span>Ikut sukatan label produk. Hasil berbeza ikut individu.</span><span>{n}/4</span></div></div></body></html>')

def slot(t, s, h, items, karbo=False):
    b = ' <span class="badge">KARBO</span>' if karbo else ''
    return (f'<div class="row"><div class="time"><b>{t}</b><span>{s}</span></div>'
            f'<div class="body card{" karbo" if karbo else ""}"><div class="h">{h}{b}</div>{"<br>".join(items)}</div></div>')

# 1 cover + produk
page(1, '''
<div class="tag">MEAL PLAN HARIAN</div>
<h1 style="margin-top:30px">Shake<br>Sekali Sehari</h1>
<div class="sub" style="font-size:34px">Untuk berat <b>64kg</b> &nbsp;·&nbsp; Karbo <b>sekali sehari</b> sahaja</div>
<div style="display:flex;gap:30px;margin-top:60px">
 <div class="card" style="flex:1;text-align:center"><img class="pc" src="img/pc-0006.png"><div class="h" style="font-weight:800;font-size:34px;margin-top:10px">Aloe</div><div style="font-size:27px;line-height:1.4;margin-top:8px">Sokong penghadaman.<br><b style="color:#8B5A2B">Pagi</b>, ikut sukatan label dalam 500ml air.</div></div>
 <div class="card" style="flex:1;text-align:center"><img class="pc" src="img/pc-0106.png"><div class="h" style="font-weight:800;font-size:34px;margin-top:10px">Tea Mix</div><div style="font-size:27px;line-height:1.4;margin-top:8px">Bantu kekal segar &amp; aktif.<br><b style="color:#8B5A2B">½ sudu teh</b> dalam air panas/sejuk. 2 kali sehari.</div></div>
 <div class="card" style="flex:1;text-align:center"><img class="pc" src="img/pc-4462.png"><div class="h" style="font-weight:800;font-size:34px;margin-top:10px">Shake F1</div><div style="font-size:27px;line-height:1.4;margin-top:8px">Ganti 1 hidangan.<br><b style="color:#8B5A2B">2 scoop</b> + 250ml air sejuk.</div></div>
</div>
<div class="card" style="margin-top:60px;font-size:32px;line-height:1.55">
 <div style="font-weight:800;font-size:34px;color:#5A3620;margin-bottom:12px">Pilih waktu shake anda:</div>
 <b style="color:#8B5A2B">Pilihan A — Shake PAGI</b> (ms 2): sesuai kalau selalu skip sarapan atau sibuk waktu pagi.<br>
 <b style="color:#8B5A2B">Pilihan B — Shake MALAM</b> (ms 3): sesuai kalau selalu makan berat waktu malam.
</div>
''')

# 2 Pilihan A
page(2, '''
<div class="tag">PILIHAN A</div><h2 style="margin:18px 0 28px">Shake Waktu Pagi</h2>
''' + slot('Bangun', 'pagi', 'Aloe', ['Ikut sukatan label dalam 500ml air, sebelum sarapan']) +
slot('Sarapan', '7–9 pagi', 'Shake F1', ['2 scoop + 250ml air sejuk']) +
slot('Snek', '10–11 pagi', 'Tea Mix + buah', ['Tea Mix ½ sudu teh', '1 buah epal / oren / jambu batu']) +
slot('Tengah hari', '12–2 petang', 'Pinggan sihat', ['¼ nasi (½ cawan) / 1 keping roti wholemeal / ubi keledek / kentang rebus', '¼ protein: ayam bakar, ikan, telur, tauhu', '½ sayur'], True) +
slot('Petang', '4–5 petang', 'Tea Mix + protein ringan', ['Tea Mix (cawan kedua)', 'Telur rebus 1–2 biji ATAU yogurt asli']) +
slot('Malam', '7–8 malam', 'Protein + sayur (tanpa karbo)', ['Ikan bakar + sayur campur', 'Ayam masak halia + kangkung', 'Telur dadar + tauhu + sup sayur']))

# 3 Pilihan B
page(3, '''
<div class="tag">PILIHAN B</div><h2 style="margin:18px 0 28px">Shake Waktu Malam</h2>
''' + slot('Bangun', 'pagi', 'Aloe', ['Ikut sukatan label dalam 500ml air']) +
slot('Sarapan', '7–9 pagi', 'Protein (tanpa karbo)', ['2 biji telur (rebus / separuh masak / dadar sikit minyak)', '+ timun / tomato']) +
slot('Snek', '10–11 pagi', 'Tea Mix + buah', ['Tea Mix ½ sudu teh', '1 buah epal / oren / jambu batu']) +
slot('Tengah hari', '12–2 petang', 'Pinggan sihat', ['¼ nasi (½ cawan) / roti wholemeal / ubi keledek / kentang rebus', '¼ protein: ayam, ikan, telur, tauhu, tempe', '½ sayur'], True) +
slot('Petang', '4–5 petang', 'Tea Mix + protein ringan', ['Tea Mix (cawan kedua)', 'Telur rebus ATAU yogurt asli']) +
slot('Malam', '7–8 malam', 'Shake F1', ['2 scoop + 250ml air sejuk', 'Boleh tambah ulam / sayur rebus jika lapar']))

# 4 pinggan + panduan
page(4, '''
<div class="tag">PANDUAN</div><h2 style="margin:22px 0 30px">Pinggan Sihat &amp; Tips</h2>
<div style="display:flex;gap:34px;align-items:center">
 <img src="img/pinggan-sihat.jpg" style="width:470px;height:470px;object-fit:cover;border-radius:50%;box-shadow:0 12px 30px rgba(60,30,10,.25)">
 <div class="card" style="flex:1;font-size:29px;line-height:1.6">
  <div style="font-weight:800;font-size:34px;color:#5A3620;margin-bottom:8px">Tengah hari sahaja:</div>
  🍚 <b style="color:#8B5A2B">¼ karbo</b> — nasi ½ cawan<br>🍗 <b style="color:#8B5A2B">¼ protein</b> — sebesar tapak tangan<br>🥬 <b style="color:#8B5A2B">½ sayur</b> — penuhkan separuh pinggan
  <div style="font-size:24px;color:#6A4A32;margin-top:10px">Waktu lain: protein + sayur, tanpa nasi/roti/mi.</div>
 </div>
</div>
<div class="card" style="margin-top:44px;font-size:31px;line-height:1.5">
 <div style="font-weight:800;font-size:34px;color:#5A3620;margin-bottom:14px">💧 Tips harian</div>
 <ul>
  <li>Air kosong <b>2–2.5 liter</b> sehari (64kg × 35ml ≈ 2.2L)</li>
  <li>Tea Mix: elak minum dekat waktu tidur — ada kafein semula jadi</li>
  <li>Elak air manis, kuih, gorengan &amp; makan lewat malam</li>
  <li>Masak cara bakar, rebus, kukus atau tumis sikit minyak</li>
  <li>Jalan kaki 20–30 minit sehari</li>
  <li>Timbang &amp; ukur seminggu sekali, hari dan masa yang sama</li>
 </ul>
</div>
<div class="card" style="margin-top:34px;background:#5A3620;color:#fff;text-align:center;font-size:30px;line-height:1.5">
 Ada soalan atau nak ubah ikut bajet?<br><b style="font-size:40px;color:#F2D9A6">Hubungi Coach anda</b>
</div>
''')
print('ok')
