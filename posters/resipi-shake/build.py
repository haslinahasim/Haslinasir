# Koleksi Resipi Shake Herbalife: ebook 1080x1350 per page, cream & brown.
# Outputs page-00.html (cover), page-01.html (senarai), r-01..r-24.html (one recipe per page).
F1 = {'4468': 'Smooth Chocolate', '4465': 'Cafe Latte', '4467': 'Cookie Crunch',
      '4466': 'Vanilla Cream', '4462': 'Banana Cream', '4470': 'Summer Berries'}
EXTRA = {'0242': 'Formula 3 Protein', '2864': 'Mixed Fibres'}

# (img, name, group, [ingredients], [skus shown], ice ml)
R = [
 ('choco-milky', 'Choco Milky Shake', 'COKLAT',
  ['100ml almond milk', '250–300ml air biasa', '2 sudu F1 Cookie Crunch', '1 sudu F1 Smooth Chocolate', '1 sudu oat'], ['4467', '4468'], 200),
 ('choco-banana', 'Choco Banana Shake', 'COKLAT',
  ['350ml air kosong', '2 sudu F1 Cookie Crunch', '2 sudu F1 Smooth Chocolate', '1 sudu Formula 3 Protein', '1 biji pisang'], ['4467', '4468', '0242'], 50),
 ('malaysia-choco', 'Malaysia Choco Shake', 'COKLAT',
  ['250ml air kosong', '3 sudu F1 Smooth Chocolate', '1 sudu Formula 3 Protein', '1 hiris tembikai merah tanpa biji'], ['4468', '0242'], 100),
 ('asia-choco', 'Asia Choco Shake', 'COKLAT',
  ['250ml air kosong', '3 sudu F1 Smooth Chocolate', '1 sudu Formula 3 Protein', '½ biji avocado'], ['4468', '0242'], 200),
 ('chococino-honeydew', 'ChocoLatte Honeydew Shake', 'LATTE',
  ['250ml air kosong', '2 sudu F1 Smooth Chocolate', '1 sudu F1 Cafe Latte', '1 sudu Formula 3 Protein', '1 potong honeydew masak'], ['4468', '4465', '0242'], 200),
 ('coocapp', 'Cookies Latte Western Shake', 'LATTE',
  ['100ml Vsoy multigrain', '200–250ml air biasa', '2 sudu F1 Cafe Latte', '1 sudu F1 Cookie Crunch', '1 sudu oat', '1 sudu kecil peanut butter'], ['4465', '4467'], 50),
 ('choco-banana-chia', 'Choco Banana Chia Shake', 'COKLAT',
  ['250ml air kosong', '3 sudu F1 Smooth Chocolate', '1 sudu Formula 3 Protein', '1 biji pisang', '1 sudu kecil chia seed'], ['4468', '0242'], 200),
 ('mocha-kaw', 'Mocha Kaw Shake', 'LATTE',
  ['300ml air kosong', '2 sudu F1 Cafe Latte', '2 sudu F1 Smooth Chocolate', '1 sudu Formula 3 Protein'], ['4465', '4468', '0242'], 200),
 ('natural-banana', 'Natural Banana Milky Shake', 'COOKIE',
  ['100ml Vsoy multigrain', '200–250ml air biasa', '2 sudu F1 Cookie Crunch', '1 sudu F1 Vanilla Cream', '1 biji pisang'], ['4467', '4466'], 200),
 ('milky-cookies', 'Milky Cookies Lovers Shake', 'COOKIE',
  ['100ml Vsoy multigrain', '200–250ml air biasa', '3 sudu F1 Cookie Crunch', '2 sudu multigrain oat'], ['4467'], 50),
 ('al-sunnah', 'Al-Sunnah Shake', 'COOKIE',
  ['250ml air kosong', '3 sudu F1 Cookie Crunch', '1 sudu Formula 3 Protein', '2 biji kurma', '1 biji buah tin', '1 biji pisang emas'], ['4467', '0242'], 150),
 ('sweet-cookies', 'Sweet Cookies Shake', 'COOKIE',
  ['250ml air kosong / sejuk', '2 sudu F1 Cookie Crunch', '2 sudu Formula 3 Protein', '2 biji kurma'], ['4467', '0242'], 150),
 ('sour-vanila', 'Sour Vanila Shake', 'VANILLA',
  ['250ml air kosong', '3 sudu F1 Vanilla Cream', '1 sudu Formula 3 Protein', '1 potong epal hijau', '5 biji strawberi'], ['4466', '0242'], 200),
 ('vanila-apple', 'Vanila Apple Shake', 'VANILLA',
  ['250ml air kosong', '3 sudu F1 Vanilla Cream', '1 sudu Formula 3 Protein', '½ biji epal hijau'], ['4466', '0242'], 200),
 ('vanila-berry-sour', 'Vanila Berry Sour Shake', 'VANILLA',
  ['350ml air kosong', '3 sudu F1 Vanilla Cream', '1 sudu Mixed Fibres', '2 sudu oat', '5 biji strawberi', '5 biji blueberi'], ['4466', '2864'], 100),
 ('fruit-taste', 'Fruit Taste Shake', 'VANILLA',
  ['250ml air kosong', '2 sudu F1 Smooth Chocolate', '1 sudu F1 Vanilla Cream', '1 sudu Formula 3 Protein', '3 biji strawberi', '5 biji blueberi', '1 biji pisang'], ['4468', '4466', '0242'], 200),
 ('pineberry', 'Banana PineBerry Shake', 'BANANA',
  ['250ml air kosong', '3 sudu F1 Banana Cream', '1 sudu Formula 3 Protein', '1 hiris nanas', '10 biji blueberi'], ['4462', '0242'], 100),
 ('fruit-passion', 'Fruit Passion Shake', 'BANANA',
  ['300ml air kosong', '2 sudu F1 Banana Cream', '1 sudu F1 Summer Berries', '1 hiris nanas atau 50ml jus nanas'], ['4462', '4470'], 100),
 ('banana-pineapple', 'Banana Pineapple Shake', 'BANANA',
  ['250ml air kosong', '3 sudu F1 Banana Cream', '1 sudu Formula 3 Protein', '1 hiris nanas'], ['4462', '0242'], 200),
 ('mango-banana', 'Mango Banana Shake', 'BANANA',
  ['250ml air kosong', '3 sudu F1 Banana Cream', '1 sudu Formula 3 Protein', '½ biji mangga masak'], ['4462', '0242'], 200),
 ('berry-lovers', 'Berry Lovers Shake', 'BERRY',
  ['350ml air sejuk', '3 sudu F1 Summer Berries', '1 sudu Formula 3 Protein', '1 sudu Mixed Fibres', '2 sudu oat'], ['4470', '0242', '2864'], 100),
 ('very-berry', 'Very Berry Shake', 'BERRY',
  ['250ml air kosong', '3 sudu F1 Summer Berries', '1 sudu Formula 3 Protein', '2 biji strawberi', '7 biji blueberi'], ['4470', '0242'], 200),
 ('berry-lassi', 'Berry Lassi Shake', 'BERRY',
  ['100ml almond milk', '250–300ml air biasa', '3 sudu F1 Summer Berries', '2 sudu NW Formula'], ['4470'], 150),
 ('dragon-berry', 'Dragon Fruit Berry Shake', 'BERRY',
  ['250ml air kosong', '3 sudu F1 Summer Berries', '1 sudu Formula 3 Protein', '½ biji buah naga merah'], ['4470', '0242'], 200),
]
GCOL = {'COKLAT': '#6B3E26', 'LATTE': '#A0673C', 'COOKIE': '#4A3428', 'VANILLA': '#C9A15A',
        'BANANA': '#D9A92E', 'BERRY': '#B8436B'}
