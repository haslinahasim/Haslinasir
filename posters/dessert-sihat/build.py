# E-book Dessert Sihat TPFM: 1080x1440 (3:4) pages, cream & brown. One recipe per page.
# Outputs p-00.html (cover), p-01.html (senarai), d-01..d-22.html.
# Ingredient / step items starting with '#' are sub-headings.

R = [
 ('biskut', 'Biskut Sihat', 'BAKAR', '', [
   '1 cawan instant oats', '½ cawan Formula 3 Protein', '⅓ cawan tepung gandum', '1½ ts serbuk penaik',
   '1½ ts Tea Mix', '¼ ts garam pink', '2 sb VCO', '1 biji putih telur (besar)', '1 ts esen vanila',
   '¼ cawan madu', '5 sb (75ml) susu almond', '¾ cawan lobak merah (disagat)'], [
   'Satukan oats, F3, tepung gandum, serbuk penaik, Tea Mix dan garam pink dalam satu mangkuk.',
   'Dalam mangkuk lain, pukul VCO, putih telur dan esen vanila. Campurkan susu almond dan madu.',
   'Masukkan campuran tepung sedikit demi sedikit, akhir sekali lobak merah. Simpan adunan dalam peti sejuk 30 minit.',
   'Panaskan oven 160°C. Lapik loyang dengan baking paper.',
   'Letak adunan dalam loyang, penyekkan sedikit. Bakar 15 minit (api atas bawah) + 5 minit (api bawah).',
   'Biarkan sejuk dalam loyang 10 minit, kemudian pindahkan ke wire rack.'], ''),
 ('puding-parfait', 'Healthy Puding Parfait', 'SEJUK', '170 kalori · 22g protein', [
   '4 scoop F1 Smooth Chocolate (atau sebarang perisa)', '2 scoop Formula 3 Protein', '200ml air suhu bilik / sejuk'], [
   'Blend semua bahan selama 1 minit.', 'Tuang ke dalam bekas hidangan.',
   'Simpan dalam freezer 30 minit. Sedia dinikmati!'], 'Resipi mudah, guna bahan Herbalife sahaja.'),
 ('brownies', 'Healthy Brownies', 'BAKAR', '', [
   '100g pure butter atau ½ cawan VCO', '50g tepung organik / tepung almond', '3 scoop F1 Smooth Chocolate',
   '2 scoop Formula 3 Protein', '50g rolled oat', '200g dark chocolate', '1 biji telur atau flaxseed egg',
   '150g ubi keledek', 'Sedikit strawberi untuk hiasan'], [
   'Cairkan dark chocolate dengan teknik double boil.', 'Cairkan butter dalam bekas berasingan. Masukkan telur, kacau sebentar.',
   'Masukkan ubi, rolled oat, tepung, F1 dan F3. Gaul hingga sebati.', 'Bakar pada 170°C selama 30–40 minit.',
   'Biar sejuk sedikit sebelum masuk peti sejuk.'], ''),
 ('choc-muffin', 'Healthy Protein Choc Muffin', 'BAKAR', '3 hidangan · ±250 kalori setiap satu', [
   '1 biji telur', '1 sudu plain yogurt', '2 sudu madu', '2 sudu olive oil', '2 sudu chip coklat',
   '2 sudu badam (potong kecil)', '½ ts esen vanila', '½ ts garam', '1 sudu oat (dikisar jadi tepung)', '2 sudu F1 Smooth Chocolate'], [
   'Panaskan oven selama 5 minit.', 'Kacau telur dalam bekas, masukkan semua bahan dan kacau hingga sebati.',
   'Isi 3 bekas muffin (separuh penuh).', 'Bakar selama 10 minit. Siap dihidang.'], ''),
 ('almond-choc', 'Favourite Almond Chocolate', 'SEJUK', '10 kiub kecil · ±450 kalori keseluruhan', [
   '3 scoop F1 Smooth Chocolate', '1 scoop Formula 3 Protein', '2 sb olive oil', '3 sb badam (dicincang)'], [
   'Gaul semua bahan hingga sebati.', 'Masukkan ke dalam bekas kiub ais.', 'Simpan dalam freezer setengah jam. Siap dihidang.'], ''),
 ('kek-cawan', 'Kek Cawan 2 Minit', 'MICROWAVE', '', [
   '2 scoop F1', '1 scoop Mixed Fibres', '1 biji telur', '1 ts EVCO', '2 sb susu almond', 'Chip dark chocolate (pilihan)'], [
   'Campurkan semua bahan dalam mixer / blender.', 'Tuang ke dalam cawan.', 'Masak dalam microwave selama 2 minit.'], ''),
 ('banana-muffin', 'Banana Easy Muffin', 'BAKAR', '4 muffin · ±90 kalori setiap satu', [
   '2 biji pisang sederhana', '1 biji telur', '#Bahan tambahan', '2 sudu badam (potong kecil)', '2 sudu chip coklat'], [
   'Lenyekkan pisang dan campur semua bahan hingga sekata.', 'Bakar dalam oven selama 15 minit.'], ''),
 ('pudding-protein', 'Pudding Protein TPFM', 'SEJUK', '', [
   '#Lapisan 1', '400ml air', '20g serbuk agar-agar / jeli', '2 sudu madu / stevia', 'Buah-buahan pilihan',
   '#Lapisan 2', '2 sudu F1 Cookie Crunch / Vanilla / Summer Berries', '400ml susu soya / almond', '2 sudu madu / maple syrup',
   '1 sudu Mixed Fibres (jika ada)', '1 sudu Formula 3 Protein', 'Sedikit serbuk agar-agar'], [
   '#Lapisan 1', 'Didihkan bahan lapisan 1, tunggu 5 minit, kemudian tapis.',
   'Tuang sedikit ke dasar acuan, susun buah dengan cantik, tuang baki agar-agar. Sejukkan 30 minit.',
   '#Lapisan 2', 'Blend F1 dengan susu, masukkan bahan lain. Didihkan, sejukkan di luar 15 minit.',
   'Tuang atas lapisan 1 yang dah keras. Sejukkan dan sedia dihidang.'], ''),
 ('mug-cake', 'Healthy Meal Mug Cake', 'MICROWAVE', '', [
   '3 scoop F1 Smooth Chocolate', '1 scoop Formula 3 Protein', '1 biji telur', '1 ts EVCO', '1 ts greek yogurt asli',
   '2 cubit baking powder', '2 cubit baking soda', '1 cubit serbuk kayu manis', '2 titik esen vanila'], [
   'Pukul telur dalam mixer hingga kembang.', 'Masukkan semua bahan lain dan blend.',
   'Tuang ke dalam mug yang disapu sedikit minyak kelapa.', 'Bakar 2 minit dalam microwave. Siap!'], ''),
 ('waffle', 'Waffle Sihat', 'BAKAR', '', [
   '2 scoop Formula 3 Protein', '2 scoop F1 Vanilla / Smooth Chocolate', '1 biji telur (penuh)', '1 biji putih telur'], [
   'Campurkan semua bahan.', 'Bakar dalam acuan waffle.', 'Siap dihidang. Selamat mencuba!'], ''),
 ('cupcake-fruit', 'Cup Cake Fruit', 'SEJUK', '', [
   '2 cawan greek yogurt asli', '3 scoop F1 Cookie Crunch', 'Buah-buahan pilihan untuk hiasan'], [
   'Kacau yogurt dan F1 hingga sebati.', 'Isi acuan cup cake separuh penuh.',
   'Hias dengan buah-buahan pilihan.', 'Sejukkan dalam freezer 1–2 jam.'], ''),
 ('ice-cream-cake', 'Herbalife Ice Cream Cake', 'SEJUK', '10 potong', [
   '20 scoop (200g) F1 Smooth Chocolate', '400ml susu segar', '2 scoop Mixed Fibres', '200g biskut digestive (dipecah kecil)'], [
   'Gaul semua bahan kecuali biskut dalam mangkuk hingga sebati.', 'Masukkan biskut, tuang ke dalam bekas.',
   'Simpan dalam freezer 3 jam atau semalaman.', 'Potong 10 bahagian. Tabur sedikit Mixed Fibres sebagai topping.'], ''),
 ('teh-tarik', 'Teh Tarik Healthy', 'MINUMAN', '', [
   '250ml air panas', '2 sb Formula 3 Protein', '1 sudu Mixed Fibres', '8 sudu Tea Mix Honey Ginger'], [
   'Blend semua bahan sampai berbuih.', 'Siap dihidang.'], ''),
 ('fruit-cocktail', 'Fruit Cocktail', 'MINUMAN', '', [
   '350ml air sejuk', '3 ketul ais', '1 penutup Herbal Aloe Mango', '1 penutup Herbal Aloe Mandarin',
   '1 ts Mixed Fibres', '½ ts Tea Mix Peach', '½ cawan buah potong (nanas, epal, beri)', 'Secubit biji selasih (jika ada)', 'Sehelai daun pudina (jika ada)'], [
   'Blend air, ais, Aloe, Fibre dan Tea Mix hingga berbuih.', 'Tuang ke dalam gelas berisi buah potong.',
   'Tabur biji selasih dan daun pudina. Minum sejuk.'], ''),
 ('protein-ball', 'Protein Ball Coklat', 'TANPA BAKAR', '', [
   '3 scoop F1 Smooth Chocolate', '2 sb peanut butter', '½ cawan serbuk kelapa', '3 sb VCO', '2 sb madu',
   '#Salutan', '1 cawan oat (dikisar)', '15–20 biji badam (dikisar)'], [
   'Gaul semua bahan kecuali oat dan badam hingga sebati.', 'Bentukkan bulat-bulat.',
   'Salut dengan serbuk kelapa, oat dan badam kisar.'], ''),
 ('lempeng', 'Lempeng Bawang Cendawan', 'MASAK', '2 hidangan', [
   '1 batang daun kucai (dicincang)', '1 batang daun bawang (dicincang)', '½ biji bawang merah (dicincang)', '2 biji telur',
   '1 scoop F1 Vanilla', '1 scoop Formula 3 Protein', 'Mixed herbs', 'Cendawan / ayam hiris (pilihan)'], [
   'Pukul telur dan campurkan semua bahan dalam mangkuk.', 'Panaskan non-stick pan, tuang adunan.',
   'Susun hirisan cendawan atau ayam jika mahu.', 'Masak hingga garing. Siap dihidang.'], ''),
 ('popsicles', 'Powerfit Popsicles', 'SEJUK', '', [
   '2 scoop CR7 Drive', '2 scoop Mixed Fibres', '1 sb chia seed', 'Air sejuk secukupnya', 'Strawberi / blueberi'], [
   'Campur semua bahan dan tambah buah kesukaan.', 'Isi ke dalam acuan aiskrim.', 'Sejukkan dalam freezer. Siap dihidang!'], ''),
 ('pudding-parfait-2', 'Pudding Parfait', 'SEJUK', '', [
   '100ml air panas', '20ml air suhu bilik', '3 scoop F1 (sebarang perisa)', '1 scoop Formula 3 Protein', '1 scoop Mixed Fibres'], [
   'Kisar perlahan 1 minit, masukkan bahan satu persatu: F3, Fibre, kemudian F1.', 'Tuang ke dalam bekas.',
   'Sejukkan dalam freezer 1 jam.', 'Pindahkan ke peti sejuk bawah 2 jam. Siap dihidang.'], ''),
 ('brownies-keledek', 'Brownies Keledek Sihat', 'BAKAR', '', [
   '1 cawan keledek (direbus & dilenyek)', '½ cawan peanut butter (smooth)', '2 sb madu', '¼ cawan serbuk koko',
   '2 sudu F1 Smooth Chocolate', '½ cawan chip dark chocolate (pilihan)', 'Kekacang / badam hiris (pilihan)'], [
   'Panaskan oven 180°C. Lapik loyang dengan baking paper.', 'Kacau peanut butter dan madu, masukkan keledek dan adunkan.',
   'Campurkan F1 dan serbuk koko, kacau hingga sebati.', 'Tabur chip coklat atau kekacang, bakar 25 minit.',
   'Sejukkan sebelum potong dan hidang.'], ''),
 ('apple-bar', 'Nutty Apple Chewy Bar', 'BAKAR', '', [
   '#Bahan A', '1 cawan badam (direndam)', '1 cawan rolled oats', '3 biji epal hijau besar (dipotong)',
   '#Bahan B', '3 sudu F1 Cafe Latte', '1 sudu F1 Smooth Chocolate', '1 sudu Formula 3 Protein', 'Sedikit bijan hitam'], [
   'Blend bahan A dengan food processor.', 'Bila hampir hancur, masukkan bahan B dan blend lagi.',
   'Ratakan dalam loyang, potong segi empat.', 'Bakar 180°C selama 20–30 minit.',
   'Hidang dengan sapuan peanut butter / dark choc spread dan tabur Mixed Fibres.'], ''),
 ('bombshell', 'Bombshell Bites', 'TANPA BAKAR', '', [
   '3 sudu F1 Cookie Crunch', '1 sudu Mixed Fibres', '2 sudu oats', '2 sudu extra virgin coconut oil', '½ biji pisang (berangan paling sedap)'], [
   'Ayak F1 untuk asingkan ketulan cookies.', 'Lenyek pisang dan gaul.',
   'Masukkan coconut oil, Fibre dan oats. Gaul sebati.', 'Bentukkan ikut suka (boleh cucuk lidi).',
   'Golekkan pada ketulan cookies tadi sebagai topping.', 'Sejukkan dalam freezer / chiller.'], ''),
 ('cornflakes', 'Corn Flakes Protein Ball', 'TANPA BAKAR', '', [
   '80g unsalted butter', '120g peanut butter', '3 sb madu / maple syrup', '100g corn flakes',
   '3 scoop F1 Vanilla / Cookie Crunch', '2 scoop Formula 3 Protein', 'Secubit garam himalaya', 'Dark cooking chocolate & corn flakes untuk topping'], [
   'Cairkan butter atas api kecil, kemudian padamkan api.', 'Masukkan peanut butter, madu dan garam. Kacau sebati.',
   'Masukkan F1, F3 dan corn flakes hancur. Gaul rata.', 'Scoop adunan ke atas dulang, sejukkan dalam freezer 15 minit.',
   'Cairkan dark chocolate (double boil), salut bebola.', 'Golek atas corn flakes hancur, letak dalam paper cup.',
   'Sejukkan dalam freezer 1–2 jam. Simpan dalam bekas bertutup di peti sejuk.'], ''),
]
CAT = {'BAKAR': '#A0522D', 'SEJUK': '#3E8FB0', 'MICROWAVE': '#C8903A', 'MINUMAN': '#2E9C6A', 'MASAK': '#B5473A', 'TANPA BAKAR': '#8B5E9C'}

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,800;1,700;1,800&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
CSS = '''*{box-sizing:border-box;margin:0;padding:0}
:root{--cream:#FAF5EC;--cream2:#F1E6D3;--brown:#5B3A29;--brown2:#8B5E3C;--ink:#3A2A20;--gold:#C8903A;--fs:27px}
body{font-family:'Poppins',sans-serif;color:var(--ink)}
.poster{width:1080px;height:1440px;position:relative;overflow:hidden;background:var(--cream)}
.poster::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 95% 4%,rgba(200,144,58,.18),transparent 36%),radial-gradient(circle at 0% 100%,rgba(139,94,60,.12),transparent 40%)}
.poster>*{position:relative}
.top{position:absolute;top:34px;left:56px;right:56px;height:64px;display:flex;align-items:center;gap:16px;font-weight:600;font-size:20px;letter-spacing:3px;color:var(--brown2)}
.top img{height:64px}.top b{color:var(--brown)}.top .pg{margin-left:auto}
.hero{position:absolute;top:120px;left:56px;right:56px;height:520px;display:flex;gap:36px}
.ph{width:520px;height:520px;flex:none;border-radius:36px;overflow:hidden;box-shadow:0 22px 50px rgba(58,36,24,.22);background:#eee}
.ph img{width:100%;height:100%;object-fit:cover}
.side{flex:1;display:flex;flex-direction:column;justify-content:center}
.no{font-family:'Playfair Display',serif;font-weight:800;font-size:110px;line-height:.9;color:var(--gold)}
.cat{align-self:flex-start;margin-top:20px;color:#fff;font-weight:700;font-size:18px;letter-spacing:2px;padding:8px 18px;border-radius:30px}
h1{font-family:'Playfair Display',serif;font-weight:800;font-size:58px;line-height:1.06;color:var(--brown);margin-top:20px}
.meta{margin-top:20px;font-size:22px;font-weight:600;color:var(--brown2);border-left:5px solid var(--gold);padding-left:14px;line-height:1.35}
.body{position:absolute;top:676px;bottom:52px;left:56px;right:56px;display:flex;flex-direction:column;gap:22px;font-size:var(--fs)}
.card{background:#fff;border-radius:30px;padding:1em 1.4em;border:2px solid var(--cream2);box-shadow:0 10px 30px rgba(58,36,24,.07)}
.card.c2{background:var(--brown);color:var(--cream);border:none;flex:1}
.card.c1{flex:none}
.lbl{font-weight:800;font-size:.78em;letter-spacing:4px;color:var(--gold);margin-bottom:.45em}
.ing{display:grid;grid-template-columns:1fr 1fr;column-gap:1.2em}
.ing li{list-style:none;font-weight:500;line-height:1.3;padding:.22em 0 .22em 1.05em;position:relative}
.ing li::before{content:"";position:absolute;left:.1em;top:.68em;width:.45em;height:.45em;border-radius:50%;background:var(--gold)}
.ing .h,.stp .h{grid-column:1/-1;font-weight:800;color:var(--brown2);padding-left:0;margin-top:.3em;font-size:.85em;letter-spacing:2px;text-transform:uppercase}
.ing .h::before{display:none}
.stp{counter-reset:s}
.stp li{list-style:none;line-height:1.32;padding:.28em 0 .28em 2em;position:relative;font-weight:500}
.stp li:not(.h)::before{counter-increment:s;content:counter(s);position:absolute;left:0;top:.25em;width:1.45em;height:1.45em;border-radius:50%;background:var(--gold);color:#fff;font-weight:800;font-size:.9em;display:flex;align-items:center;justify-content:center}
.stp .h{color:#F2C98A;padding-left:0}
.cmp .hero{height:400px}.cmp .ph{width:400px;height:400px}.cmp .no{font-size:90px}.cmp h1{font-size:54px}.cmp .body{top:556px}
.ing.one{grid-template-columns:1fr}
.tip{margin-top:.5em;font-size:.85em;color:#F2C98A;font-weight:600}
'''
FIT = '''<script>document.fonts.ready.then(()=>{const b=document.querySelector('.body');if(!b)return;let f=30;
const over=()=>[...b.children].reduce((a,c)=>a+c.scrollHeight,0)+22*(b.children.length-1)>b.clientHeight||[...b.querySelectorAll('.card')].some(c=>c.scrollHeight>c.clientHeight+1);
const run=()=>{f=30;b.style.setProperty('--fs',f+'px');while(over()&&f>15){f-=.5;b.style.setProperty('--fs',f+'px')}};run();
if(f<26){document.querySelector('.poster').classList.add('cmp');run()}document.body.dataset.fs=f})</script>'''

