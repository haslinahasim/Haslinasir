# Meal Plan Puasa TPFM — rebuilt from the coach's original Puasa plan in the new A4 format (1240x1754), Ramadan palette.
# Outputs p-01.html .. p-NN.html. Boxes with class "fit" shrink their own font until they stop overflowing.
import os, html
OUT = os.path.dirname(os.path.abspath(__file__))
EDISI = 'EDISI RAMADAN'
CODE = 'MEAL PLAN PUASA · TPFM'
E = html.escape

# ---------- html ----------
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,800;1,700&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
CSS = '''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#ddd}
.poster{width:1240px;height:1754px;position:relative;overflow:hidden;background:#F7F0E5;font-family:Poppins,sans-serif;color:#2E1C14;font-weight:500}
.pf{font-family:'Playfair Display',serif}
.top{position:absolute;left:70px;right:70px;top:54px;display:flex;justify-content:space-between;align-items:center;font-size:20px;letter-spacing:3px;font-weight:600;color:#8B5A2B}
.top img{height:62px}
.foot{position:absolute;left:70px;right:70px;bottom:40px;display:flex;justify-content:space-between;font-size:18px;letter-spacing:2px;color:#8B5A2B;font-weight:500;border-top:2px solid #E3D3BD;padding-top:16px}
.h1{position:absolute;left:70px;right:70px;top:140px}
.h1 .tag{display:inline-block;background:#4F7A3D;color:#fff;font-weight:700;font-size:20px;letter-spacing:3px;padding:8px 18px;border-radius:30px}
.h1 h1{font-family:'Playfair Display',serif;font-size:76px;line-height:1.05;color:#2E1C14;margin-top:16px}
.h1 p{font-size:26px;color:#3F2A1F;margin-top:10px}
.card{background:#fff;border-radius:28px;box-shadow:0 6px 24px rgba(90,60,40,.08)}
.ph{border-radius:24px;overflow:hidden}.ph img{width:100%;height:100%;object-fit:cover;display:block}
ul.l{list-style:none}ul.l li{position:relative;padding-left:1.1em;margin:.28em 0;line-height:1.35}
ul.l li:before{content:'';position:absolute;left:0;top:.52em;width:.42em;height:.42em;border-radius:50%;background:#B07A3A}
ul.l li.sh{padding-left:0;font-weight:700;color:#4F7A3D;margin-top:.6em;letter-spacing:1px;font-size:.88em;text-transform:uppercase}ul.l li.sh:before{display:none}
ol.s{list-style:none;counter-reset:s}ol.s li{counter-increment:s;position:relative;padding-left:1.8em;margin:.42em 0;line-height:1.38}
ol.s li:before{content:counter(s);position:absolute;left:0;top:.05em;width:1.3em;height:1.3em;border-radius:50%;background:#2E1C14;color:#F7F0E5;font-weight:700;font-size:.85em;display:flex;align-items:center;justify-content:center}
.lbl{font-weight:700;letter-spacing:3px;font-size:.78em;color:#8B5A2B;margin-bottom:.3em}
.fit{overflow:hidden}
.badge{display:inline-flex;align-items:baseline;gap:6px;background:#2E1C14;color:#F7F0E5;border-radius:40px;padding:10px 22px;font-weight:700;font-size:26px}
.badge small{font-size:18px;font-weight:500;opacity:.85}
.badge.g{background:#4F7A3D}.badge.o{background:#B07A3A}
'''
FIT = '''<script>document.fonts.ready.then(()=>{let mn=99;document.querySelectorAll('.fit').forEach(b=>{let f=+b.dataset.max||28;b.style.fontSize=f+'px';
while((b.scrollHeight>b.clientHeight+1||b.scrollWidth>b.clientWidth+1)&&f>14){f-=.5;b.style.fontSize=f+'px'}mn=Math.min(mn,f)});document.body.dataset.fs=mn})</script>'''

def page(n, body, sec=''):
    top = f'<div class="top"><span>{E(sec)}</span><img src="img/tpfm.png"></div>' if sec else ''
    foot = f'<div class="foot"><span>#TEAMPOWERFITMALAYSIA</span><span>{CODE}</span><span>{n:02d}</span></div>'
    doc = f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body><div class="poster">{top}{body}{foot}</div>{FIT}</body></html>'
    open(os.path.join(OUT, f'p-{n:02d}.html'), 'w').write(themed(doc))