GNAME = {'COKLAT': 'Smooth Chocolate', 'LATTE': 'Cafe Latte', 'COOKIE': 'Cookie Crunch',
         'VANILLA': 'Vanilla Cream', 'BANANA': 'Banana Cream', 'BERRY': 'Summer Berries'}

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,800;1,700&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
CSS = '''*{box-sizing:border-box;margin:0;padding:0}
:root{--cream:#FAF5EC;--cream2:#F1E6D3;--brown:#5B3A29;--brown2:#8B5E3C;--ink:#3A2A20;--gold:#C8903A}
body{font-family:'Poppins',sans-serif;color:var(--ink)}
.poster{width:1080px;height:1350px;position:relative;overflow:hidden;background:var(--cream)}
.poster::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 92% 6%,rgba(200,144,58,.16),transparent 38%),radial-gradient(circle at 0% 100%,rgba(139,94,60,.12),transparent 40%)}
.poster>*{position:relative}
.top{position:absolute;top:44px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:20px;letter-spacing:3px;color:var(--brown2)}
.top b{color:var(--brown)}
.ph{position:absolute;top:104px;left:60px;width:600px;height:600px;border-radius:36px;overflow:hidden;box-shadow:0 22px 50px rgba(58,36,24,.22)}
.ph img{width:100%;height:100%;object-fit:cover}
.ph .hi{position:absolute;bottom:16px;left:18px;background:rgba(0,0,0,.35);color:#fff;font-size:15px;padding:4px 12px;border-radius:20px}
.side{position:absolute;top:104px;left:696px;width:324px;height:600px;display:flex;flex-direction:column}
.no{font-family:'Playfair Display',serif;font-weight:800;font-size:120px;line-height:.9;color:var(--gold)}
.grp{display:inline-block;align-self:flex-start;margin-top:18px;color:#fff;font-weight:700;font-size:17px;letter-spacing:2px;padding:7px 16px;border-radius:30px}
h1{font-family:'Playfair Display',serif;font-weight:800;font-size:50px;line-height:1.08;color:var(--brown);margin-top:18px}
.prods{margin-top:auto;display:flex;gap:10px;align-items:flex-end}
.prods div{flex:1;text-align:center;font-size:14px;font-weight:600;line-height:1.2;color:var(--brown2)}
.prods img{height:var(--ph,170px);max-width:100%;object-fit:contain;display:block;margin:0 auto 6px;filter:drop-shadow(0 8px 10px rgba(0,0,0,.18))}
.card{position:absolute;top:740px;bottom:210px;left:60px;right:60px;display:flex;flex-direction:column;background:#fff;border-radius:30px;padding:32px 44px 30px;box-shadow:0 10px 30px rgba(58,36,24,.08);border:2px solid var(--cream2)}
.lbl{font-weight:800;font-size:22px;letter-spacing:4px;color:var(--gold);margin-bottom:14px}
.ing{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(var(--n),auto);align-content:space-evenly;column-gap:24px}
.ing li{list-style:none;font-size:26px;white-space:nowrap;font-weight:500;line-height:1.3;padding:7px 0 7px 32px;position:relative}
.ing li::before{content:"";position:absolute;left:4px;top:19px;width:13px;height:13px;border-radius:50%;background:var(--gold)}
.ing li b{font-weight:700;color:var(--brown)}
.steps{position:absolute;left:60px;right:60px;bottom:60px;height:122px;display:flex;gap:18px}
.st{flex:1;background:var(--brown);color:var(--cream);border-radius:24px;padding:20px 22px;display:flex;gap:14px;align-items:center}
.st i{font-style:normal;flex:none;width:48px;height:48px;border-radius:50%;background:var(--gold);color:#fff;font-weight:800;font-size:24px;display:flex;align-items:center;justify-content:center}
.st span{font-size:23px;font-weight:600;line-height:1.25}
.foot{position:absolute;bottom:34px;left:0;right:0;text-align:center;font-size:17px;color:var(--brown2);letter-spacing:1px}
'''

