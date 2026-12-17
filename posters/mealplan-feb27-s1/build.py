# Meal Plan TPFM — Februari 2027 Season 1. A4 pages at 1240x1754. Each month has its own background palette (THEME); text stays dark for contrast.
# Outputs p-01.html .. p-NN.html. Boxes with class "fit" shrink their own font until they stop overflowing.
import os, html
OUT = os.path.dirname(os.path.abspath(__file__))
EDISI = 'FEBRUARI 2027 · SEASON 1'
CODE = 'MP · FEB 2027 · S1'
E = html.escape

# ---------- data ----------
LUNCH = [
 dict(no=1, days='Hari 1 – 3', img='nasi-lemak', name='Nasi Lemak Sihat', sub='tanpa santan, ayam bakar kunyit & sambal sihat',
  kcal=560, prot=52, karbo='Nasi basmathi', protein='Dada ayam & telur',
  bahan=['1 cawan (190g) beras basmathi', '2 helai daun pandan – simpul', '1 batang serai + 1 inci halia – ketuk', 'Secubit garam pink',
         '#Lauk', '450g dada ayam – hiris tebal', '½ sk serbuk kunyit + garam pink + 1 sk olive oil', '3 biji telur – rebus',
         '6 sb Sambal Sihat (resepi halaman 7–8)', '1 biji timun – hiris', '30g kacang tanah panggang (10 biji setiap hidangan)'],
  cara=['Masak nasi dengan daun pandan, serai, halia & secubit garam — wangi tanpa santan.',
        'Perap ayam dengan kunyit, garam & OO. Bakar dalam air fryer 200°C 15 minit.',
        'Rebus telur 10 minit, kupas & belah dua.',
        'Panaskan Sambal Sihat sebentar.',
        'Bahagi ke 3 bekas: nasi, ayam, telur, timun, 2 sb sambal & 10 biji kacang.']),
 dict(no=2, days='Hari 4 – 6', img='burger-ayam', name='Burger Ayam Wholemeal', sub='patty ayam homemade, air fryer tanpa minyak',
  kcal=550, prot=50, karbo='Roti burger wholemeal', protein='Ayam kisar (dada)',
  bahan=['450g ayam kisar (bahagian dada)', '3 biji roti burger wholemeal', '½ biji bawang besar – cincang halus', '2 ulas bawang putih – cincang',
         '3 sb rolled oat (pengikat) + 1 biji telur', '1 sk lada hitam, ½ sk paprika, garam pink', '#Isi', 'Daun salad, 2 biji tomato, 1 biji timun',
         '½ biji bawang holland – hiris', '3 keping cheese slice (pilihan)', '#Sos', '3 sb yogurt asli + 1 sb sos cili'],
  cara=['Gaul ayam kisar dengan bawang, oat, telur & perasa. Bentuk 3 patty tebal.',
        'Masak dalam air fryer 190°C 12–14 minit, terbalikkan separuh masa.',
        'Gaul yogurt & sos cili untuk sos burger.',
        'Simpan patty, sayur, sos & roti dalam bekas berasingan supaya roti tak lembik.',
        'Semasa makan: bakar roti, susun salad, patty, cheese, tomato, timun & sos.']),
 dict(no=3, days='Hari 7 – 9', img='ikan-stim', name='Ikan Siakap Kukus Limau', sub='dengan nasi basmathi & sawi celur',
  kcal=505, prot=42, karbo='Nasi basmathi', protein='Isi ikan siakap',
  bahan=['3 keping isi ikan siakap / tilapia (±150g sekeping)', '1¼ cawan (235g) beras basmathi', '#Sos limau', 'Jus 4 biji limau nipis',
         '6 biji cili padi + 4 ulas bawang putih – tumbuk', '2 batang serai – hiris halus', '1 sb sos ikan + 1 sk madu', '½ cawan air',
         '#Sayur', '300g sawi / pak choy', '1 biji tomato – hiris', 'Daun ketumbar'],
  cara=['Gaul semua bahan sos limau.',
        'Susun ikan atas pinggan, tuang sos & tomato. Kukus 12–15 minit.',
        'Masak nasi basmathi seperti biasa.',
        'Celur sawi 1 minit, toskan.',
        'Bahagi ke 3 bekas. Simpan sos berasingan; kukus / microwave semula sebelum makan.']),
 dict(no=4, days='Hari 10 – 12', img='sohoon-goreng', name='Sohoon Goreng Udang Sihat', sub='sedikit minyak, penuh sayur',
  kcal=525, prot=40, karbo='Sohoon', protein='Udang & telur',
  bahan=['200g sohoon – rendam air suam 10 minit, toskan', '450g udang – buang kulit', '3 biji telur', '¼ biji kobis – hiris', '1 batang lobak merah – hiris halus',
         '100g taugeh + 2 batang sawi', '4 ulas bawang merah + 4 ulas bawang putih – tumbuk', '2 sb Sambal Sihat / cili kisar',
         '2 sb kicap rendah garam + 1 sb sos tiram', '1 sb olive oil', 'Daun bawang & limau kasturi'],
  cara=['Tumis bahan tumbuk & sambal dengan 1 sb OO hingga wangi.',
        'Masukkan udang 2 minit. Tolak ke tepi, pecahkan telur & kacau hancur.',
        'Masukkan lobak merah, kobis & sawi, kacau 1 minit.',
        'Masukkan sohoon, kicap, sos tiram & sedikit air. Gaul perlahan hingga kering.',
        'Masukkan taugeh & daun bawang. Bahagi ke 3 bekas, hidang dengan limau kasturi.']),
 dict(no=5, days='Hari 13 – 15', img='nasi-goreng', name='Nasi Goreng Kampung Sihat', sub='ayam carik, kangkung & ikan bilis',
  kcal=540, prot=48, karbo='Nasi basmathi', protein='Dada ayam & telur',
  bahan=['1 cawan (190g) beras basmathi – masak semalam & sejukkan', '400g dada ayam – rebus & carik', '3 biji telur', '2 ikat kangkung – potong',
         '2 sb ikan bilis – basuh & kisar halus (perasa asli)', '5 ulas bawang merah + 3 ulas bawang putih + 6 cili padi – tumbuk', '1 sb olive oil',
         '1 sb kicap rendah garam', 'Garam pink & lada sulah', '1 biji timun – hiris'],
  cara=['Tumis bahan tumbuk & ikan bilis kisar dengan OO hingga wangi.',
        'Pecahkan telur, kacau hancur.',
        'Masukkan ayam carik & nasi, gaul rata dengan api besar.',
        'Masukkan kangkung & kicap, masak 1–2 minit. Perasakan dengan garam & lada sulah.',
        'Bahagi ke 3 bekas bersama timun.']),
]