def lis(items):
    return ''.join(f'<li class="sh">{E(i[1:])}</li>' if i.startswith('#') else f'<li>{E(i)}</li>' for i in items)

def steps(items):
    return ''.join(f'<li>{E(i)}</li>' for i in items)

def head(tag, title, sub=''):
    return f'<div class="h1"><span class="tag">{E(tag)}</span><h1>{title}</h1>' + (f'<p>{E(sub)}</p>' if sub else '') + '</div>'


# Ramadan palette: cream base, deep maroon text, emerald tags, gold accents. Text stays dark.
THEME = {'#F7F0E5': '#F8EFE4', '#E3D3BD': '#E9D2BE', '#FBF6EE': '#FDF8F2', '#D8C8B0': '#DDBFA6',
         '#2E1C14': '#3A1519', '#3F2A1F': '#4A2227', '#4A3426': '#542A2F', '#8B5A2B': '#8C2333',
         '#B07A3A': '#C08A2E', '#E0C08F': '#EBCB8B', '#4F7A3D': '#1F5C4A', '#EEF2E8': '#F3E7DA',
         'rgba(74,47,34,0)': 'rgba(58,21,25,0)'}
def themed(t):
    for k, v in THEME.items():
        t = t.replace(k, v)
    return t
pages = []
def add(body, sec=''):
    pages.append((body, sec))

# ---------- data (from the coach's Mealplan Puasa) ----------
SAHUR = [
 ('shake-pisang', 'Resepi 1 · Shake Pisang Oat',
  ['2 scoop / 3 sudu F1 Shake', '2 sudu oat', '1 biji pisang saiz sederhana', '250 – 300ml air sejuk', '2 – 3 ketul ais'],
  ['Masukkan air sejuk & ais ke dalam blender.', 'Masukkan 2 scoop / 3 sudu F1 Shake.', 'Tambah 2 sudu oat & pisang yang dipotong.',
   'Blend 30 – 45 saat hingga licin & pekat.', 'Minum segera bersama 500ml – 1L air putih.']),
 ('shake-pb', 'Resepi 2 · Shake Peanut Butter Oat',
  ['2 scoop / 3 sudu F1 Shake', '2 sudu oat', '1 sudu peanut butter (no added sugar & salt)', '250 – 300ml air sejuk', '2 – 3 ketul ais'],
  ['Masukkan air sejuk & ais ke dalam blender.', 'Masukkan 2 scoop / 3 sudu F1 Shake.', 'Tambah 2 sudu oat & 1 sudu peanut butter.',
   'Blend 30 – 45 saat hingga licin.', 'Minum segera bersama 500ml – 1L air putih.']),
 ('shake-hijau', 'Resepi 3 · Shake Hijau Buah Naga',
  ['2 scoop / 3 sudu F1 Shake', 'Epal hijau – ½ biji (cadangan)', 'Timun – ½ batang (cadangan)', 'Buah naga – ¼ biji (cadangan)',
   'Kacang almond – 5 – 6 biji', '1 sudu extra virgin coconut oil', '250ml air sejuk + ais'],
  ['Potong epal hijau, timun & buah naga kecil-kecil.', 'Masukkan air sejuk & ais ke dalam blender.', 'Masukkan F1 Shake, buah, timun & almond.',
   'Tambah 1 sudu extra virgin coconut oil.', 'Blend 45 – 60 saat hingga licin. Minum segera.']),
]
PANCAKE = ('pancake', 'Pancake Gebu',
  ['3 sudu F1 Shake perisa Cookies / Vanilla', '1 sudu kecil baking powder', '1 biji telur', '1 sudu kecil esen vanilla', '1 sudu madu', 'Air sedikit'],
  ['Kacau semua bahan hingga sebati — adunan pekat, tidak cair.', 'Panaskan pan rata (non-stick) api perlahan, sapu sedikit coconut oil.',
   'Guna senduk bulat, tuang adunan membentuk bulatan.', 'Masak 1 – 2 minit hingga berbuih, terbalikkan & masak sebelah lagi.', 'Hidang dengan buah segar.'])