def html(title, body, extra=''):
    return (f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>{title}</title>{FONTS}'
            f'<style>{CSS}{extra}</style></head><body><div class="poster">{body}</div></body></html>')

def bold_qty(s):
    import re
    m = re.match(r'^([\d½–]+\s?(?:ml|sudu kecil|sudu|biji|hiris|potong)?)(.*)$', s)
    return f'<b>{m.group(1)}</b>{m.group(2)}' if m else s

def prod(sku):
    nm = F1.get(sku) or EXTRA[sku]
    lab = ('F1 ' + nm) if sku in F1 else nm
    return f'<div><img src="img/{sku}.png" alt="{lab}">{lab}</div>'

for i, (img, name, g, ing, skus, ice) in enumerate(R, 1):
    lis = ''.join(f'<li>{bold_qty(x)}</li>' for x in ing)
    body = (f'<div class="top"><span><b>KOLEKSI RESIPI</b> SHAKE HERBALIFE</span><span>{i:02d} / 24</span></div>'
            f'<div class="ph"><img src="img/{img}.jpg" alt="{name}"><span class="hi">Gambar hiasan</span></div>'
            f'<div class="side"><div class="no">{i:02d}</div><span class="grp" style="background:{GCOL[g]}">{GNAME[g].upper()}</span>'
            f'<h1>{name}</h1><div class="prods" style="--ph:{220 if len(skus)<3 else 165}px">{"".join(prod(s) for s in skus)}</div></div>'
            f'<div class="card"><div class="lbl">BAHAN-BAHAN</div><ul class="ing" style="--n:{(len(ing)+1)//2}">{lis}</ul></div>'
            f'<div class="steps"><div class="st"><i>1</i><span>Masukkan semua bahan ke dalam blender</span></div>'
            f'<div class="st"><i>2</i><span>Blend selama 2 minit</span></div>'
            f'<div class="st"><i>3</i><span>Tambah ais {ice}ml, blend 1 minit</span></div></div>'
            '')
    open(f'r-{i:02d}.html', 'w').write(html(name, body))