def html(title, body, extra='', cls=''):
    return (f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>{title}</title>{FONTS}'
            f'<style>{CSS}{extra}</style></head><body><div class="poster {cls}">{body}</div>{FIT}</body></html>')

def li(x):
    return f'<li class="h">{x[1:]}</li>' if x.startswith('#') else f'<li>{x}</li>'

N = len(R)
for i, (img, name, cat, meta, ing, steps, tip) in enumerate(R, 1):
    body = (f'<div class="top"><img src="img/tpfm.png" alt="TPFM"><span><b>E-BOOK DESSERT</b> SIHAT</span><span class="pg">{i:02d} / {N}</span></div>'
            f'<div class="hero"><div class="ph"><img src="img/{img}.jpg" alt="{name}"></div><div class="side">'
            f'<div class="no">{i:02d}</div><span class="cat" style="background:{CAT[cat]}">{cat}</span><h1>{name}</h1>'
            + (f'<div class="meta">{meta}</div>' if meta else '') + '</div></div>'
            f'<div class="body"><div class="card c1"><div class="lbl">BAHAN-BAHAN</div><ul class="ing{" one" if len(ing)<=4 else ""}">{"".join(map(li, ing))}</ul></div>'
            f'<div class="card c2"><div class="lbl">CARA PENYEDIAAN</div><ul class="stp">{"".join(map(li, steps))}</ul>'
            + (f'<div class="tip">{tip}</div>' if tip else '') + '</div></div>')
    open(f'd-{i:02d}.html', 'w').write(html(name, body))

