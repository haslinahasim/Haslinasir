# Pakej 500 VP harga 42% (1080x1920), red-black WDT style. Prices: senarai harga 19 Mei 2026.
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vip-35-500vp-v2', 'build.py')).read()
css = re.search(r"css='''(.*?)'''", SRC, re.S).group(1)
P = [("3X","Formula 1","Nutritional Shake",130.58,23.95,"f1-group.png","max-width:92%;max-height:80%"),
("2X","Mixed Fibre","with Inulin",125.02,22.95,"pc-2864.png","height:58%"),
("3X","Formula 3","Soy &amp; Whey Protein",110.19,17.95,"pc-0242.png","height:58%"),
("3X","Herbal Aloe","Concentrate",140.51,24.95,"pc-0006.png","height:90%"),
("1X","Teamix 100g","Lemon &amp; Hibiscus",189.16,34.95,"pc-0106.png","height:66%"),
("2X","Celactivo","Kapsul",102.42,20.50,"pc-0104.png","height:78%"),
("1X","Multivitamin","&amp; Minerals",89.18,19.95,"pc-3115.png","height:78%"),
("1X","Calcium Plus","Tablet",54.39,10.25,"pc-0020.png","height:78%"),
("1X","TC Formula","Tablet",167.48,32.95,"pc-0077.png","height:78%"),
("1X","TurmeriX","336mg Kapsul",121.32,22.30,"pc-218K.png","height:80%"),
("1X","Omega 3","Fish Oil",128.83,25.75,"pc-0065.png","height:72%"),
("1X","Collagen Plus","Powder",229.13,43.55,"pc-0056.png","height:62%"),
("1X","Niteworks","Powder Mix",259.66,48.75,"pc-3150.png","height:64%")]
RETAIL, TOT, VP = 4594.42, 2837.87, 525.90
assert abs(sum(int(q[:-1])*u for q,_,_,u,_,_,_ in P) - TOT) < .01
assert abs(sum(int(q[:-1])*v for q,_,_,_,v,_,_ in P) - VP) < .01
f = lambda x: f'{x:,.2f}'
cards = "\n".join(f'<div class="card"><div class="ph"><img src="../vip-35/img/{i}" style="{st}"></div><div class="q">{q}</div><div class="vp">{f(int(q[:-1])*v)} VP</div><div class="b"><h3>{n}</h3><div class="s">{s}</div><hr><div class="u">RM{f(u)} / unit</div><div class="t">RM{f(int(q[:-1])*u)}</div></div></div>' for q,n,s,u,v,i,st in P)
price = f'''<div class="price"><div class="r0"><span>JUMLAH VP</span><b>{f(VP)} VP</b></div><div class="r1"><span>HARGA RETAIL</span><b class="rt">RM{f(RETAIL)}</b></div><div class="r2"><span>HARGA 42%</span><b>RM{f(TOT)}</b></div><div class="jimat">JIMAT RM{f(RETAIL-TOT)}</div><div class="su">Harga belum termasuk pos</div></div>'''
extra = '''.st{width:1080px;height:1920px;padding:40px 40px 26px}
.st .head{display:flex;justify-content:space-between;align-items:center}.st .head .w{height:60px}.st .head .hl{height:30px}
.st .team{font-size:18px}.st h1{font-size:84px;margin-top:16px}.st .vpb{margin-top:14px}.st .vpb b{font-size:30px;padding:6px 30px}
.st .grid{gap:14px;margin-top:26px;flex:1;grid-template-rows:repeat(4,1fr)}
.st .card{min-height:0}.st .ph{flex:1;min-height:0}.st .ph img{max-height:92%;max-width:92%}
.st .b{padding:10px 14px 12px}.st .b h3{font-size:25px}.st .b .s{font-size:15px}.st .b hr{margin:7px 0 6px}.st .b .u{font-size:16px}.st .b .t{font-size:27px}
.st .q{font-size:22px;left:10px;top:10px}.st .vp{font-size:17px;padding:3px 9px;top:10px;right:10px}
.st .price{grid-column:2/5;padding:22px 26px;display:flex;flex-direction:column;justify-content:center}
.st .price .r0{font-size:22px;padding:8px 16px;margin-bottom:12px}.st .price .r0 b{font-size:34px}
.st .price .r1{font-size:22px;padding-bottom:10px}.st .price .rt{font-size:34px}
.st .price .r2{font-size:24px;padding:10px 0}.st .price .r2 b{font-size:72px}
.st .jimat{font-size:32px;padding:10px}.st .su{font-size:17px;margin-top:10px;color:#c9c9cd}
.st .fine{font-size:14px;text-align:center;margin-top:14px}'''
body = f'''<div class="poster st"><div class="head"><img class="w" src="../vip-35/img/logo-wdt.png"><div class="team">TEAM POWERFIT MALAYSIA</div><img class="hl" src="../vip-35/img/logo-herbalife.png"></div>
<h1>PAKEJ <span>42%</span></h1><div class="vpb"><b>{f(VP)} VP · TOTAL NUTRITION</b></div>
<div class="grid">{cards}{price}</div><div class="fine">Harga ikut senarai Herbalife 19 Mei 2026</div></div>'''
open('poster.html', 'w').write(f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;900&display=swap" rel="stylesheet"><style>{css}\n{extra}</style></head><body>{body}</body></html>''')
print('ok')