SNEK_PAGI = [
 ('s-betik', '1 Hiris Betik + 1 Telur Rebus', 140),
 ('s-yogurt-pisang', '100g Yogurt Asli + ½ Biji Pisang', 150),
 ('s-mandarin', '1 Biji Limau Mandarin + 10 Biji Kacang Tanah', 140),
 ('s-nanas', '1 Cawan Nanas + 1 Telur Rebus', 150),
 ('s-epal-merah', '1 Biji Epal Merah + 1 Keping Cheese', 140),
]

SNEK_PETANG = [
 ('tauhu-sumbat', 'Tauhu Sumbat Bakar', 230,
  ['2 keping tauhu keras – belah jadi poket', 'Isi: timun, lobak merah & taugeh – hiris halus', 'Bakar dalam air fryer 180°C 10 minit', 'Cicah 1 sb sos cili / Sambal Sihat']),
 ('roti-pb', 'Roti Wholemeal Peanut Butter', 290,
  ['2 keping roti wholemeal', '1 sb peanut butter (no added sugar & salt)', '½ biji pisang – hiris', 'Tabur sedikit kayu manis (pilihan)']),
 ('popia-basah', 'Popia Basah Sihat', 260,
  ['2 keping kulit popia', 'Isi: sengkuang & lobak merah – tumis sedikit OO', '1 biji telur dadar – hiris + daun salad', 'Sapu sedikit sos cili, gulung']),
 ('yogurt-fruit', 'Yogurt Fruit Bowl', 230,
  ['150g yogurt asli (plain)', '1 cawan buah potong – betik, pisang, tembikai', '1 sb rolled oat / kacang panggang', 'Renjis sedikit madu (pilihan)']),
 ('wrap-tuna', 'Wrap Tuna Wholemeal', 260,
  ['1 keping wholemeal wrap', '60g tuna dalam air (in water) – toskan', '1 sb yogurt asli + bawang besar cincang', 'Daun salad, timun & tomato – gulung']),]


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
   '50ml Vsoy multigrain + 1 sb chia seeds (rendam semalaman)', '#Shake', '2 scoop F1', '100ml air + 50ml Vsoy multigrain', '5 ketul ais'], [
   'Kacau chia seeds dengan Vsoy, simpan dalam peti sejuk semalaman.',
   'Blend bahan shake sehingga pekat.',
   'Tuang shake di atas chia seeds. Hias dengan buah atau kekacang kegemaran.']),
 ('oats', 'Magical Overnight Oats Shake', [
   '3 sudu shake rolled oat', '150ml Vsoy / almond milk', '1 sk chia seed (rendam air panas)',
   'Buah naga, kiwi & strawberi – hiris nipis', 'Kekacang sihat', '#Shake', '3 scoop F1 + 300ml air sejuk + ais'], [
   'Campur oat + susu (tambah sedikit air jika oat tak tenggelam). Masukkan chia seed, kacau.',
   'Simpan dalam peti ais semalaman.',
   'Esoknya tekan hirisan buah di dinding balang supaya cantik.',
   'Blend shake hingga pekat, tuang perlahan-lahan. Tabur kekacang di atas.']),
 ('muffin', 'High Protein Shake Muffin', [
   '3 sudu F1', '½ biji pisang', '1–2 sudu oat (blend jadi tepung)', '1 sk serbuk penaik', '30–50ml susu almond'], [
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
   '50ml air panas + 100ml air kosong', '3 sb F1', '1 sb F3', '#Tiada F3?', '20ml air panas + 100ml air kosong + 3 sb F1'], [
   'Blend semua bahan 1 minit, tuang ke dalam bekas.',
   '2 lapisan: biar lapisan pertama 30 minit, kemudian tuang lapisan kedua (perisa lain).',
   'Masuk chiller tanpa tutup hingga keras sedikit. Hias dengan kekacang & buah.']),
]