# Cover
CV = ['brownies', 'pudding-protein', 'choc-muffin', 'almond-choc', 'protein-ball', 'fruit-cocktail', 'brownies-keledek', 'banana-muffin', 'cornflakes']
cov_css = '''.cv{background:linear-gradient(165deg,#3A2418 0%,#24150E 55%,#160C07 100%)}.cv::before{background:radial-gradient(circle at 90% 8%,rgba(200,144,58,.28),transparent 40%),radial-gradient(circle at 5% 95%,rgba(200,144,58,.15),transparent 40%)}
.grid{position:absolute;top:56px;left:56px;right:56px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.grid img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:26px;box-shadow:0 14px 30px rgba(0,0,0,.35)}
.ct{position:absolute;left:56px;right:56px;top:1036px;text-align:center}
.ct .k{font-weight:700;font-size:28px;letter-spacing:10px;color:var(--gold)}
.ct h2{font-family:'Playfair Display',serif;font-weight:800;font-size:112px;line-height:1;color:var(--cream);margin-top:10px}
.ct h2 em{color:var(--gold)}
.ct p{margin-top:22px;color:#E9DCC6;font-size:27px}
.lg{position:absolute;bottom:26px;left:0;right:0;display:flex;justify-content:center}.lg img{width:112px;height:112px;object-fit:contain;background:#FAF5EC;border-radius:50%;padding:10px}'''
body = ('<div class="grid">' + ''.join(f'<img src="img/{x}.jpg" alt="">' for x in CV) + '</div>'
        '<div class="ct"><div class="k">E-BOOK · TPFM</div><h2>Dessert <em>Sihat</em></h2>'
        f'<p>{N} resipi pencuci mulut berprotein guna produk Herbalife</p></div>'
        '<div class="lg"><img src="img/tpfm.png" alt="TPFM"></div>')
