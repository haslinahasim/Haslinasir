import os, re
OUT = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(OUT, 'build.py')).read()
ns = {'__file__': os.path.join(OUT, 'build.py')}
exec(compile(src.replace("open(os.path.join(OUT, 'p-01.html'), 'w').write(html)", ''), 'b', 'exec'), ns)
CSS, FONTS = ns['CSS'], ns['FONTS']
CSS += '''
.hero{position:relative;margin:24px auto 0;width:960px;height:740px;display:flex;align-items:center;justify-content:center}
.glow{position:absolute;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,#FFF6D8 0%,#FFD15C 45%,rgba(255,209,92,0) 72%)}
.hero img{position:relative;width:auto;height:auto;max-width:780px;max-height:720px;min-height:560px;object-fit:contain;filter:drop-shadow(0 24px 28px rgba(0,0,0,.4))}
.medal{position:absolute;top:10px;left:40px;background:#1C0407;color:#FFD15C;font-weight:900;font-size:30px;letter-spacing:3px;padding:12px 26px;border-radius:18px;border:3px solid #FFD15C}
.big{margin:0 60px;background:#fff;border-radius:30px;padding:24px 30px;text-align:center;box-shadow:0 14px 34px rgba(0,0,0,.35)}
.big .t{font-weight:800;font-size:28px;letter-spacing:3px;color:#C8102E}
.big .v{font-family:'Archivo Black';font-size:150px;line-height:1;color:#1C0407}
.big .v small{font-size:60px;color:#C8102E;margin-left:10px}
.big .n{font-weight:900;font-size:50px;margin-top:4px}
'''
for medal, lvl, vp, name, desc, im, best in ns['TIERS']:
    html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body><div class="poster">
<img class="logo" src="img/logo.png">
<div class="sale">🎉 YEAR END SALE 🎉</div><div class="ye">2026</div>
<div class="pill">LIMITED EDITION REWARDS</div>
<div class="for">✨ Khas untuk <b>Senior Terpilih</b> ✨</div>
<div class="date">TEMPOH: <b>22 – 31 DISEMBER 2026</b></div>
<div class="hero"><div class="glow"></div><img src="img/{im}-1.png"><div class="medal">{medal} {lvl}</div></div>
<div class="big"><div class="t">CAPAI</div><div class="v">{vp}<small>VP{'++' if best else ''}</small></div><div class="n">🎁 {name}</div></div>
<div class="close"><div class="r">Rebut sepanjang tempoh promosi sahaja!</div>❤️ Usaha anda, kami hargai!</div>
<div class="foot">Tertakluk kepada terma &amp; syarat</div>
</div></body></html>'''
    open(os.path.join(OUT, f'p-{im}.html'), 'w').write(html)
print('ok')
