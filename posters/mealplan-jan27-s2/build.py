# Meal Plan TPFM — Januari 2027 Season 2. A4 pages at 1240x1754, cream / brown / gold + sage.
# Outputs p-01.html .. p-NN.html. Boxes with class "fit" shrink their own font until they stop overflowing.
import os, html
OUT = os.path.dirname(os.path.abspath(__file__))
EDISI = 'JANUARI 2027 · SEASON 2'
CODE = 'MP · JAN 2027 · S2'
E = html.escape

# ---------- data ----------
LUNCH = [
 dict(no=1, days='Hari 1 – 3', img='ayam-masak-merah', name='Ayam Masak Merah Sihat', sub='dengan Nasi Basmathi & Kacang Buncis',
  kcal=530, prot=44, karbo='Nasi basmathi', protein='Dada ayam',
  bahan=['3 keping dada ayam – potong kiub besar', '1 cawan beras basmathi', '½ sk serbuk kunyit + garam pink (perap ayam)',
         '#Kuah merah (blend)', '8 tangkai cili kering – rendam air panas', '1 biji bawang besar', '3 ulas bawang putih', '1 inci halia',
         '4 biji tomato + 2 sb tomato paste', '#Lain-lain', '1 sb olive oil', '1 batang kayu manis + 1 kuntum bunga lawang', '1 sk madu',
         '2 genggam kacang buncis'],
  cara=['Perap ayam dengan kunyit & garam. Bakar dalam oven / air fryer 200°C 15 minit (tanpa goreng).',
        'Masak nasi basmathi seperti biasa.',
        'Tumis kayu manis & bunga lawang dengan OO. Masukkan bahan blend, masak api perlahan 15 minit hingga pecah minyak.',
        'Masukkan ayam bakar, madu & garam. Reneh 5 minit hingga kuah pekat menyalut ayam.',
        'Kukus kacang buncis 4 minit. Bahagi nasi, ayam & sayur kepada 3 bekas.']),
 dict(no=2, days='Hari 4 – 6', img='spaghetti-udang', name='Spaghetti Aglio Olio Udang', sub='pasta wholemeal, bawang putih & brokoli',
  kcal=545, prot=48, karbo='Spaghetti wholemeal', protein='Udang',
  bahan=['½ paket spaghetti wholemeal', '±20 ekor udang besar – buang kulit', '6 ulas bawang putih – hiris nipis', '2 sb olive oil',
         '1 sk cili flakes atau 4 biji cili padi – hiris', '1 kepala brokoli – potong kuntum', '10 biji tomato ceri – belah dua',
         'Segenggam daun pasli – cincang', 'Lada hitam & garam pink', '2 sb keju parut (pilihan)'],
  cara=['Rebus spaghetti ikut arahan paket. Masukkan brokoli 2 minit terakhir. Toskan, simpan ½ cawan air rebusan.',
        'Panaskan OO api perlahan, tumis bawang putih & cili hingga wangi (jangan sampai hangus).',
        'Masukkan udang, masak 2–3 minit hingga bertukar warna. Masukkan tomato ceri.',
        'Masukkan spaghetti, brokoli & sedikit air rebusan. Gaul rata, perasakan dengan lada hitam & garam.',
        'Tabur pasli. Bahagi ke 3 bekas, tabur keju (pilihan) semasa hidang.']),
 dict(no=3, days='Hari 7 – 9', img='wrap-tandoori', name='Wrap Ayam Tandoori Wholemeal', sub='perapan yogurt, sos pudina & salad segar',
  kcal=540, prot=50, karbo='Wholemeal wrap', protein='Dada ayam & yogurt asli',
  bahan=['3 keping dada ayam – hiris memanjang', '6 keping wholemeal wrap (2 setiap hidangan)', '#Perapan', '½ cawan yogurt asli (plain)',
         '1 sb serbuk kari / tandoori + 1 sk paprika', '½ sk jintan putih, 2 ulas bawang putih, jus ½ lemon, garam', '1 sb olive oil',
         '#Sos pudina', '½ cawan yogurt asli + segenggam daun pudina cincang + secubit garam', '#Isi', 'Daun salad, 2 biji tomato, 1 biji timun',
         '½ biji bawang holland – hiris'],
  cara=['Perap ayam dengan bahan perapan sekurang-kurangnya 1 jam (atau semalaman).',
        'Bakar dalam oven / air fryer 200°C 15–18 minit hingga sedikit hangus di tepi.',
        'Gaul bahan sos pudina. Simpan dalam bekas kecil.',
        'Simpan ayam & sayur dalam 3 bekas. Wrap disimpan berasingan supaya tak lembik.',
        'Semasa makan: panaskan wrap, isi salad, ayam & sos pudina, gulung.']),
 dict(no=4, days='Hari 10 – 12', img='pizza-sihat', name='Pizza Sihat Ayam & Cendawan', sub='base wholemeal wrap, rangup tanpa goreng',
  kcal=570, prot=49, karbo='Wholemeal wrap', protein='Dada ayam & mozzarella',
  bahan=['6 keping wholemeal wrap (2 lapis setiap pizza)', '#Sos pizza', '4 biji tomato + 2 sb tomato paste – blend', '3 ulas bawang putih – cincang',
         '1 sk mixed herbs / oregano + secubit garam', '#Topping', '3 keping dada ayam – rebus & carik', '10 biji cendawan butang – hiris',
         '1 biji capsicum (campur warna) – dadu', '½ biji bawang holland – hiris', '¾ cawan keju mozzarella parut', '1 sk olive oil'],
  cara=['Sos: masak tomato blend, tomato paste, bawang putih & herbs 10 minit hingga pekat.',
        'Sapu sedikit OO antara 2 keping wrap (jadikan base lebih tebal & rangup).',
        'Ratakan sos, susun ayam, cendawan, capsicum & bawang holland. Tabur mozzarella.',
        'Bakar dalam oven / air fryer 180°C 8–10 minit hingga keju cair & tepi rangup.',
        'Potong 6. Simpan 1 pizza setiap bekas, panaskan dalam air fryer 3 minit sebelum makan.']),
 dict(no=5, days='Hari 13 – 15', img='nasi-hainan', name='Nasi Ayam Hainan Sihat', sub='ayam rebus, nasi wangi halia & sos cili homemade',
  kcal=510, prot=42, karbo='Nasi basmathi', protein='Dada ayam',
  bahan=['3 keping dada ayam (saiz tapak tangan)', '1¼ cawan beras basmathi', '4 cawan air', '2 inci halia – ketuk', '4 ulas bawang putih – ketuk',
         '1 batang daun bawang', '1 sk olive oil', 'Garam pink & lada sulah', '#Sos cili', '3 tangkai cili merah, 2 ulas bawang putih, ½ inci halia',
         'Jus 4 biji limau kasturi + 1 sk madu', '#Hiasan', '1 biji timun & 2 biji tomato – hiris', '1 sb kicap rendah garam'],
  cara=['Rebus ayam bersama halia, bawang putih & daun bawang 20 minit dengan api perlahan. Angkat & rendam dalam air sejuk 5 minit (supaya lembut).',
        'Tumis sedikit halia & bawang putih dengan OO. Masukkan beras, kacau, dan masak guna air rebusan ayam.',
        'Sos cili: blend semua bahan sos hingga lumat, perasakan dengan garam.',
        'Hiris ayam, renjis 1 sk kicap rendah garam setiap hidangan.',
        'Bahagi nasi, ayam, timun & tomato ke 3 bekas. Simpan sos & sup berasingan.']),
]

