# "Pilih Set Turun Berat Anda" (TPFM) - 2 posters 1080x1920, green/gold.
# Total price only per set. Benefit lines follow product labels (no medical claims).
import os
OUT = os.path.dirname(os.path.abspath(__file__))
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800;900&family=Montserrat:wght@500;600;700;800;900&display=swap" rel="stylesheet">'
CSS = '''*{margin:0;padding:0;box-sizing:border-box}
.poster{width:1080px;height:1920px;position:relative;overflow:hidden;background:radial-gradient(ellipse 70% 40% at 85% 8%,rgba(227,196,106,.35),transparent 70%),radial-gradient(ellipse 60% 35% at 10% 95%,rgba(227,196,106,.22),transparent 70%),repeating-linear-gradient(135deg,rgba(255,255,255,.035) 0 2px,transparent 2px 26px),linear-gradient(160deg,#155C44 0%,#0F4A37 45%,#0A3628 100%);font-family:Montserrat,sans-serif;color:#13261D;display:flex;flex-direction:column;padding:40px 40px 30px}
.top{display:flex;justify-content:space-between;align-items:flex-start}
.pill{display:inline-block;border:3px solid #E3C46A;color:#E3C46A;font-weight:800;font-size:24px;letter-spacing:6px;padding:6px 22px;border-radius:40px}
.h1{font-family:'Playfair Display',serif;font-weight:900;color:#fff;font-size:60px;line-height:1.05;margin-top:12px;white-space:nowrap}.h1 em{font-style:normal;color:#E3C46A}
.su{background:#E3C46A;border-radius:22px;padding:14px 26px;text-align:center;margin-top:24px}
.su span{display:block;font-weight:800;font-size:22px;letter-spacing:4px;color:#0F4A37}.su b{display:block;font-weight:900;font-size:62px;color:#0F4A37;line-height:1}
.card{background:#fff;box-shadow:0 18px 40px rgba(0,0,0,.35),0 0 0 3px rgba(227,196,106,.55);border-radius:30px;padding:24px 32px 22px;margin-top:22px;position:relative;border-top:12px solid var(--c);flex:1;display:flex;flex-direction:column}
.hd{display:flex;justify-content:space-between;align-items:flex-start;gap:20px}
.nm{font-weight:900;font-size:56px;line-height:1;color:#0F4A37;text-transform:uppercase}
.tier{font-weight:800;font-size:24px;letter-spacing:4px;color:#0F4A37;margin-top:8px}
.kg{display:inline-block;background:#C8161D;color:#fff;font-weight:900;font-size:50px;padding:4px 22px;border-radius:14px;margin-top:8px;line-height:1.05}
.aud{font-weight:700;font-size:24px;color:#3d5148;margin-top:8px}
.pr{text-align:right;flex:none}.pr b{display:block;font-weight:900;font-size:76px;color:#0F2E22;line-height:1;letter-spacing:-1px}
.pr small{display:block;font-weight:700;font-size:22px;color:#4f6158;margin-top:8px;line-height:1.3}
.free{display:flex;gap:10px;justify-content:flex-end;margin-top:12px}.free div{background:#FFF7E2;border:2px solid #E3C46A;border-radius:14px;width:96px;padding:6px 4px 4px;text-align:center}.free img{height:58px;display:block;margin:0 auto}.free span{display:block;font-weight:800;font-size:15px;color:#0F4A37;margin-top:2px}.ft{font-weight:900;font-size:16px;letter-spacing:2px;color:#C8161D;text-align:right;margin-top:10px}
.pr .lbl{display:block;font-weight:800;font-size:20px;letter-spacing:3px;color:var(--c);margin-bottom:6px}
.prods{background:#F3F5F2;border-radius:24px;margin-top:16px;padding:14px 10px 10px;display:flex;justify-content:space-around;align-items:flex-end}
.pd{text-align:center;display:flex;flex-direction:column;align-items:center}
.pd img{filter:drop-shadow(0 10px 10px rgba(0,0,0,.18))}
.pd div{font-weight:800;font-size:24px;margin-top:6px;color:#13261D}
.plus{font-weight:900;font-size:46px;color:#1E6B4A;align-self:center;margin-bottom:34px}
.kl{font-weight:900;font-size:22px;letter-spacing:3px;color:var(--c);margin-top:14px}
.bl{display:grid;grid-template-columns:1fr 1fr;gap:8px 24px;margin-top:8px}
.bl div{display:flex;gap:10px;font-weight:700;font-size:26px;line-height:1.22}
.bl i{flex:none;width:38px;height:38px;border-radius:50%;background:#C9A24A;color:#fff;font-style:normal;font-weight:900;font-size:22px;display:flex;align-items:center;justify-content:center;margin-top:-2px}
.badge{position:absolute;right:30px;top:-34px;background:#E3C46A;color:#0F4A37;font-weight:900;font-size:26px;letter-spacing:3px;padding:10px 26px;border-radius:30px}
.foot{text-align:center;color:#fff;font-weight:600;font-size:24px;margin-top:16px;line-height:1.35}.foot b{color:#E3C46A}
'''
ACC = '#1E6B4A'
H = {'f1': 170, 'tea': 120, 'aloe': 178, 'f3': 96, 'omega': 108, 'fibre': 96}
NAME = {'f1': 'Formula 1', 'tea': 'Tea Mix', 'aloe': 'Aloe', 'f3': 'Protein F3', 'omega': 'Omega 3', 'fibre': 'Fibre'}