WAFFLE = ('waffle', 'Waffle Gebu',
  ['2 sudu F1 Shake perisa Vanilla', '1 sudu oatmeal', '1 biji telur', '1 sudu kecil esen vanilla', 'Secubit garam', 'Air sedikit'],
  ['Kacau semua bahan hingga sebati.', 'Panaskan waffle maker, sapu sedikit coconut oil.', 'Guna senduk bulat, tuang adunan ke dalam acuan waffle maker.',
   'Tutup & masak 3 – 4 minit hingga keemasan.', 'Hidang dengan buah segar.'])

def chip(im, t):
    return f'<span style="display:inline-flex;align-items:center;gap:10px;background:#FBF6EE;border:2px solid #E3D3BD;border-radius:40px;padding:6px 18px 6px 8px;font-size:21px;font-weight:600"><img src="img/{im}" style="height:46px;width:46px;object-fit:contain">{t}</span>'

def recipe(y, h, im, name, bahan, cara, tag='', iw=380):
    t = f'<div style="display:inline-block;background:#C08A2E;color:#fff;font-weight:700;font-size:.62em;letter-spacing:2px;padding:4px 14px;border-radius:20px;margin-bottom:.5em">{tag}</div>' if tag else ''
    return f'''<div class="card" style="position:absolute;left:70px;right:70px;top:{y}px;height:{h}px;display:flex;overflow:hidden">
 <div class="ph" style="width:{iw}px;border-radius:0;flex:none"><img src="img/{im}.jpg"></div>
 <div class="fit" data-max="29" style="flex:1;padding:30px 36px">{t}
  <div class="pf" style="font-size:1.6em;line-height:1.1;margin-bottom:.45em">{E(name)}</div>
  <div style="display:grid;grid-template-columns:1fr 1.15fr;gap:1.2em">
   <div><div class="lbl">BAHAN</div><ul class="l">{lis(bahan)}</ul></div>
   <div><div class="lbl">TUTORIAL</div><ol class="s">{steps(cara)}</ol></div>
  </div></div></div>'''

# 1 cover
add(f'''
<div style="position:absolute;inset:0;background:#2E1C14"></div>
<div style="position:absolute;left:0;top:0;width:1240px;height:1000px;display:grid;grid-template-columns:620px 1fr 1fr;grid-template-rows:1fr 1fr;gap:6px;background:#2E1C14">
 <div class="ph" style="grid-row:1/3;border-radius:0"><img src="img/pinggan-sihat.jpg"></div>
 <div class="ph" style="border-radius:0"><img src="img/kurma-air.jpg"></div><div class="ph" style="border-radius:0"><img src="img/shake-pisang.jpg"></div>
 <div class="ph" style="border-radius:0"><img src="img/pancake.jpg"></div><div class="ph" style="border-radius:0"><img src="img/shake-hijau.jpg"></div>
</div>
<div style="position:absolute;left:0;top:700px;width:1240px;height:300px;background:linear-gradient(rgba(74,47,34,0),#2E1C14)"></div>
<div style="position:absolute;left:60px;top:56px;background:#F7F0E5;border-radius:24px;padding:14px 22px"><img src="img/tpfm.png" style="height:84px;display:block"></div>
<div style="position:absolute;right:60px;top:70px;background:#B07A3A;color:#fff;font-weight:700;letter-spacing:3px;font-size:22px;padding:12px 24px;border-radius:40px">{EDISI}</div>
<div style="position:absolute;left:80px;right:80px;top:930px;color:#F7F0E5">
 <div style="font-size:26px;letter-spacing:8px;font-weight:600;color:#E0C08F">TEAM POWERFIT MALAYSIA</div>
 <div class="pf" style="font-size:150px;line-height:.95;margin-top:18px">Meal Plan</div>
 <div class="pf" style="font-size:96px;font-style:italic;color:#E0C08F;margin-top:6px">Puasa</div>
 <div style="font-size:28px;margin-top:26px;line-height:1.5;opacity:.92">Sahur · Buka Puasa · Selepas Maghrib — produk, resepi, tutorial & panduan portion pinggan sihat</div>
 <div style="display:flex;gap:16px;margin-top:40px">
  <span class="badge o">3 <small>resepi shake sahur</small></span><span class="badge g">2 <small>resepi berbuka</small></span><span class="badge" style="background:#F7F0E5;color:#2E1C14">Pinggan <small>suku · suku · separuh</small></span>
 </div>
</div>
<div style="position:absolute;left:80px;right:80px;bottom:110px;display:flex;justify-content:space-between;color:#E0C08F;font-size:24px;letter-spacing:6px;font-weight:600"><span>LOOK GREAT</span><span>FEEL GREAT</span><span>BE GREAT</span></div>
''')