open('p-00.html', 'w').write(html('E-book Dessert Sihat', body, cov_css, 'cv'))

# Senarai
idx_css = '''.ih{position:absolute;top:60px;left:56px;right:56px;text-align:center}
.ih .k{font-weight:700;font-size:22px;letter-spacing:6px;color:var(--gold)}
.ih h2{font-family:'Playfair Display',serif;font-weight:800;font-size:76px;color:var(--brown);margin-top:4px}
.ix{position:absolute;top:230px;bottom:150px;left:56px;right:56px;display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(11,1fr);gap:12px 18px}
.it{background:#fff;border:2px solid var(--cream2);border-radius:20px;display:flex;align-items:center;gap:14px;padding:6px 14px 6px 8px;font-size:23px;font-weight:600;color:var(--brown)}
.it img{width:68px;height:68px;border-radius:14px;object-fit:cover;flex:none}
.it b{color:var(--gold);font-weight:800;width:34px;flex:none}
.leg{position:absolute;bottom:56px;left:56px;right:56px;display:flex;flex-wrap:wrap;justify-content:center;gap:10px}
.leg span{color:#fff;font-weight:700;font-size:17px;letter-spacing:1px;padding:7px 16px;border-radius:30px}'''
items = ''.join(f'<div class="it"><img src="img/{r[0]}.jpg" alt=""><b>{i:02d}</b>{r[1]}</div>' for i, r in enumerate(R, 1))
leg = ''.join(f'<span style="background:{c}">{k}</span>' for k, c in CAT.items())
body = (f'<div class="ih"><div class="k">E-BOOK DESSERT SIHAT</div><h2>Senarai Resipi</h2></div><div class="ix">{items}</div><div class="leg">{leg}</div>')
open('p-01.html', 'w').write(html('Senarai Resipi', body, idx_css))
print('ok', N)