SNEK_PAGI = [
 ('s-jambu', 'Jambu Batu + 5 Biji Gajus', 115),
 ('s-oren', '1 Biji Oren + 1 Telur Rebus', 130),
 ('s-pisang', '2 Biji Pisang Emas', 120),
 ('s-keledek', '1 Biji Ubi Keledek Kukus (Kecil)', 130),
 ('s-anggur', '15 Biji Anggur + 1 Keping Cheese', 130),
]

SNEK_PETANG = [
 ('sw-ayam', 'Sandwich Ayam Wholemeal', 290,
  ['2 keping roti wholemeal', '½ keping dada ayam rebus – carik', '1 sb yogurt asli + lada hitam', 'Salad & hirisan timun']),
 ('kentang-telur', 'Kentang Kukus + Telur Rebus', 220,
  ['2 biji kentang kecil – kukus', '1 biji telur rebus', 'Secubit garam pink & lada hitam', 'Boleh bawa dalam bekas kecil']),
 ('tempe-tauhu', 'Tempe & Tauhu Air Fryer', 250,
  ['½ keping tauhu keras + 3 hiris tempe – potong kiub', 'Gaul serbuk kunyit, garam pink & sedikit OO', 'Air fryer 180°C, 12–15 minit', 'Cicah sambal sihat / sos cili']),
 ('roti-dadar', 'Roti Bakar Telur Dadar Sayur', 260,
  ['2 keping roti wholemeal – bakar', '1 biji telur + bawang, lobak merah & daun bawang', 'Dadar guna sedikit olive oil', 'Sapu sedikit sos cili jika suka']),
 ('lempeng-pisang', 'Lempeng Pisang Oat', 290,
  ['1 biji pisang masak – lenyek', '3 sb rolled oat + 1 biji telur', 'Secubit garam & kayu manis', 'Masak atas pan non-stick + sedikit OO']),
]

PES = [
 ('pes-tomyam', 'Pes Tomyam', [
   'Segenggam cili kering (buang biji)', '3–5 batang serai – potong kecil', '6 helai daun limau purut – hiris halus',
   '1 biji bawang besar merah', '2 labu bawang putih', 'Halia 1 inci', '1 ketul lengkuas (2 jari) – potong kecil',
   '2 sb asam jawa + 1 cawan air', '5 sb pure olive oil', '1 sb Lakanto (pemanis)', 'Garam pink secukup rasa'], [
   'Sangai cili kering hingga kering, kemudian blend bersama bahan lain + sedikit air.',
   'Tumis dengan olive oil hingga kering air. Masukkan Lakanto, masak 10–15 minit hingga jadi pes.',
   'Perlahankan api, masukkan air asam jawa. Masak hingga kering & pecah minyak.',
   'Masukkan garam pink, kacau dan tutup api.']),
 ('sambal-sihat', 'Sambal Sihat', [
   '5 tangkai cili merah', '4 tangkai cili padi (tambah jika suka pedas)', '3 ulas bawang merah', '3 ulas bawang putih',
   'Black pepper & garam pink'], [
   'Rebus semua bahan hingga lembut.', 'Blend sehingga lumat.', 'Perasakan dengan black pepper dan garam pink.']),
 ('nuttyrus', 'Nuttyrus Dip', [
   '1 biji oren – kupas kulit', '½ cawan gajus (panggang 5 minit hingga kekuningan)'], [
   'Potong oren dan masukkan ke dalam pengisar bersama gajus.', 'Kisar sampai lumat. Siap — simple superlicious!',
   'Boleh adjust jumlah gajus ikut citarasa. Sedap dicicah dengan batang lobak & timun.']),
 ('sambal-thai', 'Sambal Cili Thai Homemade', [
   '5 tangkai cili merah*', '7 ulas bawang putih*', '2 tangkai akar ketumbar*', '2 sb jus limau nipis / lemon',
   '1 sb madu', 'Sedikit garam', 'Sedikit daun ketumbar – hiris halus'], [
   'Kisar lumat bahan bertanda (*) dengan ½ cawan air.',
   'Tuang dalam saucepan, masukkan madu, jus limau & garam.',
   'Masak hingga sambal pekat, masukkan daun ketumbar.']),
]