# 2 jadual sehari
def slot(y, h, c, when, title, im, items, prod):
    return f'''<div class="card" style="position:absolute;left:70px;right:70px;top:{y}px;height:{h}px;display:flex;overflow:hidden">
 <div style="width:150px;background:{c};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;flex:none;padding:10px">
  <div style="font-size:19px;letter-spacing:2px;opacity:.9">WAKTU</div><div class="pf" style="font-size:34px;line-height:1.1;margin-top:6px">{when}</div></div>
 <div class="ph" style="width:280px;border-radius:0;flex:none"><img src="img/{im}.jpg"></div>
 <div class="fit" data-max="28" style="flex:1;padding:26px 32px">
  <div style="font-weight:800;font-size:1.25em">{title}</div><ul class="l" style="margin-top:.3em">{lis(items)}</ul>
  <div style="margin-top:.6em;display:flex;gap:10px;flex-wrap:wrap">{prod}</div></div></div>'''
add(head('JADUAL HARIAN', 'Sehari Semasa Puasa', 'Ikut turutan ini setiap hari sepanjang Ramadan.') +
    slot(390, 360, '#B07A3A', 'Sahur', 'Shake kenyang lama', 'shake-pisang', ['500ml – 1L air putih', 'Pilih SATU resepi shake sahur (m/s 05 – 06)'], chip('pc-4462.png', 'F1 Shake')) +
    slot(780, 360, '#8B5A2B', 'Buka', 'Berbuka perlahan', 'kurma-air', ['1 biji kurma + 500ml – 1L air putih', 'Bancuh shake ikut kesukaan — atau pancake / waffle F1 (m/s 07 – 08)'], chip('pc-4462.png', 'F1 Shake')) +
    slot(1170, 360, '#4F7A3D', 'Lepas Maghrib', 'Makan berat', 'pinggan-sihat', ['Makan ikut menu meal plan tengah hari (lunch)', 'Boleh makan nasi — ikut portion pinggan sihat (m/s 09 – 10)'], '') +
    '<div class="card" style="position:absolute;left:70px;right:70px;top:1560px;height:70px;background:#2E1C14;color:#F7F0E5;font-size:23px;display:flex;align-items:center;justify-content:center">Sasaran air: 2 gelas berbuka · 4 gelas waktu malam · 2 gelas sahur</div>', 'JADUAL HARIAN')

# 3 produk
PROD = [('pc-4462', 'F1 Nutrition Shake', 'WAJIB', 'Untuk shake sahur, shake berbuka, pancake & waffle. 2 scoop / 3 sudu setiap hidangan.'),
        ('pc-0242', 'F3 Protein', 'JIKA ADA DALAM KIT', 'Boleh tambah 1 scoop ke dalam shake sahur untuk protein tambahan.'),
        ('pc-0006', 'Aloe Concentrate', 'JIKA ADA DALAM KIT', '3 penutup dalam 500ml air — minum waktu sahur atau selepas berbuka.'),
        ('pc-2864', 'Fibre', 'JIKA ADA DALAM KIT', '1 sudu dalam air atau shake — sokong penghadaman semasa puasa.')]
pc = ''.join(f'''<div class="card" style="display:flex;align-items:center;gap:30px;padding:24px 34px;height:270px">
 <div style="width:200px;height:220px;display:flex;align-items:center;justify-content:center;flex:none"><img src="img/{im}.png" style="max-height:220px;max-width:200px;object-fit:contain"></div>
 <div><span style="display:inline-block;background:{'#8B5A2B' if t == 'WAJIB' else '#4F7A3D'};color:#fff;font-weight:700;font-size:17px;letter-spacing:2px;padding:5px 14px;border-radius:20px">{t}</span>
 <div style="font-weight:800;font-size:34px;margin-top:10px">{E(n)}</div><div style="font-size:24px;color:#3F2A1F;margin-top:6px;line-height:1.4">{E(d)}</div></div></div>''' for im, n, t, d in PROD)