# Cover
COVER_IMGS = ['choco-milky', 'very-berry', 'mango-banana', 'mocha-kaw', 'vanila-apple', 'dragon-berry']
cov_css = '''.cv{background:linear-gradient(165deg,#3A2418 0%,#24150E 55%,#160C07 100%)}.cv::before{background:radial-gradient(circle at 90% 8%,rgba(200,144,58,.25),transparent 40%),radial-gradient(circle at 5% 95%,rgba(184,67,107,.18),transparent 40%)}
.grid{position:absolute;top:70px;left:60px;right:60px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.grid img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:26px;box-shadow:0 14px 30px rgba(0,0,0,.35)}
.grid img:nth-child(2),.grid img:nth-child(5){transform:translateY(40px)}
.ct{position:absolute;left:60px;right:60px;top:780px;text-align:center}
.ct .k{font-weight:700;font-size:26px;letter-spacing:8px;color:var(--gold)}
.ct h2{font-family:'Playfair Display',serif;font-weight:800;font-size:104px;line-height:1;color:var(--cream);margin-top:14px}
.ct h2 em{color:var(--gold)}
.ct .wow{display:inline-block;margin-top:26px;background:var(--gold);color:#24150E;font-weight:800;font-size:34px;letter-spacing:3px;padding:12px 40px;border-radius:60px}
.ct p{margin-top:26px;color:#E9DCC6;font-size:24px}
.cvf{position:absolute;bottom:34px;left:0;right:0;text-align:center;color:#a8907a;font-size:17px;letter-spacing:1px}'''
body = ('<div class="grid">' + ''.join(f'<img src="img/{x}.jpg" alt="">' for x in COVER_IMGS) + '</div>'
        '<div class="ct"><div class="k">KOLEKSI RESIPI</div><h2>Shake <em>Herbalife</em></h2>'
        '<span class="wow">YANG WOW!</span><p>24 resipi mudah · 6 perisa Formula 1 · siap dalam 3 minit</p></div>'
        '<div class="cvf">Gambar hiasan</div>')
open('page-00.html', 'w').write(html('Koleksi Resipi Shake Herbalife', body, cov_css).replace('class="poster"', 'class="poster cv"'))

# Senarai resipi (index)
idx_css = '''.ih{position:absolute;top:70px;left:60px;right:60px;text-align:center}
.ih .k{font-weight:700;font-size:22px;letter-spacing:6px;color:var(--gold)}
.ih h2{font-family:'Playfair Display',serif;font-weight:800;font-size:70px;color:var(--brown);margin-top:6px}
.ix{position:absolute;top:210px;bottom:220px;left:60px;right:60px;display:flex;flex-direction:column;gap:14px}
.gp{flex:1;background:#fff;border:2px solid var(--cream2);border-radius:24px;padding:10px 26px;display:flex;gap:22px;align-items:center}.gp>div{flex:1}
.gp>img{height:118px;width:70px;object-fit:contain;flex:none;align-self:center;filter:drop-shadow(0 6px 8px rgba(0,0,0,.15))}
.gp h3{font-size:20px;font-weight:800;letter-spacing:2px;margin-bottom:6px}
.gp ul{display:grid;grid-template-columns:1fr 1fr;column-gap:20px}.gp li{list-style:none;font-size:21px;font-weight:500;line-height:1.45;white-space:nowrap}
.gp li b{display:inline-block;width:40px;color:var(--gold);font-weight:800}
.note{position:absolute;bottom:90px;left:60px;right:60px;background:var(--brown);color:var(--cream);border-radius:24px;padding:22px 30px;font-size:22px;line-height:1.5}
.note b{color:#F2C98A}'''
order = ['COKLAT', 'LATTE', 'COOKIE', 'VANILLA', 'BANANA', 'BERRY']
GSKU = {'COKLAT': '4468', 'LATTE': '4465', 'COOKIE': '4467', 'VANILLA': '4466', 'BANANA': '4462', 'BERRY': '4470'}
gps = ''
for g in order:
    items = ''.join(f'<li><b>{i:02d}</b>{r[1]}</li>' for i, r in enumerate(R, 1) if r[2] == g)
    gps += (f'<div class="gp"><img src="img/{GSKU[g]}.png" alt=""><div><h3 style="color:{GCOL[g]}">{GNAME[g].upper()}</h3>'
            f'<ul>{items}</ul></div></div>')
body = ('<div class="ih"><div class="k">KOLEKSI RESIPI SHAKE HERBALIFE</div><h2>Senarai Resipi</h2></div>'
        f'<div class="ix">{gps}</div>'
        '<div class="note"><b>Nota perisa:</b> Tropical Fruit kini <b>Banana Cream</b> · Strawberry kini <b>Summer Berries</b> · '
        'Cappuccino guna <b>Cafe Latte</b> · Cookies &amp; Cream kini <b>Cookie Crunch</b>.</div>'
        '<div class="foot">Gambar hiasan</div>')
open('page-01.html', 'w').write(html('Senarai Resipi', body, idx_css))
print('ok')