SPEC = [
 ('chia', 'Pudding Chia Shake', [
   '3 sb Vsoy multigrain + 1 sb chia seeds (rendam semalaman)', '#Shake', '2 scoop F1', '½ cawan air + 3 sb Vsoy multigrain', '5 ketul ais'], [
   'Kacau chia seeds dengan Vsoy, simpan dalam peti sejuk semalaman.',
   'Blend bahan shake sehingga pekat.',
   'Tuang shake di atas chia seeds. Hias dengan buah atau kekacang kegemaran.']),
 ('oats', 'Magical Overnight Oats Shake', [
   '3 sudu shake rolled oat', '⅔ cawan Vsoy / almond milk', '1 sk chia seed (rendam air panas)',
   'Buah naga, kiwi & strawberi – hiris nipis', 'Kekacang sihat', '#Shake', '3 scoop F1 + 1¼ cawan air sejuk + ais'], [
   'Campur oat + susu (tambah sedikit air jika oat tak tenggelam). Masukkan chia seed, kacau.',
   'Simpan dalam peti ais semalaman.',
   'Esoknya tekan hirisan buah di dinding balang supaya cantik.',
   'Blend shake hingga pekat, tuang perlahan-lahan. Tabur kekacang di atas.']),
 ('muffin', 'High Protein Shake Muffin', [
   '3 sudu F1', '½ biji pisang', '1–2 sudu oat (blend jadi tepung)', '1 sk serbuk penaik', '2–3 sb susu almond'], [
   'Blend oat & serbuk penaik. Blend pisang dengan F1 & susu almond.',
   'Gaul kedua-dua adunan.',
   'Sapu sedikit OO / CO dalam acuan muffin. Bakar 200°C 10–15 minit.',
   'Off oven, biar sejuk dulu sebelum keluarkan (supaya tak kecut).']),
 ('pancake', 'Pancake Nutrition TPFM', [
   '½ biji pisang masak', '3 sudu F1 Cookie Crunch', '1 sk maple syrup / madu', '1 sudu rolled oat',
   '1 sudu tepung gandum + 1 sk tepung beras', '1 sk Lakanto / stevia', 'Sedikit air, garam & esen vanila'], [
   'Lenyek pisang, masukkan garam, madu, esen vanila, kacau.',
   'Masukkan F1, oat, tepung & air. Gaul hingga rata.',
   'Masak atas pan dengan sedikit OO / CO. Enjoy!']),
 ('waffle', 'Waffle Protein', [
   '2 scoop F3', '2 scoop F1 Vanilla / Smooth Chocolate', '1 biji telur + 1 biji putih telur',
   '1 sudu tepung gandum + 1 sk tepung beras', '1 sk Lakanto / stevia', 'Sedikit baking powder',
   'Susu almond (jika adunan terlalu kering)'], [
   'Pukul semua bahan dengan whisk hingga sebati.', 'Rehatkan adunan 10–15 minit.',
   'Masak dalam waffle pan yang disapu sedikit OO / CO. Enjoy!']),
 ('pudding-f1', 'Pudding Formula 1', [
   '3 sb air panas + ½ cawan air kosong', '3 sb F1', '1 sb F3', '#Tiada F3?', '1 sb air panas + ½ cawan air kosong + 3 sb F1'], [
   'Blend semua bahan 1 minit, tuang ke dalam bekas.',
   '2 lapisan: biar lapisan pertama 30 minit, kemudian tuang lapisan kedua (perisa lain).',
   'Masuk chiller tanpa tutup hingga keras sedikit. Hias dengan kekacang & buah.']),
]

GROC = [
 ('BAHAN KERING', 'beras', [
   ('Karbohidrat', ['Beras basmathi', 'Spaghetti wholemeal', 'Roti wholemeal', 'Wholemeal wrap']),
   ('Perasa & lain-lain', ['Olive oil', 'Garam pink, lada hitam & lada sulah', 'Cili kering & cili flakes', 'Tomato paste', 'Kayu manis & bunga lawang',
                           'Serbuk kunyit, kari / tandoori, paprika & jintan putih', 'Kicap rendah garam', 'Madu', 'Mixed herbs / oregano',
                           'Gajus', 'Rolled oat'])]),
 ('SAYUR & BUAH', 'groceries', [
   ('Sayuran', ['Bawang besar, bawang putih & bawang holland', 'Halia & daun bawang', 'Cili merah & cili padi', 'Tomato & tomato ceri', 'Timun',
                'Kacang buncis', 'Brokoli', 'Cendawan butang', 'Capsicum', 'Lobak merah', 'Daun salad', 'Daun pasli & daun pudina', 'Kentang',
                'Ubi keledek', 'Limau kasturi & lemon']),
   ('Buah', ['Jambu batu', 'Oren', 'Anggur', 'Pisang emas & pisang masak'])]),
 ('PROTEIN & TENUSU', 's-telur', [
   ('Protein', ['Dada ayam – ±14 keping', 'Udang besar – ±20 ekor', 'Telur – ±12 biji', 'Tauhu keras – 2 keping', 'Tempe – 1 bungkus kecil']),
   ('Tenusu', ['Yogurt asli (plain) – 1 bekas besar', 'Cheese slice', 'Keju mozzarella'])]),
]