add(head('PRODUK', 'Produk Yang Digunakan', 'F1 Shake ialah asas meal plan puasa. Produk lain ikut kit masing-masing.') +
    f'<div style="position:absolute;left:70px;right:70px;top:390px;display:grid;gap:22px">{pc}</div>' +
    '<div style="position:absolute;left:70px;right:70px;top:1560px;font-size:21px;color:#4A3426;line-height:1.5">Sukatan produk tambahan ikut arahan coach & kit anda (Junior / Senior TPFM).</div>', 'PRODUK')

# 4 cara bancuh
add(head('TUTORIAL', 'Cara Bancuh Shake', 'Asas untuk semua resepi shake sahur & berbuka.') + f'''
<div class="card" style="position:absolute;left:70px;right:70px;top:390px;height:640px;display:flex;overflow:hidden">
 <div class="ph" style="width:480px;border-radius:0"><img src="img/shake.jpg"></div>
 <div style="flex:1;padding:44px;font-size:27px">
  <div class="lbl">SUKATAN ASAS</div>
  <ul class="l"><li><b>2 scoop / 3 sudu</b> F1 Shake</li><li><b>250 – 300ml</b> air sejuk kosong</li><li><b>2 – 3 ketul</b> ais</li><li>Bahan tambahan ikut resepi</li></ul>
  <div class="lbl" style="margin-top:30px">LANGKAH</div>
  <ol class="s"><li>Masukkan air & ais dahulu</li><li>Masukkan F1 Shake</li><li>Masukkan buah / oat / kacang</li><li>Blend 30 – 60 saat hingga licin</li></ol>
 </div></div>
<div style="position:absolute;left:70px;right:70px;top:1060px;display:grid;grid-template-columns:1fr 1fr;gap:26px">
 <div class="card" style="padding:38px;font-size:25px;height:280px;line-height:1.45"><div class="lbl">TIADA BLENDER?</div>Guna shaker: isi air sejuk, masukkan F1, tutup rapat & goncang 20 kali. Pisang boleh dilenyek dahulu.</div>
 <div class="card" style="padding:38px;font-size:25px;height:280px;line-height:1.45"><div class="lbl">PETUA</div>Minum shake segera selepas dibancuh. Untuk sahur, bancuh paling akhir supaya kenyang lebih lama.</div>
</div>
<div class="card" style="position:absolute;left:70px;right:70px;top:1370px;height:200px;padding:40px;background:#2E1C14;color:#F7F0E5;font-size:27px;display:flex;align-items:center">Rujuk video briefing cara bancuhan dalam group coaching masing-masing.</div>''', 'TUTORIAL')

# 5-6 sahur
add(head('SAHUR', 'Resepi Shake Sahur', 'Pilih SATU resepi setiap kali sahur + 500ml – 1L air putih.') +
    recipe(380, 580, *SAHUR[0]) + recipe(990, 580, *SAHUR[1]), 'SAHUR')
add(head('SAHUR', 'Resepi Shake Sahur', 'Versi buah & sayur — segar dan mengenyangkan.') + recipe(380, 640, *SAHUR[2]) + '''
<div class="card" style="position:absolute;left:70px;right:70px;top:1050px;height:520px;padding:44px 50px;font-size:27px">
 <div class="lbl">TIPS SAHUR</div>
 <ul class="l"><li>Jangan tinggal sahur — sahur bantu anda kekal bertenaga sepanjang hari.</li><li>Minum 500ml – 1L air putih sedikit demi sedikit, bukan sekali teguk.</li>
 <li>Elak minuman manis, kopi pekat & makanan masin waktu sahur.</li><li>Lewatkan sahur — bancuh shake hampir waktu imsak.</li><li>Tukar-tukar resepi 1, 2 & 3 supaya tak bosan.</li></ul>
</div>''', 'SAHUR')