def card(c, s):
    items = s['items']
    sep = '<div class="plus">+</div>' if s.get('plus') else ''
    prods = sep.join(f'<div class="pd"><img src="img/{k}.png" style="height:{H[k]}px"><div>{NAME[k]}</div></div>' for k in items)
    bl = ''.join(f'<div><i>✓</i><span>{b}</span></div>' for b in s['bens'])
    badge = f'<div class="badge">★ {s["badge"]}</div>' if s.get('badge') else ''
    return f'''<div class="card" style="--c:{c}">{badge}
<div class="hd"><div><div class="nm">{s["name"]}</div><div class="tier">{s["tier"]}</div><div class="kg">Turun {s["kg"]}</div>
{f'<div class="aud">{s["aud"]}</div>' if s.get("aud") else ''}</div>
<div class="pr"><span class="lbl">HARGA SET</span><b>{s["price"]}</b><small>{s["note"]}</small><div class="ft">TERMASUK:</div><div class="free"><div><img src="img/pos.png"><span>Delivery</span></div><div><img src="img/shaker.svg"><span>Shaker</span></div><div><img src="img/sudu.svg" style="height:40px;margin:9px auto"><span>Sudu</span></div></div></div></div>
<div class="prods">{prods}</div>
<div class="kl">{s["kl"]}</div><div class="bl">{bl}</div></div>'''

def page(fn, cards, foot):
    body = f'''<div class="top"><div><div class="pill">PAKEJ TPFM</div><div class="h1">Pilih Set <em>Turun Berat</em><br>Anda</div></div>
<div class="su"><span>SIGN UP AKAUN</span><b>RM64.80</b></div></div>{cards}<div class="foot">{foot}</div>'''
    open(os.path.join(OUT, fn), 'w').write(f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body><div class="poster">{body}</div></body></html>')

A = [dict(name='Set Bakar Kalori', tier='BASIC', kg='2–3 kg', price='RM329.17', note='Semenanjung<br>RM345.07 Sabah/Sarawak',
          items=['f1', 'tea'], plus=1, kl='KELEBIHAN TEA MIX',
          bens=['Hanya 6 kalori sehidangan', 'Mudahkan anda minum air', 'Rasa lemon &amp; hibiscus yang segar', 'Boleh minum panas atau sejuk']),
     dict(name='Set Kempis Perut', tier='ADVANCE', kg='3–4 kg', aud='Fokus perut &amp; penghadaman', price='RM505.15', note='Semenanjung<br>RM521.05 Sabah/Sarawak',
          items=['f1', 'tea', 'aloe'], plus=1, kl='KELEBIHAN ALOE VERA',
          bens=['Sokong penghadaman', 'Diperbuat daripada aloe vera', 'Campur dalam air, sedap diminum', 'Lengkap: shake, tea &amp; aloe'])]
B = [dict(name='Set Reshape &amp; Hormon', tier='PRO PREMIUM', kg='4–5 kg', aud='Sesuai wanita usia 40-an', price='RM812', note='Seluruh Malaysia',
          items=['f1', 'tea', 'aloe', 'f3', 'omega'], kl='KELEBIHAN OMEGA 3 FISH OIL',
          bens=['Tambah lemak baik dalam diet', 'Mengandungi EPA &amp; DHA', 'Softgel, mudah diambil', 'Lengkap: shake, protein, aloe, tea &amp; omega']),
     dict(name='Booster Program', tier='COMPLETE NUTRITION', kg='5–7 kg', aud='Fatloss &amp; reshape', price='RM943.37', note='Pos PERCUMA', badge='PALING TERBAIK',
          items=['f1', 'tea', 'aloe', 'fibre', 'f3', 'omega'], kl='KELEBIHAN MIXED FIBRE',
          bens=['5 g serat larut &amp; tidak larut dalam 1 sukatan', 'Sokong penghadaman', 'Tambah serat dalam pemakanan harian', 'Lengkap: shake, tea, aloe, fibre, protein &amp; omega'])]
page('set-asas.html', card(ACC, A[0]) + card(ACC, A[1]), 'Semua harga dalam Ringgit Malaysia (RM).<br><b>Pilih set anda &amp; WhatsApp saya!</b>')
page('set-premium.html', card(ACC, B[0]) + card(ACC, B[1]), 'Semua harga dalam Ringgit Malaysia (RM).<br><b>Pilih set anda &amp; WhatsApp saya!</b>')
print('ok')