PACK = [('pc-4462', 'F1 Shake'), ('pc-0242', 'F3 Protein'), ('pc-2864', 'Fibre'), ('pc-0006', 'Aloe Concentrate'),
        ('pc-3150', 'NW Formula'), ('pc-3115', 'Multivitamin & Mineral'), ('pc-0106', 'Teamix'), ('pc-0077', 'TC Formula'),
        ('pc-0065', 'Omega 3'), ('pc-0104', 'Celactivo'), ('pc-0020', 'Calcium'), ('pc-0056', 'Collagen'), ('pc-145K', 'ImmuLift'), ('pc-218K', 'TurmeriX')]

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
    open(os.path.join(OUT, f'p-{n:02d}.html'), 'w').write(doc)

def lis(items):
    return ''.join(f'<li class="sh">{E(i[1:])}</li>' if i.startswith('#') else f'<li>{E(i)}</li>' for i in items)

def steps(items):
    return ''.join(f'<li>{E(i)}</li>' for i in items)

def head(tag, title, sub=''):
    return f'<div class="h1"><span class="tag">{E(tag)}</span><h1>{title}</h1>' + (f'<p>{E(sub)}</p>' if sub else '') + '</div>'

pages = []
def add(body, sec=''):
    pages.append((body, sec))

# 1 cover
add(f'''
<div style="position:absolute;inset:0;background:#2E1C14"></div>
<div class="ph" style="position:absolute;left:0;top:0;width:1240px;height:1000px;border-radius:0"><img src="img/cover-prep2.jpg"></div>
<div style="position:absolute;left:0;top:700px;width:1240px;height:300px;background:linear-gradient(rgba(74,47,34,0),#2E1C14)"></div>
<div style="position:absolute;left:60px;top:56px;background:#F7F0E5;border-radius:24px;padding:14px 22px"><img src="img/tpfm.png" style="height:84px;display:block"></div>
<div style="position:absolute;right:60px;top:70px;background:#B07A3A;color:#fff;font-weight:700;letter-spacing:3px;font-size:22px;padding:12px 24px;border-radius:40px">{EDISI}</div>
<div style="position:absolute;left:80px;right:80px;top:930px;color:#F7F0E5">
 <div style="font-size:26px;letter-spacing:8px;font-weight:600;color:#E0C08F">TEAM POWERFIT MALAYSIA</div>
 <div class="pf" style="font-size:150px;line-height:.95;margin-top:18px">Meal Plan</div>
 <div class="pf" style="font-size:64px;font-style:italic;color:#E0C08F;margin-top:6px">& Groceries List</div>
 <div style="font-size:28px;margin-top:26px;line-height:1.5;opacity:.92">15 hari · 5 resepi meal prep (3 hidangan setiap satu) · snek office-friendly · panduan nutrition</div>
 <div style="display:flex;gap:16px;margin-top:40px">
  <span class="badge o">500–600 <small>kcal lunch</small></span><span class="badge g">≤ 350 <small>kcal snek petang</small></span><span class="badge" style="background:#F7F0E5;color:#2E1C14">Meal prep <small>3 hidangan</small></span>
 </div>
</div>
<div style="position:absolute;left:80px;right:80px;bottom:110px;display:flex;justify-content:space-between;color:#E0C08F;font-size:24px;letter-spacing:6px;font-weight:600"><span>LOOK GREAT</span><span>FEEL GREAT</span><span>BE GREAT</span></div>
''')

# 2 info peserta
elak = ['Daging merah', 'Gula (gula putih, gula perang dll.)', 'Air berperisa, berwarna & manis, 3-in-1, jus dalam kotak', 'Garam berlebihan',
        'Perencah (kiub, MSG, serbuk perasa segera)', 'Frozen food, fast food, processed food & makanan dalam tin', 'Semua makanan bergoreng', 'Kuih-muih & manisan']
tips = ['Jangan pilih makanan bergoreng atau bersalut tepung', 'Pilih hidangan bakar, rebus atau kukus', 'Elakkan kuah (lebih daripada 3 sudu)',
        'Elakkan sayur bergoreng — pilih ulam atau sayur segar', 'Ikut portion yang disarankan dalam program']
add(head('INFO PESERTA', 'Sebelum Kita Mula', 'Ini pelan pemakanan peribadi anda. Pemantauan & bimbingan coach penting untuk penurunan berat badan yang sihat.') + f'''
<div class="card" style="position:absolute;left:70px;right:70px;top:420px;height:220px;padding:34px 40px;display:flex;gap:30px;align-items:center;background:#2E1C14;color:#F7F0E5">
 <div class="pf" style="font-size:90px;color:#E0C08F;line-height:1">!</div>
 <div style="font-size:26px;line-height:1.5">Ada alahan pada mana-mana makanan? <b>Rujuk coach anda secara peribadi</b> sebelum mula. Pelan ini dirangka untuk bantu proses penurunan berat badan secara optimum & efektif.</div>
</div>
<div class="card fit" data-max="32" style="position:absolute;left:70px;width:530px;top:680px;height:900px;padding:40px">
 <div class="lbl">PERKARA PERLU DIELAKKAN</div><ul class="l">{lis(elak)}</ul>
</div>
<div class="card fit" data-max="32" style="position:absolute;right:70px;width:530px;top:680px;height:900px;padding:40px;background:#EEF2E8">
 <div class="lbl" style="color:#4F7A3D">TAK SEMPAT MEAL PREP? TIPS MAKAN LUAR</div><ul class="l">{lis(tips)}</ul>
 <div class="ph" style="height:300px;margin-top:1em"><img src="img/pizza-sihat.jpg"></div>
</div>''', 'INFO PESERTA')