# 7-8 buka
add(head('BUKA PUASA', 'Turutan Berbuka', 'Berbuka perlahan — beri masa perut bersedia.') + '''
<div class="card" style="position:absolute;left:70px;right:70px;top:390px;height:620px;display:flex;overflow:hidden">
 <div class="ph" style="width:520px;border-radius:0"><img src="img/kurma-air.jpg"></div>
 <div class="fit" data-max="30" style="flex:1;padding:44px">
  <div class="lbl">WAKTU BERBUKA</div>
  <ol class="s"><li><b>1 biji kurma</b></li><li><b>500ml – 1L air putih</b> — minum perlahan</li><li><b>Bancuh shake</b> ikut kesukaan — atau pancake / waffle F1</li><li>Solat Maghrib, kemudian makan berat (m/s 09)</li></ol>
 </div></div>
<div style="position:absolute;left:70px;right:70px;top:1040px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:22px">
 <div class="card" style="overflow:hidden;height:520px"><div class="ph" style="height:330px;border-radius:0"><img src="img/shake-pb.jpg"></div><div style="padding:22px 26px"><div style="font-weight:700;font-size:27px">Shake ikut kesukaan</div><div style="font-size:21px;color:#3F2A1F;margin-top:6px;line-height:1.4">Guna mana-mana resepi shake sahur (m/s 05 – 06).</div></div></div>
 <div class="card" style="overflow:hidden;height:520px"><div class="ph" style="height:330px;border-radius:0"><img src="img/pancake.jpg"></div><div style="padding:22px 26px"><div style="font-weight:700;font-size:27px">Pancake Gebu</div><div style="font-size:21px;color:#3F2A1F;margin-top:6px;line-height:1.4">Resepi & tutorial di m/s 08.</div></div></div>
 <div class="card" style="overflow:hidden;height:520px"><div class="ph" style="height:330px;border-radius:0"><img src="img/waffle.jpg"></div><div style="padding:22px 26px"><div style="font-weight:700;font-size:27px">Waffle Gebu</div><div style="font-size:21px;color:#3F2A1F;margin-top:6px;line-height:1.4">Resepi & tutorial di m/s 08.</div></div></div>
</div>''', 'BUKA PUASA')
add(head('BUKA PUASA', 'Resepi Berbuka F1', 'Contoh resepi — ganti shake waktu berbuka.') +
    recipe(380, 580, *PANCAKE, tag='CONTOH 1', iw=290) + recipe(990, 580, *WAFFLE, tag='CONTOH 2', iw=290), 'BUKA PUASA')

# 9 pinggan sihat
leg = [('#C08A2E', '¼ PINGGAN · KARBOHIDRAT', 'Nasi putih / perang — lebih kurang ¾ cawan nasi masak, sebesar genggaman tangan.'),
       ('#8C2333', '¼ PINGGAN · PROTEIN', 'Ayam, ikan, telur atau tauhu — sebesar tapak tangan. Pilih bakar, rebus, kukus.'),
       ('#1F5C4A', '½ PINGGAN · SAYUR', 'Sayur & ulam — lebih banyak lebih baik. Elak sayur bergoreng.')]
lg = ''.join(f'<div style="display:flex;gap:20px;align-items:flex-start;margin-bottom:26px"><span style="width:34px;height:34px;border-radius:50%;background:{c};flex:none;margin-top:4px"></span><div><div style="font-weight:800;font-size:22px;letter-spacing:1px">{t}</div><div style="font-size:23px;color:#3F2A1F;line-height:1.4;margin-top:4px">{d}</div></div></div>' for c, t, d in leg)
add(head('SELEPAS SOLAT MAGHRIB', 'Pinggan Sihat · Portion', 'Makan ikut menu meal plan tengah hari (lunch). Boleh makan nasi — ikut portion ini.') + f'''
<div class="card" style="position:absolute;left:70px;right:70px;top:420px;height:700px;overflow:hidden"><div class="ph" style="height:700px;border-radius:0"><img src="img/pinggan-sihat.jpg"></div></div>
<div class="card" style="position:absolute;left:70px;right:70px;top:1150px;height:420px;padding:40px 50px">{lg}</div>''', 'SELEPAS MAGHRIB')

