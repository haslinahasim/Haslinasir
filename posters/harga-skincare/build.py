# Senarai harga Skincare Herbalife (19 Mei 2026), 2 halaman 1080x1920, dengan gambar produk.
# Harga diambil dari data/senarai-harga-pengedar-19-mei-2026.pdf (SKIN Facial Care + Herbal Aloe).

# (imgs, nama, keterangan, VP, (retail, 25, 35, 42, 50))
P1 = [
    (['0765'], 'Soothing Aloe Cleanser', '150ml · kulit normal–kering', '16.75', ('128.37', '99.02', '87.28', '79.06', '69.66')),
    (['0766'], 'Polishing Citrus Cleanser', '150ml · kulit normal–berminyak', '16.75', ('128.37', '99.02', '87.28', '79.06', '69.66')),
    (['0767'], 'Energizing Herbal Toner', '50ml', '12.70', ('100.69', '77.67', '68.46', '62.01', '54.64')),
    (['0891'], 'Energizing Herbal Toner', '150ml', '32.30', ('256.95', '198.20', '174.70', '158.25', '139.44')),
    (['0768'], 'Line Minimizing Serum', '30ml', '37.70', ('298.32', '230.11', '202.83', '183.73', '161.90')),
    (['0769'], 'Daily Glow Moisturizer', '30ml', '28.40', ('224.60', '173.24', '152.70', '138.32', '121.89')),
    (['0899'], 'Protective Moisturizer SPF30', '30ml · PA+++', '28.40', ('224.60', '173.24', '152.70', '138.32', '121.89')),
    (['0774'], 'Replenishing Night Cream', '30ml', '28.40', ('224.60', '173.24', '152.70', '138.32', '121.89')),
]
P2 = [
    (['0770'], 'Firming Eye Gel', '15ml', '26.35', ('208.48', '160.81', '141.74', '128.39', '113.14')),
    (['0771'], 'Hydrating Eye Cream', '15ml', '26.35', ('208.48', '160.81', '141.74', '128.39', '113.14')),
    (['0773'], 'Purifying Mint Clay Mask', '120ml', '14.20', ('112.66', '86.90', '76.60', '69.38', '61.14')),
    (['111K'], 'Vitamin Facial Mask', '5 keping sekotak', '9.50', ('80.71', '62.94', '55.83', '50.86', '45.17')),
    (['1492'], 'Basic Program SKIN', 'Set · kulit normal–kering', '86.25', ('678.26', '523.17', '461.14', '417.72', '368.09')),
    (['1496'], 'Basic Program SKIN', 'Set · kulit normal–berminyak', '86.25', ('678.26', '523.17', '461.14', '417.72', '368.09')),
    (['2562', '2564', '2565'], 'Herbal Aloe Body &amp; Hair', 'Harga seunit · Body Wash, Soothing Gel, Body Cream, Shampoo, Conditioner', '8.30', ('53.03', '40.90', '36.05', '32.66', '28.78')),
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
.pics{display:flex;align-items:flex-end;justify-content:center;width:100px;flex:none}.pics img{height:148px;max-width:100px;object-fit:contain}.pics.g{width:120px}.pics.g img{height:140px;max-width:44px;margin:0 -2px}.sub{font-size:16px;font-weight:700;color:#7a6a6a;margin-top:3px;line-height:1.25}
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


def row(imgs, name, sub, vp, prices):
    pics = ''.join(f'<img src="img/{i}.{"jpg" if i == "2562" else "png"}" alt="">' for i in imgs)
    wide = len(imgs) > 1
    left = (f'<div class="p"><div class="pics{" g" if wide else ""}">{pics}</div><div><div class="nm">{name}</div>'
            f'<div class="sub">{sub}</div><span class="vp">{vp} VP</span></div></div>')
    cells = ''.join(f'<div class="c {cls}">{v}</div>' for cls, v in zip(['ret', 'd25', 'd35', 'd42', 'd50'], prices))
    return f'<div class="r" style="flex:{1.5 if wide else 1}">{left}{cells}</div>'


def page(rows, n):
    hd = '<div class="hd">' + ''.join(f'<div style="background:{c}">{t}</div>' for c, t in zip(['#1b1b1d'] + HCOL, ['PRODUK', 'RETAIL', '25%', '35%', '42%', '50%'])) + '</div>'
    return (HEAD + f'<style>{CSS}</style></head><body><div class="poster">'
            '<img class="lw" src="img/logo-wdt.jpg" alt="WDT"><img class="lh" src="img/logo-hl.jpg" alt="Herbalife">'
            '<div class="t1">SENARAI HARGA <em>SKINCARE</em></div>'
            f'<div class="pill">TERKINI · 19 MEI 2026 · {n}/2</div>'
            f'<div class="tbl">{hd}' + ''.join(row(*r) for r in rows) + '</div>'
            '<div class="ft">Harga dalam RM · Harga belian bersih pengedar · Tidak termasuk caj penghantaran</div>'
            '</div></body></html>')


for n, rows in ((1, P1), (2, P2)):
    open(f'harga-{n}.html', 'w').write(page(rows, n))
print('ok')