# 3 kandungan
toc = [('Senarai Barang Dapur', 4), ('Bahan Kering Asas', 5), ('Bahan Asas Nutrition', 6), ('Extra Resepi: Pes & Sos', 7), ('TPFM Specialty', 9),
       ('Panduan Nutrition', 12), ('Ringkasan Meal Plan 15 Hari', 15), ('Meal Plan 1 – 5 & Resepi Meal Prep', 16)]
rows = ''.join(f'<div style="display:flex;align-items:baseline;gap:16px;padding:26px 0;border-bottom:2px dashed #E3D3BD"><span class="pf" style="font-size:44px;color:#B07A3A;width:80px">{p:02d}</span><span style="font-size:34px;font-weight:600;flex:1">{E(t)}</span></div>' for t, p in toc)
add(head('KANDUNGAN', 'Isi Kandungan') + f'''
<div style="position:absolute;left:70px;width:620px;top:330px">{rows}</div>
<div style="position:absolute;right:70px;width:440px;top:350px;display:grid;gap:22px">
 <div class="ph" style="height:400px"><img src="img/nasi-hainan.jpg"></div><div class="ph" style="height:400px"><img src="img/roti-dadar.jpg"></div><div class="ph" style="height:400px"><img src="img/oats.jpg"></div>
</div>''', 'KANDUNGAN')

# 4 groceries
cols = ''
for t, im, groups in GROC:
    inner = ''.join(f'<div class="lbl" style="margin-top:.8em">{E(g.upper())}</div><ul class="l">{lis(it)}</ul>' for g, it in groups)
    cols += f'''<div class="card" style="display:flex;flex-direction:column;overflow:hidden">
 <div class="ph" style="height:130px;border-radius:0"><img src="img/{im}.jpg"></div>
 <div style="background:#2E1C14;color:#F7F0E5;font-weight:700;letter-spacing:2px;font-size:24px;padding:14px 24px">{E(t)}</div>
 <div class="fit" data-max="28" style="flex:1;padding:10px 22px 20px">{inner}</div></div>'''
add(head('GROCERIES LIST', 'Senarai Barang Dapur', 'Disusun ikut resepi meal plan ini — untuk 15 hari, 1 orang.') +
    f'<div style="position:absolute;left:70px;right:70px;top:390px;height:1250px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px">{cols}</div>', 'GROCERIES LIST')

# 5 bahan kering asas
def tile(im, t, d, h=330):
    return f'<div class="card" style="overflow:hidden"><div class="ph" style="height:{h}px;border-radius:0"><img src="img/{im}.jpg"></div><div style="padding:22px 28px"><div style="font-weight:700;font-size:28px">{E(t)}</div><div style="font-size:22px;color:#3F2A1F;margin-top:6px;line-height:1.4">{d}</div></div></div>'
add(head('GROCERIES LIST', 'Bahan Kering Asas', 'Pilihan yang betul dari awal — senang untuk konsisten.') + f'''
<div style="position:absolute;left:70px;right:70px;top:390px;display:grid;grid-template-columns:1fr 1fr;gap:26px">
{tile('beras', 'Beras', 'Beras perang, beras basmathi, beras rebus, beras merah atau beras low GI.')}
{tile('minyak', 'Minyak', '<b>Memasak:</b> pure olive oil / coconut cooking oil.<br><b>Salad:</b> extra virgin olive oil.')}
{tile('roti-wholemeal', 'Roti & Wrap', 'Pilih yang <b>WHOLEMEAL</b>. Semak label — bahan pertama mesti tepung gandum penuh.')}
{tile('pb', 'Peanut Butter', 'Pilih yang <b>NO ADDED SUGAR & SALT</b>. Had 1 sudu besar sekali makan.')}
</div>
<div class="card" style="position:absolute;left:70px;right:70px;top:1330px;height:250px;overflow:hidden;display:flex">
 <div class="ph" style="width:380px;border-radius:0"><img src="img/garam.jpg"></div>
 <div style="padding:40px;display:flex;flex-direction:column;justify-content:center"><div style="font-weight:700;font-size:30px">Garam Pink</div><div style="font-size:23px;color:#3F2A1F;margin-top:8px;line-height:1.45">Ganti garam biasa. Guna sedikit sahaja — elakkan perencah segera & kiub.</div></div>
</div>''', 'GROCERIES LIST')

# 6 bahan asas nutrition
NUT = [('almond-milk', 'Almond Milk', 'Tanpa gula. Untuk shake, overnight oats & puding.'),
 ('vsoy', 'Vsoy Multigrain', 'Ganti susu dalam shake — ½ cawan Vsoy + 1 cawan air.'),
 ('evco', 'Extra Virgin Coconut Oil', 'Sapu acuan muffin, waffle & pancake.'),
 ('oat-raw', 'Rolled Oats', 'Overnight oats, muffin, pancake & yogurt bowl.'),
 ('kurma', 'Kurma', 'Pemanis semula jadi untuk shake. 1–2 biji sahaja.'),
 ('buah', 'Buah-buahan', 'Pisang, beri, betik, epal — blend atau topping.'),
 ('greek-yogurt', 'Yogurt Asli (Plain)', 'Tanpa perisa. Shake lebih pekat & tinggi protein.'),
 ('chia-seed', 'Chia Seeds', 'Untuk pudding chia & overnight oats.'),
 ('kekacang', 'Kekacang', 'Badam, gajus, walnut — topping, segenggam kecil.'),
 ('madu', 'Madu', 'Sedikit sahaja untuk pancake & yogurt bowl.'),
 ('pb', 'Peanut Butter', 'No added sugar & salt. 1 sudu besar.'),
 ('shake', 'F1 Nutrition Shake', 'Sarapan & makan malam. Cara bancuh m/s 13–14.')]