GROC = [
 ('BAHAN KERING', 'beras', [
   ('Karbohidrat', ['Beras basmathi', 'Sohoon', 'Roti wholemeal, roti burger & wholemeal wrap', 'Kulit popia', 'Rolled oat']),
   ('Perasa & lain-lain', ['Olive oil', 'Garam pink, lada hitam & lada sulah', 'Serbuk kunyit & paprika', 'Kicap rendah garam',
                           'Sos tiram, sos ikan & sos cili', 'Ikan bilis', 'Kacang tanah panggang', 'Peanut butter (no added sugar)', 'Tuna dalam air (in water)'])]),
 ('SAYUR & BUAH', 'groceries', [
   ('Sayuran', ['Bawang besar, merah, putih & holland', 'Halia, serai & daun pandan', 'Cili padi & cili merah', 'Daun bawang & daun ketumbar',
                'Timun & tomato', 'Kangkung', 'Sawi / pak choy', 'Kobis & lobak merah', 'Taugeh & sengkuang', 'Daun salad',
                'Limau nipis & limau kasturi']),
   ('Buah', ['Betik', 'Pisang', 'Limau mandarin', 'Nanas', 'Epal merah', 'Tembikai'])]),
 ('PROTEIN & TENUSU', 's-telur', [
   ('Protein', ['Dada ayam – ±1kg', 'Ayam kisar (dada) – 450g', 'Isi ikan siakap / tilapia – 3 keping', 'Udang – 450g', 'Telur – ±19 biji',
                'Tauhu keras – 6 keping']),
   ('Tenusu', ['Yogurt asli (plain) – ±1kg', 'Cheese slice', 'Vsoy multigrain'])]),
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
    open(os.path.join(OUT, f'p-{n:02d}.html'), 'w').write(themed(doc))

def lis(items):
    return ''.join(f'<li class="sh">{E(i[1:])}</li>' if i.startswith('#') else f'<li>{E(i)}</li>' for i in items)

def steps(items):
    return ''.join(f'<li>{E(i)}</li>' for i in items)

def head(tag, title, sub=''):
    return f'<div class="h1"><span class="tag">{E(tag)}</span><h1>{title}</h1>' + (f'<p>{E(sub)}</p>' if sub else '') + '</div>'


# Monthly palette: maps the base (January) colours to this month's. Keep text colours dark so they stay readable.
THEME = {'#F7F0E5': '#FBEAEA', '#E3D3BD': '#EDC9CB', '#FBF6EE': '#FDF4F4', '#D8C8B0': '#E5B8BC',
         '#2E1C14': '#3A1A24', '#3F2A1F': '#4A2530', '#4A3426': '#55303A', '#8B5A2B': '#9A3B4E',
         '#B07A3A': '#C25B6E', '#E0C08F': '#F4B6C0', 'rgba(74,47,34,0)': 'rgba(58,26,36,0)'}
def themed(t):
    for k, v in THEME.items():
        t = t.replace(k, v)
    return t
pages = []
def add(body, sec=''):
    pages.append((body, sec))

# 1 cover
add(f'''
<div style="position:absolute;inset:0;background:#2E1C14"></div>
<div style="position:absolute;left:0;top:0;width:1240px;height:1000px;display:grid;grid-template-columns:620px 1fr 1fr;grid-template-rows:1fr 1fr;gap:6px;background:#2E1C14">
 <div class="ph" style="grid-row:1/3;border-radius:0"><img src="img/{LUNCH[0]['img']}.jpg"></div>
 <div class="ph" style="border-radius:0"><img src="img/{LUNCH[1]['img']}.jpg"></div><div class="ph" style="border-radius:0"><img src="img/{LUNCH[2]['img']}.jpg"></div>
 <div class="ph" style="border-radius:0"><img src="img/{LUNCH[3]['img']}.jpg"></div><div class="ph" style="border-radius:0"><img src="img/{LUNCH[4]['img']}.jpg"></div>
</div>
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
 <div class="ph" style="height:300px;margin-top:1em"><img src="img/nasi-lemak.jpg"></div>
</div>''', 'INFO PESERTA')

# 3 kandungan
toc = [('Senarai Barang Dapur', 4), ('Bahan Kering Asas', 5), ('Bahan Asas Nutrition', 6), ('Extra Resepi: Pes & Sos', 7), ('TPFM Specialty', 9),
       ('Panduan Nutrition', 12), ('Ringkasan Meal Plan 15 Hari', 15), ('Meal Plan 1 – 5 & Resepi Meal Prep', 16)]
rows = ''.join(f'<div style="display:flex;align-items:baseline;gap:16px;padding:26px 0;border-bottom:2px dashed #E3D3BD"><span class="pf" style="font-size:44px;color:#B07A3A;width:80px">{p:02d}</span><span style="font-size:34px;font-weight:600;flex:1">{E(t)}</span></div>' for t, p in toc)
add(head('KANDUNGAN', 'Isi Kandungan') + f'''
<div style="position:absolute;left:70px;width:620px;top:330px">{rows}</div>
<div style="position:absolute;right:70px;width:440px;top:350px;display:grid;gap:22px">
 <div class="ph" style="height:400px"><img src="img/ikan-stim.jpg"></div><div class="ph" style="height:400px"><img src="img/popia-basah.jpg"></div><div class="ph" style="height:400px"><img src="img/oats.jpg"></div>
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
 ('vsoy', 'Vsoy Multigrain', 'Ganti susu dalam shake — 100ml + 200–250ml air.'),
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
  <ul class="l"><li><b>3 scoop</b> sudu panjang F1 <i>atau</i> <b>2 scoop</b> sudu pendek (ikut kit anda)</li><li><b>250 – 300ml</b> air sejuk kosong</li><li><b>2 – 3 ketul</b> ais</li></ul>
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
 ('pc-0106', 'Teamix', ['1 scoop + 300ml air', '', '', '', '1 scoop + 300ml air']),
 ('pc-0056', 'Collagen', ['1–2 sudu', '', '', '', '']),
 ('pc-145K', 'ImmuLift', ['bersama Collagen', '', '', '', '']),
 ('pc-0065', 'Omega 3', ['1–2 biji', '', '', '', '1–2 biji']),
 ('pc-0020', 'Calcium', ['1 biji', '', '', '', '1 biji']),
 ('pc-3115', 'Multivitamin & Mineral', ['1 biji', '', '', '', '1 biji']),
 ('pc-0104', 'Celactivo', ['1 biji', '', '', '1 biji', '1 biji']),
 ('pc-218K', 'TurmeriX', ['1 kapsul', '', '', '', '']),
 ('pc-0077', 'TC Formula', ['', '', '1 biji', '', '']),
 ('pc-3150', 'NW Formula', ['', '', '', '', '1 scoop + 300ml air']),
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
 {cell('F1 Shake', 'Nutrition shake')}{cell(E(spn), f'±{spk} kcal')}{cell(E(L["name"]), f'±{L["kcal"]} kcal · {L["prot"]}g protein', '#EEF2E8')}{cell(E(st[1]), f'±{st[2]} kcal')}{cell('F1 Shake', 'Nutrition shake')}</div>'''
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
            mrow('M3', 'LUNCH · 12:30 – 2:30', '#4F7A3D', L['img'], E(L['name']), f'±{L["kcal"]} kcal · {L["prot"]}g protein · resepi di halaman sebelah →') +
            mrow('M4', 'SNEK PETANG · 5:00', '#8B5A2B', st[0], E(st[1]), f'±{st[2]} kcal', sti) +
            mrow('M5', 'MALAM · 8:00 – 9:00', '#2E1C14', 'shake', 'F1 Nutrition Shake', F1SUB))
    add(head(L['days'].upper(), f'Meal Plan {L["no"]}', 'Menu harian — ulang 3 hari.') +
        f'<div style="position:absolute;left:70px;right:70px;top:370px;display:grid;gap:18px">{rows}</div>', f'MEAL PLAN {L["no"]}')
    add(f'<div class="ph" style="position:absolute;left:0;top:0;width:1240px;height:620px;border-radius:0"><img src="img/{L["img"]}.jpg"></div>'
        f'<div style="position:absolute;left:60px;top:50px;background:#F7F0E5;color:#2E1C14;font-weight:700;letter-spacing:2px;font-size:22px;padding:10px 20px;border-radius:30px">MEAL PLAN {L["no"]} · M3 · MEAL PREP 3 HIDANGAN</div>'
        f'<div class="card" style="position:absolute;left:70px;right:70px;top:540px;bottom:110px;padding:40px 50px;display:flex;flex-direction:column">'
        f'<div class="pf" style="font-size:62px;line-height:1.05">{E(L["name"])}</div>'
        f'<div style="font-size:26px;color:#3F2A1F;margin-top:6px">{E(L["sub"])}</div>'
        f'<div style="display:flex;gap:12px;margin-top:18px;flex-wrap:wrap;align-items:center"><span class="badge" style="font-size:28px">±{L["kcal"]} <small>kcal / hidangan</small></span><span class="badge g" style="font-size:28px">{L["prot"]}g <small>protein</small></span>'
        f'<span style="font-size:23px;margin-left:10px"><b>Karbo:</b> {E(L["karbo"])} · <b>Protein:</b> {E(L["protein"])}</span></div>'
        f'<div class="fit" data-max="28" style="flex:1;margin-top:24px;display:grid;grid-template-columns:1fr 1.15fr;gap:1.4em">'
        f'<div><div class="lbl">BAHAN (3 HIDANGAN)</div><ul class="l">{lis(L["bahan"])}</ul></div>'
        f'<div><div class="lbl">CARA PENYEDIAAN</div><ol class="s">{steps(L["cara"])}</ol></div></div></div>', f'MEAL PLAN {L["no"]} · RESEPI')

for n, (b, s) in enumerate(pages, 1):
    page(n, b, s)
print(len(pages), 'pages')