# 10 contoh pinggan + sukatan tangan
ex = [('pinggan-ikan', 'Nasi + Ikan Bakar + Sayur', 'Ikan bakar sebesar tapak tangan, sayur kukus & ulam, ¾ cawan nasi.'),
      ('pinggan-ayam', 'Nasi + Ayam Panggang + Sayur', 'Ayam tanpa kulit, sayur tumis sedikit minyak, ¾ cawan nasi.'),
      ('pinggan-telur', 'Nasi + Telur + Tauhu + Sayur', 'Telur rebus / dadar & tauhu kukus, sayur banyak, ¾ cawan nasi.')]
exc = ''.join(f'<div class="card" style="overflow:hidden;display:flex;height:300px"><div class="ph" style="width:400px;border-radius:0;flex:none"><img src="img/{im}.jpg"></div><div style="padding:30px 36px;display:flex;flex-direction:column;justify-content:center"><div style="font-weight:800;font-size:31px">{E(t)}</div><div style="font-size:24px;color:#3F2A1F;margin-top:8px;line-height:1.4">{E(d)}</div></div></div>' for im, t, d in ex)
add(head('SELEPAS SOLAT MAGHRIB', 'Contoh Pinggan Berbuka', 'Ikut menu lunch meal plan anda — ini contoh susunan pinggan.') +
    f'<div style="position:absolute;left:70px;right:70px;top:390px;display:grid;gap:22px">{exc}</div>' + '''
<div class="card" style="position:absolute;left:70px;right:70px;top:1394px;height:176px;padding:30px 40px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;font-size:22px;line-height:1.35">
 <div><div class="lbl">NASI</div>Sebesar genggaman tangan</div><div><div class="lbl">PROTEIN</div>Sebesar tapak tangan</div><div><div class="lbl">KUAH</div>Maksimum 3 sudu</div></div>''', 'SELEPAS MAGHRIB')

# 11 tips
add(head('TIPS RAMADAN', 'Tips Puasa Sihat', 'Supaya berat badan terkawal sepanjang Ramadan.') + '''
<div style="position:absolute;left:70px;right:70px;top:390px;display:grid;grid-template-columns:1fr 1fr;gap:26px">
 <div class="card" style="padding:40px;height:640px;font-size:25px"><div class="lbl">AMALKAN</div><ul class="l">
  <li>Minum 8 gelas air: 2 berbuka · 4 malam · 2 sahur</li><li>Berbuka dengan kurma & air putih dahulu</li><li>Pilih makanan bakar, rebus & kukus</li><li>Sayur separuh pinggan</li><li>Bergerak ringan — jalan kaki selepas terawih</li><li>Tidur cukup</li></ul></div>
 <div class="card" style="padding:40px;height:640px;font-size:25px"><div class="lbl">ELAKKAN</div><ul class="l">
  <li>Makanan bergoreng & bersalut tepung</li><li>Kuih-muih & manisan bazar</li><li>Air berperisa, sirap & minuman 3-in-1</li><li>Makan berlebihan sekaligus waktu berbuka</li><li>Kuah lebih daripada 3 sudu</li><li>Makan lewat malam selepas moreh</li></ul></div>
</div>
<div class="card" style="position:absolute;left:70px;right:70px;top:1060px;height:300px;overflow:hidden;display:flex">
 <div class="ph" style="width:420px;border-radius:0"><img src="img/kurma.jpg"></div>
 <div style="padding:44px;display:flex;flex-direction:column;justify-content:center"><div class="pf" style="font-size:44px">Konsisten setiap hari</div><div style="font-size:25px;color:#3F2A1F;margin-top:10px;line-height:1.45">Ikut jadual sahur, berbuka & selepas Maghrib. Laporkan perkembangan kepada coach anda.</div></div></div>
<div class="card" style="position:absolute;left:70px;right:70px;top:1390px;height:180px;padding:40px;background:#2E1C14;color:#F7F0E5;font-size:26px;display:flex;align-items:center">Ada alahan atau masalah kesihatan? Rujuk coach & doktor anda sebelum mula.</div>''', 'TIPS RAMADAN')

for n, (b, s) in enumerate(pages, 1):
    page(n, b, s)
print(len(pages), 'pages')