ncards = ''.join(f'<div class="card" style="display:flex;overflow:hidden;height:186px"><div class="ph" style="width:186px;flex:none;border-radius:0"><img src="img/{im}.jpg"></div><div style="padding:18px 22px;display:flex;flex-direction:column;justify-content:center"><div style="font-weight:700;font-size:27px;line-height:1.15">{E(t)}</div><div style="font-size:21px;color:#3F2A1F;margin-top:6px;line-height:1.35">{E(d)}</div></div></div>' for im, t, d in NUT)
add(head('GROCERIES LIST', 'Bahan Asas Nutrition', 'Bahan sampingan untuk shake, puding & resepi TPFM Specialty.') +
    f'<div style="position:absolute;left:70px;right:70px;top:380px;display:grid;grid-template-columns:1fr 1fr;gap:20px">{ncards}</div>', 'GROCERIES LIST')

# 7-8 pes, 9-11 specialty: 2 recipes per page
def two(tag, title, sub, recs):
    out = head(tag, title, sub)
    for i, (im, name, bahan, cara) in enumerate(recs):
        y = 380 + i * 640
        out += f'''<div class="card" style="position:absolute;left:70px;right:70px;top:{y}px;height:610px;display:flex;overflow:hidden">
 <div class="ph" style="width:300px;border-radius:0"><img src="img/{im}.jpg"></div>
 <div class="fit" data-max="30" style="flex:1;padding:28px 34px">
  <div class="pf" style="font-size:1.75em;line-height:1.1;margin-bottom:.4em">{E(name)}</div>
  <div style="display:grid;grid-template-columns:1fr 1.1fr;gap:1.2em">
   <div><div class="lbl">BAHAN</div><ul class="l">{lis(bahan)}</ul></div>
   <div><div class="lbl">CARA</div><ol class="s">{steps(cara)}</ol></div>
  </div></div></div>'''
    return out
add(two('EXTRA RESEPI', 'Pes & Sos Homemade', 'Sos sihat yang wajib ada dalam peti sejuk — tanpa perencah segera.', PES[:2]), 'EXTRA RESEPI')
add(two('EXTRA RESEPI', 'Pes & Sos Homemade', 'Simpan dalam balang bersih, tahan 5–7 hari dalam peti sejuk.', PES[2:]), 'EXTRA RESEPI')
add(two('TPFM SPECIALTY', 'Resepi Istimewa TPFM', 'Variasi Meal 1 & Meal 5 menggunakan F1 Shake & nutrition lain.', SPEC[:2]), 'TPFM SPECIALTY')
add(two('TPFM SPECIALTY', 'Resepi Istimewa TPFM', 'Sarapan rasa dessert — tetap ikut pelan.', SPEC[2:4]), 'TPFM SPECIALTY')
add(two('TPFM SPECIALTY', 'Resepi Istimewa TPFM', 'Tukar-tukar perisa F1 supaya tak bosan.', SPEC[4:]), 'TPFM SPECIALTY')

# 12 rujukan nutrition
grid = ''.join(f'<div class="card" style="width:255px;height:280px;padding:16px;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center"><img src="img/{im}.png" style="height:180px;max-width:220px;object-fit:contain"><div style="font-weight:600;font-size:25px;margin-top:12px;line-height:1.25">{E(t)}</div></div>' for im, t in PACK)
add(head('NUTRITION GUIDANCE', 'Rujukan Nutrition', 'Produk yang mungkin ada dalam kit anda. Sukatan ikut apa yang anda terima — Junior atau Senior TPFM.') +
    f'<div style="position:absolute;left:70px;right:70px;top:420px;display:flex;flex-wrap:wrap;justify-content:center;gap:22px">{grid}</div>', 'NUTRITION GUIDANCE')

# 13 juniors
add(head('NUTRITION GUIDANCE', 'Penyediaan Nutrition · Juniors', 'Cara bancuh sarapan (Meal 1) & makan malam (Meal 5).') + f'''
<div class="card" style="position:absolute;left:70px;right:70px;top:400px;height:600px;display:flex;overflow:hidden">
 <div class="ph" style="width:480px;border-radius:0"><img src="img/shake.jpg"></div>
 <div style="flex:1;padding:44px 44px;font-size:27px">
  <div class="lbl">F1 NUTRITIONAL SHAKE</div>
  <ul class="l"><li><b>3 scoop</b> sudu panjang F1 <i>atau</i> <b>2 scoop</b> sudu pendek (ikut kit anda)</li><li><b>1 – 1¼ cawan</b> air sejuk kosong</li><li><b>2 – 3 ketul</b> ais</li></ul>
  <div style="margin-top:28px;display:flex;gap:14px;flex-wrap:wrap"><span class="badge">Blender <small>30 saat</small></span><span class="badge g">Shaker <small>goncang 20x</small></span></div>
 </div></div>
<div style="position:absolute;left:70px;right:70px;top:1040px;display:grid;grid-template-columns:1fr 1fr;gap:26px">
 <div class="card" style="padding:40px;font-size:26px;height:300px"><div class="lbl">GUNA BLENDER</div>Masukkan air & ais dahulu, kemudian F1. Blend hingga pekat & berbuih.</div>
 <div class="card" style="padding:40px;font-size:26px;height:300px"><div class="lbl">GUNA SHAKER</div>Isi air sejuk, masukkan F1, tutup rapat & goncang kuat. Tambah ais selepas itu.</div>
</div>
<div class="card" style="position:absolute;left:70px;right:70px;top:1380px;height:200px;padding:40px;background:#2E1C14;color:#F7F0E5;font-size:28px;display:flex;align-items:center">Rujuk video briefing cara bancuhan dalam group coaching masing-masing.</div>''', 'NUTRITION GUIDANCE')

