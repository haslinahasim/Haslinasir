import os
OUT = os.path.dirname(os.path.abspath(__file__))
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Poppins:wght@500;600;700;800;900&display=swap" rel="stylesheet">'
TIERS = [(1000, 100, True), (1500, 150, True), (2500, 250, True), (3500, 350, False), (4500, 450, False),
         (5500, 550, False), (6500, 650, False), (7500, 750, False), (8500, 850, False), (9500, 950, False),
         (10500, 1050, False)]
rows = ''
for i, (vp, rm, star) in enumerate(TIERS):
    top = i == len(TIERS) - 1
    tag = '<span class="khas">KHAS*</span>' if star else ('<span class="top">TERTINGGI</span>' if top else '')
    rows += (f'<div class="row{" best" if top else ""}"><div class="vp"><b>{vp:,}</b> VP {tag}</div>'
             f'<div class="arr">➜</div><div class="rm"><small>RM</small>{rm:,}</div></div>')
CSS = '''
*{margin:0;padding:0;box-sizing:border-box}body{background:#222}
.poster{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Poppins,sans-serif;color:#2E1608;
 background:repeating-conic-gradient(from 0deg at 50% 18%,rgba(255,255,255,.05) 0 6deg,rgba(0,0,0,0) 6deg 12deg),
 radial-gradient(circle at 50% 18%,#B5753E 0%,#7A4220 45%,#3A1D0E 100%)}
.logo{display:block;margin:44px auto 0;width:200px;border-radius:24px;clip-path:inset(3px round 24px)}
.promo{text-align:center;font-family:'Archivo Black';color:#F8DDB2;font-size:56px;letter-spacing:30px;margin:14px 0 0 30px}
.ye{text-align:center;font-family:'Archivo Black';font-size:150px;line-height:.95;
 background:linear-gradient(#FFF1D6,#F2C27A 60%,#D9923F);-webkit-background-clip:text;color:transparent;
 filter:drop-shadow(0 8px 0 #5A2E12)}
.pill{display:table;margin:22px auto 0;background:#fff;border-radius:16px;padding:12px 34px;font-weight:800;font-size:31px;letter-spacing:3px;color:#2E1608}
.open{text-align:center;color:#F8DDB2;font-size:32px;font-weight:600;margin-top:18px}
.open b{background:rgba(255,255,255,.16);color:#fff;padding:2px 14px;border-radius:10px}
.formula{margin:24px 70px 0;background:#2E1608;border:3px solid #E9B06A;border-radius:24px;padding:14px 30px;text-align:center;color:#fff}
.formula .k{font-size:26px;color:#F2C27A;font-weight:700;letter-spacing:2px}
.formula .f{font-size:46px;font-weight:900;margin-top:2px}.formula .f em{font-style:normal;color:#F2C27A}
.formula .e{font-size:24px;color:#E8D3B5;margin-top:4px}
.table{margin:22px 70px 0;background:#FFF8EE;border-radius:28px;padding:18px 26px;box-shadow:0 14px 40px rgba(0,0,0,.35)}
.head{display:flex;justify-content:space-between;font-weight:800;font-size:22px;letter-spacing:2px;color:#9A5A2A;padding:6px 18px 10px;border-bottom:2px dashed #E3C9A6}
.row{display:flex;align-items:center;padding:9px 18px;border-bottom:1px solid #EFDDC4}
.row:last-child{border-bottom:none}
.vp{flex:1;font-size:34px;font-weight:600}.vp b{font-weight:900}
.arr{color:#D9923F;font-size:30px;margin:0 26px}
.rm{flex:0 0 230px;text-align:right;font-family:'Archivo Black';font-size:50px;color:#B4581E;line-height:1}
.rm small{font-size:24px;vertical-align:top;margin-right:4px;line-height:1.6}
.khas{font-size:17px;font-weight:800;background:#F2C27A;color:#5A2E12;padding:3px 10px;border-radius:12px;vertical-align:middle;margin-left:8px;letter-spacing:1px}
.best{background:linear-gradient(90deg,#FBE3B4,#E9A04E);border-radius:18px;margin-top:6px;padding:10px 18px}
.best .rm{color:#2E1608;font-size:62px}
.top{font-size:17px;font-weight:800;background:#2E1608;color:#F8DDB2;padding:4px 12px;border-radius:12px;vertical-align:middle;margin-left:8px;letter-spacing:1px}
.note{margin:30px 70px 0;border:2px solid rgba(242,194,122,.6);background:rgba(255,255,255,.08);border-radius:22px;padding:14px 28px;color:#fff;font-size:26px;line-height:1.45}
.note .t{color:#F2C27A;font-weight:900;letter-spacing:3px;font-size:24px;margin-bottom:6px}
.foot{position:absolute;bottom:26px;left:0;right:0;text-align:center;color:#E8D3B5;font-size:22px;letter-spacing:2px}
'''
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body><div class="poster">
<img class="logo" src="img/logo.png">
<div class="promo">PROMO</div><div class="ye">YEAR END</div>
<div class="pill">VP ACHIEVEMENT REWARD · DECEMBER</div>
<div class="open">Terbuka kepada <b>Supervisor &amp; ke atas</b></div>
<div class="formula"><div class="k">KIRA MUDAH</div><div class="f">Jumlah VP ÷ 10 = <em>RM Ganjaran</em></div>
<div class="e">Contoh: capai 4,500 VP di bulan Disember ➜ dapat RM450</div></div>
<div class="table"><div class="head"><span>CAPAI VP (DISEMBER)</span><span>GANJARAN</span></div>{rows}</div>
<div class="note"><div class="t">* KHAS: 1,000 / 1,500 / 2,500 VP</div>
Hanya untuk Supervisor yang <b>tidak capai</b> jumlah VP tersebut dalam bulan <b>Oktober atau November</b>.</div>
<div class="foot">Tertakluk kepada terma &amp; syarat</div>
</div></body></html>'''
open(os.path.join(OUT, 'p-01.html'), 'w').write(html)
print('ok')
