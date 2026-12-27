# Senarai harga Herbalife (19 Mei 2026), 2 halaman 1080x1350, dengan gambar produk.
# Harga diambil dari data/senarai-harga-pengedar-19-mei-2026.pdf.

# (img, nama, VP, retail, 25, 35, 42, 50); a row with a list of sizes = several price lines
P1 = [
    ('4467', 'Formula 1 Nutrition', '23.95', [('212.03', '163.55', '144.16', '130.58', '115.07')]),
    ('0006', 'Herbal Aloe Concentrate', '24.95', [('228.15', '175.98', '155.12', '140.51', '123.81')]),
    ('0106', 'Teamix 50g', '19.95', [('177.25', '136.72', '120.51', '109.16', '96.19')]),
    ('0106', 'Teamix 100g', '34.95', [('307.14', '236.91', '208.82', '189.16', '166.68')]),
    ('0242', 'F3 Whey Protein', '17.95', [('174.41', '136.18', '120.89', '110.19', '97.95')]),
    ('0077', 'TC Formula', '32.95', [('271.95', '209.77', '184.89', '167.48', '147.58')]),
    ('2864', 'Mixed Fibre Inulin', '22.95', [('203.00', '156.58', '138.02', '125.02', '110.17')]),
    ('3150', 'NW Formula', '48.75', [('421.62', '325.22', '286.66', '259.66', '228.81')]),
    ('0065', 'Omega 3 Fish Oil', '25.75', [('209.19', '161.36', '142.22', '128.83', '113.52')]),
    ('3115', 'Multivitamin &amp; Minerals', '19.95', [('144.80', '111.69', '98.45', '89.18', '78.58')]),
    ('0020', 'Calcium Plus', '10.25', [('88.32', '68.12', '60.05', '54.39', '47.93')]),
    ('218K', 'TurmeriX', '22.30', [('196.99', '151.95', '133.93', '121.32', '106.90')]),
]
P2 = [
    ('0104', 'Celactivo', '20.50', [('166.30', '128.27', '113.06', '102.42', '90.25')]),
    ('0032', 'Garlic Plus', '12.95', [('107.59', '82.99', '73.15', '66.26', '58.39')]),
    ('072K', 'F1 Select', '30.65', [('293.96', '226.74', '199.86', '181.04', '159.53')]),
    ('0102', 'Guarana Powder Plus', '14.75', [('130.40', '100.58', '88.66', '80.31', '70.77')]),
    ('0056', 'Collagen Plus Powder', '43.55', [('372.04', '286.97', '252.95', '229.13', '201.90')]),
    ('145K', 'ImmuLift', '9.50', [('82.64', '63.74', '56.19', '50.90', '44.85')]),
    ('1521', 'H24 Formula 1 Sport', '28.00', [('243.97', '188.19', '165.87', '150.26', '132.40')]),
    ('1463', 'H24 CR7 Drive', '24.90', [('212.64', '167.19', '149.01', '136.28', '121.73')]),
    ('1459', 'H24 RS PRO', '68.45', [('640.95', '504.72', '450.23', '412.08', '368.49')]),
    ('012K', 'HPP Coffee Latte', '30.55', [('249.24', '192.25', '169.46', '153.50', '135.26')]),
    ('2562', 'Herbal Aloe Soothing Gel', '8.30', [('53.03', '40.90', '36.05', '32.66', '28.78')]),
]

CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:'Montserrat',Arial,sans-serif}
.poster{width:1080px;height:1920px;position:relative;overflow:hidden;
background:linear-gradient(rgba(8,2,3,.55),rgba(8,2,3,.55)),#000 url(img/bg.jpg) center/cover no-repeat}
.lw{position:absolute;left:40px;top:40px;height:70px;mix-blend-mode:screen}
.lh{position:absolute;right:40px;top:58px;height:38px;mix-blend-mode:screen}
.t1{position:absolute;left:0;right:0;top:130px;text-align:center;font-family:'Anton',Impact,sans-serif;font-size:92px;line-height:1;color:#fff;letter-spacing:1px}
.t1 em{font-style:normal;color:#F5C242}
.pill{position:absolute;left:50%;transform:translateX(-50%);top:240px;background:linear-gradient(180deg,#FFD567,#E8AE2E);color:#2a1300;
font-weight:800;font-size:25px;letter-spacing:3px;padding:7px 24px;border-radius:30px;white-space:nowrap}
.tbl{position:absolute;left:28px;right:28px;top:316px;bottom:78px;background:#fff;border-radius:22px;overflow:hidden;display:flex;flex-direction:column;
box-shadow:0 18px 40px rgba(0,0,0,.55)}
.hd,.r{display:grid;grid-template-columns:356px repeat(5,1fr);align-items:center}
.hd{height:74px;color:#fff;font-weight:900;font-size:28px;text-align:center}
.hd div{height:100%;display:flex;align-items:center;justify-content:center}
.r{flex:1 1 0;min-height:0;border-top:1px solid #eee;color:#1b1b1d}
.r:nth-child(even){background:#fbf6f0}
.p{display:flex;align-items:center;gap:12px;padding-left:14px;height:100%}
.p img{height:128px;width:104px;object-fit:contain;flex:none}
.nm{font-weight:900;font-size:25px;line-height:1.15}
.vp{display:inline-block;margin-top:5px;background:#C8161D;color:#fff;font-weight:800;font-size:17px;padding:3px 10px;border-radius:12px}
.c{text-align:center;font-weight:900;font-size:29px;letter-spacing:-.3px;font-variant-numeric:tabular-nums;height:100%;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:6px}
.c.ret{color:#6a2ca0;font-weight:900}
.c.ret{background:rgba(124,58,183,.09)}.c.d25{background:rgba(30,111,217,.09);color:#1553a6}.c.d35{background:rgba(30,158,90,.10);color:#13703f}.c.d42{background:rgba(232,130,30,.13);color:#9a4a00}.c.d50{background:rgba(200,22,29,.11);color:#a50f15}
.sz{font-size:15px;font-weight:800;color:#C8161D;background:#fde7e7;padding:2px 8px;border-radius:10px;white-space:nowrap}
.ft{position:absolute;left:0;right:0;bottom:28px;text-align:center;color:#e6dcdc;font-size:20px;font-weight:600}
'''
HEAD = ('<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>Senarai Harga Herbalife</title>'
        '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Montserrat:wght@600;700;800;900&display=swap" rel="stylesheet">')
HCOL = ['#7C3AB7', '#1E6FD9', '#1E9E5A', '#E8821E', '#C8161D']


def row(img, name, vp, prices):
    multi = len(prices) > 1
    left = (f'<div class="p"><img src="img/{img}.{"jpg" if img == "2562" else "png"}" alt="{name}"><div><div class="nm">{name}</div>'
            + (f'<span class="vp">{vp} VP</span>' if vp else '') + '</div></div>')
    cells = ''
    for i, cls in enumerate(['ret', 'd25', 'd35', 'd42', 'd50']):
        inner = ''
        for pr in prices:
            vals = pr[1:] if multi else pr
            inner += (f'<div style="display:flex;flex-direction:column;align-items:center;line-height:1.05">'
                      + (f'<span class="sz">{pr[0]}</span>' if multi and i == 0 else ('<span class="sz" style="visibility:hidden">x</span>' if multi else ''))
                      + f'<span>{vals[i]}</span></div>')
        cells += f'<div class="c {cls}">{inner}</div>'
    return f'<div class="r" style="flex:{2 if multi else 1}">{left}{cells}</div>'


def page(rows, n):
    hd = '<div class="hd">' + ''.join(f'<div style="background:{c}">{t}</div>' for c, t in zip(['#1b1b1d'] + HCOL, ['PRODUK', 'RETAIL', '25%', '35%', '42%', '50%'])) + '</div>'
    return (HEAD + f'<style>{CSS}</style></head><body><div class="poster">'
            '<img class="lw" src="img/logo-wdt.jpg" alt="WDT"><img class="lh" src="img/logo-hl.jpg" alt="Herbalife">'
            '<div class="t1">SENARAI HARGA <em>HERBALIFE</em></div>'
            f'<div class="pill">TERKINI · 19 MEI 2026 · {n}/2</div>'
            f'<div class="tbl">{hd}' + ''.join(row(*r) for r in rows) + '</div>'
            '<div class="ft">Harga dalam RM · Harga belian bersih pengedar · Tidak termasuk caj penghantaran</div>'
            '</div></body></html>')


for n, rows in ((1, P1), (2, P2)):
    open(f'harga-{n}.html', 'w').write(page(rows, n))
print('ok')