# 14 seniors — jadual
COLS = [('M1', 'PAGI'), ('M2', 'SNEK PAGI'), ('M3', 'LUNCH'), ('M4', 'SNEK PETANG'), ('M5', 'MALAM')]
SEN = [
 ('pc-4462', 'F1 Shake', ['3 scoop', '', '', '', '3 scoop']),
 ('pc-0242', 'F3 Protein', ['1 scoop', '', '', '', '1 scoop']),
 ('pc-2864', 'Fibre', ['1 sudu', '', '', '', '1 sudu']),
 ('pc-0006', 'Aloe Concentrate', ['3 caps', '', '', '', '1 caps']),
 ('pc-0106', 'Teamix', ['1 scoop + 1¼ cawan air', '', '', '', '1 scoop + 1¼ cawan air']),
 ('pc-0056', 'Collagen', ['1–2 sudu', '', '', '', '']),
 ('pc-145K', 'ImmuLift', ['bersama Collagen', '', '', '', '']),
 ('pc-0065', 'Omega 3', ['1–2 biji', '', '', '', '1–2 biji']),
 ('pc-0020', 'Calcium', ['1 biji', '', '', '', '1 biji']),
 ('pc-3115', 'Multivitamin & Mineral', ['1 biji', '', '', '', '1 biji']),
 ('pc-0104', 'Celactivo', ['1 biji', '', '', '1 biji', '1 biji']),
 ('pc-218K', 'TurmeriX', ['1 kapsul', '', '', '', '']),
 ('pc-0077', 'TC Formula', ['', '', '1 biji', '', '']),
 ('pc-3150', 'NW Formula', ['', '', '', '', '1 scoop + 1¼ cawan air']),
]
CC = ['#B07A3A', '#8B5A2B', '#4F7A3D', '#8B5A2B', '#2E1C14']
G = 'display:grid;grid-template-columns:330px repeat(5,1fr);gap:6px'
th = '<div></div>' + ''.join(f'<div style="background:{CC[i]};color:#fff;border-radius:14px 14px 0 0;text-align:center;padding:10px 4px;font-weight:700"><div style="font-size:30px;line-height:1">{m}</div><div style="font-size:16px;letter-spacing:1px">{t}</div></div>' for i, (m, t) in enumerate(COLS))
food = ['F1 Shake', 'Snek pagi', 'Meal prep', 'Snek petang', 'F1 Shake']
tr = f'<div style="{G};height:60px"><div style="display:flex;align-items:center;font-weight:700;font-size:23px;padding-left:16px;background:#EEF2E8;border-radius:12px">Makan ikut pelan</div>' + ''.join(f'<div style="background:#EEF2E8;border-radius:12px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:600;font-size:20px">{f}</div>' for f in food) + '</div>'
for k, (im, nm, d) in enumerate(SEN):
    bg = '#fff' if k % 2 == 0 else '#FBF6EE'
    cells = ''.join(f'<div style="background:{bg};border-radius:12px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:21px;font-weight:600;line-height:1.15;padding:4px 10px;color:{CC[i] if v else "#D8C8B0"}">{E(v) if v else "–"}</div>' for i, v in enumerate(d))
    tr += f'<div style="{G};height:66px"><div style="background:{bg};border-radius:12px;display:flex;align-items:center;gap:12px;padding:0 12px"><img src="img/{im}.png" style="height:58px;width:52px;object-fit:contain"><span style="font-weight:700;font-size:22px;line-height:1.15">{E(nm)}</span></div>{cells}</div>'
add(head('NUTRITION GUIDANCE', 'Jadual Nutrition · Seniors', 'Pagi & malam: semua nutrition · siang: snek & meal prep ikut pelan.') +
    f'<div style="position:absolute;left:70px;right:70px;top:380px"><div style="{G}">{th}</div><div style="display:grid;gap:6px;margin-top:6px">{tr}</div></div>'
    '<div style="position:absolute;left:70px;right:70px;top:1548px;font-size:21px;color:#4A3426;line-height:1.45"><b>Pilihan shake:</b> 3 scoop F1 + 1 scoop F3 + 1 sudu Fibre <i>atau</i> 3 scoop F1 Select + 1 scoop F3. TC Formula diambil sebelum lunch. NW Formula dibancuh bersama 1 caps Aloe. TurmeriX diambil selepas makan, tidak sesuai untuk ibu mengandung.</div>', 'NUTRITION GUIDANCE')

# 15 summary
srows = ''
for i, L in enumerate(LUNCH):
    sp, spn, spk = SNEK_PAGI[i]; st = SNEK_PETANG[i]
    cell = lambda t, s, c='#fff': f'<div style="background:{c};border-radius:16px;padding:14px 16px;font-size:23px;line-height:1.25;display:flex;flex-direction:column;justify-content:center"><b>{t}</b><span style="color:#4A3426;font-size:19px;margin-top:4px">{s}</span></div>'
    srows += f'''<div style="display:grid;grid-template-columns:150px 1fr 1fr 1.3fr 1fr 1fr;gap:10px;height:205px">
 <div style="background:#2E1C14;color:#F7F0E5;border-radius:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center"><span style="font-size:18px;letter-spacing:2px;color:#E0C08F">MEAL PLAN</span><span class="pf" style="font-size:60px;line-height:1">{L["no"]}</span><span style="font-size:17px">{L["days"]}</span></div>
 {cell('F1 Shake', 'Nutrition shake')}{cell(E(spn), f'±{spk} kcal')}{cell(E(L["name"]), f'±{L["kcal"]} kcal · tinggi protein', '#EEF2E8')}{cell(E(st[1]), f'±{st[2]} kcal')}{cell('F1 Shake', 'Nutrition shake')}</div>'''
