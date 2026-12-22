import os
OUT = os.path.dirname(os.path.abspath(__file__))
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Poppins:wght@500;600;700;800;900&display=swap" rel="stylesheet">'
TIERS = [('🥉', 'TAHAP 1', 50, 'Kotak Tablet', 'Pill box Herbalife — mudah bawa ke mana-mana', 'pillbox', False),
         ('🥈', 'TAHAP 2', 100, 'Botol Air', 'Botol Herbalife dengan tali sandang & straw', 'botol', False),
         ('🥇', 'TAHAP 3', 250, 'Blender Mudah Alih', 'Blender portable — bancuh shake di mana saja', 'blender', True)]
cards = ''
for medal, lvl, vp, name, desc, im, best in TIERS:
    cards += f'''<div class="card{' best' if best else ''}">
 <div class="pic"><img class="i-{im}" src="img/{im}-1.png"></div>
 <div class="info"><div class="lvl">{medal} {lvl}</div>
  <div class="vp">{vp}<small>VP{'++' if best else ''}</small></div>
  <div class="nm">{name}</div><div class="ds">{desc}</div></div>
 {'<div class="rib">HADIAH UTAMA</div>' if best else ''}</div>'''
CSS = '''
*{margin:0;padding:0;box-sizing:border-box}body{background:#222}
.poster{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Poppins,sans-serif;color:#1C0407;
 background:repeating-conic-gradient(from 0deg at 50% 16%,rgba(255,255,255,.05) 0 6deg,rgba(0,0,0,0) 6deg 12deg),
 radial-gradient(circle at 50% 16%,#E3263F 0%,#9E0E22 45%,#1C0407 100%)}
.logo{display:block;margin:44px auto 0;width:190px;border-radius:24px;clip-path:inset(3px round 24px)}
.sale{text-align:center;font-family:'Archivo Black';color:#FFE7B0;font-size:44px;letter-spacing:12px;margin-top:18px}
.ye{text-align:center;font-family:'Archivo Black';font-size:140px;line-height:.95;
 background:linear-gradient(#FFF6D8,#FFD15C 60%,#E0A317);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 8px 0 #5E0712)}
.pill{display:table;margin:22px auto 0;background:#fff;border-radius:16px;padding:12px 34px;font-weight:800;font-size:32px;letter-spacing:3px;color:#C8102E}
.for{text-align:center;color:#FFE7B0;font-size:30px;font-weight:600;margin-top:16px;line-height:1.35}
.for b{color:#fff}
.date{display:table;margin:20px auto 0;background:#1C0407;border:3px solid #FFD15C;border-radius:50px;padding:12px 40px;color:#fff;font-size:30px;font-weight:700}
.date b{color:#FFD15C;font-weight:900}
.cards{margin:30px 60px 0;display:flex;flex-direction:column;gap:22px}
.card{position:relative;display:flex;align-items:center;gap:24px;background:#fff;border-radius:28px;padding:20px 26px;box-shadow:0 14px 34px rgba(0,0,0,.35)}
.pic{flex:0 0 330px;height:280px;display:flex;align-items:center;justify-content:center;background:#FBEFF0;border-radius:20px}
.pic img{max-width:310px;max-height:265px;object-fit:contain;filter:drop-shadow(0 10px 12px rgba(0,0,0,.2))}
.info{flex:1}
.lvl{font-weight:800;font-size:24px;letter-spacing:2px;color:#C8102E}
.vp{font-family:'Archivo Black';font-size:92px;line-height:1;color:#1C0407}
.vp small{font-size:38px;margin-left:8px;color:#C8102E}
.nm{font-weight:800;font-size:36px;margin-top:4px}
.ds{font-size:22px;color:#6B4A4E;line-height:1.35;margin-top:4px}
.best{background:linear-gradient(120deg,#FFF3C8,#FFD15C 70%,#F2B21B);border:4px solid #fff}
.best .pic{background:rgba(255,255,255,.7)}
.pic:has(.i-pillbox){height:220px}
.pic:has(.i-botol),.pic:has(.i-blender){height:330px}
.pic img.i-pillbox{max-width:230px;max-height:190px}
.pic img.i-botol,.pic img.i-blender{max-width:none;max-height:none;height:315px}
.best .vp small,.best .lvl{color:#8A0A1C}
.rib{position:absolute;top:-16px;right:26px;background:#1C0407;color:#FFD15C;font-weight:900;font-size:20px;letter-spacing:2px;padding:6px 18px;border-radius:14px}
.close{margin:26px 60px 0;text-align:center;color:#fff;font-size:30px;line-height:1.45;font-weight:600}
.close .r{color:#FFD15C;font-weight:900;font-size:34px;margin-bottom:6px}
.foot{position:absolute;bottom:26px;left:0;right:0;text-align:center;color:#F5D9DC;font-size:22px;letter-spacing:2px}
'''
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body><div class="poster">
<img class="logo" src="img/logo.png">
<div class="sale">🎉 YEAR END SALE 🎉</div><div class="ye">2026</div>
<div class="pill">LIMITED EDITION REWARDS</div>
<div class="for">✨ Khas untuk <b>Senior Terpilih</b> ✨<br>3 hadiah eksklusif untuk direbut!</div>
<div class="date">TEMPOH: <b>22 – 31 DISEMBER 2026</b></div>
<div class="cards">{cards}</div>
<div class="close"><div class="r">🎁 Rebut sepanjang tempoh promosi sahaja!</div>
❤️ Usaha anda, kami hargai!</div>
<div class="foot">Tertakluk kepada terma &amp; syarat</div>
</div></body></html>'''
open(os.path.join(OUT, 'p-01.html'), 'w').write(html)
print('ok')