hdr = ''.join(f'<div style="text-align:center;font-weight:700;font-size:19px;letter-spacing:1px;color:#8B5A2B;line-height:1.25">{t}</div>' for t in ['', 'M1 · SARAPAN<br>7:30–8:00', 'M2 · SNEK<br>10:00', 'M3 · LUNCH<br>12:30–2:30', 'M4 · SNEK<br>5:00', 'M5 · MALAM<br>8:00–9:00'])
add(head('MEAL PREP', 'Ringkasan Meal Plan 15 Hari', 'Setiap meal plan untuk 3 hari — masak sekali, makan 3 kali.') + f'''
<div style="position:absolute;left:70px;right:70px;top:390px;display:grid;grid-template-columns:150px 1fr 1fr 1.3fr 1fr 1fr;gap:10px">{hdr}</div>
<div style="position:absolute;left:70px;right:70px;top:450px;display:grid;gap:14px">{srows}</div>
<div style="position:absolute;left:70px;right:70px;top:1560px;font-size:19px;color:#4A3426;line-height:1.5"><b>Singkatan:</b> F1 – Formula 1 Shake · F3 – Protein · OO – Olive Oil · CO – Coconut Oil · PB – Peanut Butter · sb – sudu besar · sk – sudu kecil · kcal anggaran setiap hidangan</div>''', 'MEAL PREP')

# meal plans: 2 pages each (menu harian + resepi lunch)
def mrow(m, t, c, im, title, sub, extra=''):
    return (f'<div class="card" style="display:flex;gap:26px;align-items:center;padding:18px;height:246px">'
            f'<div style="width:108px;height:108px;border-radius:50%;background:{c};color:#fff;font-weight:800;font-size:40px;display:flex;align-items:center;justify-content:center;flex:none">{m}</div>'
            f'<div class="ph" style="width:210px;height:210px;flex:none"><img src="img/{im}.jpg"></div>'
            f'<div class="fit" data-max="36" style="flex:1;height:210px;display:flex;flex-direction:column;justify-content:center">'
            f'<div class="lbl" style="font-size:.7em">{t}</div><div style="font-weight:700;font-size:1.15em;line-height:1.2">{title}</div>'
            f'<div style="color:#4A3426;font-size:.85em;margin-top:.2em">{sub}</div>{extra}</div></div>')
F1SUB = 'Smoothie / puding / overnight oats / muffin / pancake (m/s 9–11)'
for i, L in enumerate(LUNCH):
    sp = SNEK_PAGI[i]; st = SNEK_PETANG[i]
    sti = f'<div style="font-size:.8em;margin-top:.3em;line-height:1.35">{E(" · ".join(st[3]))}</div>'
    rows = (mrow('M1', 'SARAPAN · 7:30 – 8:00', '#B07A3A', 'shake', 'F1 Nutrition Shake', F1SUB) +
            mrow('M2', 'SNEK PAGI · 10:00', '#8B5A2B', sp[0], E(sp[1]), f'±{sp[2]} kcal') +
            mrow('M3', 'LUNCH · 12:30 – 2:30', '#4F7A3D', L['img'], E(L['name']), f'±{L["kcal"]} kcal · tinggi protein · resepi di halaman sebelah →') +
            mrow('M4', 'SNEK PETANG · 5:00', '#8B5A2B', st[0], E(st[1]), f'±{st[2]} kcal', sti) +
            mrow('M5', 'MALAM · 8:00 – 9:00', '#2E1C14', 'shake', 'F1 Nutrition Shake', F1SUB))
    add(head(L['days'].upper(), f'Meal Plan {L["no"]}', 'Menu harian — ulang 3 hari.') +
        f'<div style="position:absolute;left:70px;right:70px;top:370px;display:grid;gap:18px">{rows}</div>', f'MEAL PLAN {L["no"]}')
    add(f'<div class="ph" style="position:absolute;left:0;top:0;width:1240px;height:620px;border-radius:0"><img src="img/{L["img"]}.jpg"></div>'
        f'<div style="position:absolute;left:60px;top:50px;background:#F7F0E5;color:#2E1C14;font-weight:700;letter-spacing:2px;font-size:22px;padding:10px 20px;border-radius:30px">MEAL PLAN {L["no"]} · M3 · MEAL PREP 3 HIDANGAN</div>'
        f'<div class="card" style="position:absolute;left:70px;right:70px;top:540px;bottom:110px;padding:40px 50px;display:flex;flex-direction:column">'
        f'<div class="pf" style="font-size:62px;line-height:1.05">{E(L["name"])}</div>'
        f'<div style="font-size:26px;color:#3F2A1F;margin-top:6px">{E(L["sub"])}</div>'
        f'<div style="display:flex;gap:12px;margin-top:18px;flex-wrap:wrap;align-items:center"><span class="badge" style="font-size:28px">±{L["kcal"]} <small>kcal / hidangan</small></span><span class="badge g" style="font-size:28px">Tinggi <small>protein</small></span>'
        f'<span style="font-size:23px;margin-left:10px"><b>Karbo:</b> {E(L["karbo"])} · <b>Protein:</b> {E(L["protein"])}</span></div>'
        f'<div class="fit" data-max="28" style="flex:1;margin-top:24px;display:grid;grid-template-columns:1fr 1.15fr;gap:1.4em">'
        f'<div><div class="lbl">BAHAN (3 HIDANGAN)</div><ul class="l">{lis(L["bahan"])}</ul></div>'
        f'<div><div class="lbl">CARA PENYEDIAAN</div><ol class="s">{steps(L["cara"])}</ol></div></div></div>', f'MEAL PLAN {L["no"]} · RESEPI')

for n, (b, s) in enumerate(pages, 1):
    page(n, b, s)
print(len(pages), 'pages')
