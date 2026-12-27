# Pakej 25% (Saranan Coach): 3 programs with clear product tiles and names. Landscape 1920x1080.
PR = {"F1": ("4467", "Formula 1", "Nutritional Shake"),
      "TEA": ("0106", "Teamix", "Tea Mix with Hibiscus"),
      "ALOE": ("0006", "Herbal Aloe", "Concentrate"),
      "F3": ("0242", "Formula 3", "Soy &amp; Whey Protein"),
      "OMEGA": ("0065", "Omega 3", "Fish Oil"),
      "FIBRE": ("2864", "Mixed Fibre", "with Inulin"),
      "NW": ("3150", "Niteworks", "Powder Mix")}
PROGS = [("BASIC PROGRAM", ["F1", "TEA"]),
         ("TURBO LIQUID PROGRAM", ["F1", "ALOE", "TEA", "F3", "OMEGA"]),
         ("TURBO BOOSTER PROGRAM", ["F1", "ALOE", "TEA", "F3", "FIBRE", "NW", "OMEGA"])]

def tile(k):
    sku, n, s = PR[k]
    return f'<div class="tile"><div class="ph"><img class="p{sku}" src="img/c-{sku}.png" alt="{n}"></div><b>{n}</b><small>{s}</small></div>'

def card(t, items):
    cls = {2: "n2", 5: "n5", 7: "n7"}[len(items)]
    rows = {2: [items], 5: [items[:3], items[3:]], 7: [items[:4], items[4:]]}[len(items)]
    body = ''.join('<div class="row">' + ''.join(tile(k) for k in r) + '</div>' for r in rows)
    return (f'<div class="card"><div class="ch">{t}</div><div class="cnt">{len(items)} PRODUK</div>'
            f'<div class="tiles {cls}">' + body + '</div></div>')

html = '''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>Pakej 25% Saranan Coach</title>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Roboto:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:'Roboto',Arial,sans-serif;color:#fff}
.poster{width:1920px;height:1080px;position:relative;overflow:hidden;padding:44px 56px 40px;display:flex;flex-direction:column;
background:radial-gradient(ellipse at 0% 0%,#9b0f16 0%,#3a0709 35%,#0b0b0c 65%),#0b0b0c}
.poster::after{content:"";position:absolute;left:30%;right:0;bottom:-30%;height:60%;background:radial-gradient(ellipse at 50% 50%,rgba(170,20,25,.45),transparent 70%);z-index:0}
.poster>*{position:relative;z-index:1}
.head{display:flex;align-items:center;gap:28px}
.bolt{font-size:96px;line-height:1;filter:drop-shadow(0 0 18px rgba(242,193,78,.7))}
.title{font-family:'Anton',sans-serif;font-size:84px;letter-spacing:1px;line-height:1;padding:14px 40px;border:3px solid #F2C14E;border-radius:22px;
box-shadow:0 0 30px rgba(242,193,78,.35),inset 0 0 20px rgba(242,193,78,.12)}
.title span{color:#F2C14E}
.free{font-family:'Anton',sans-serif;color:#F2C14E;font-size:46px;letter-spacing:2px;margin-left:10px}
.cards{display:grid;grid-template-columns:.78fr 1fr 1.3fr;gap:30px;margin-top:36px;flex:1}
.card{background:#fff;border-radius:26px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 0 0 3px #F2C14E33,0 20px 50px rgba(0,0,0,.6)}
.ch{font-family:'Anton',sans-serif;font-size:44px;letter-spacing:1px;text-align:center;padding:16px 10px;background:linear-gradient(90deg,#D3141C,#7a1546 55%,#2a2f8f)}
.cnt{align-self:center;margin-top:14px;background:#C8161D;color:#fff;font-weight:900;font-size:18px;letter-spacing:3px;padding:5px 18px;border-radius:30px}
.tiles{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;padding:10px 16px 20px}
.row{display:flex;justify-content:center;gap:var(--g)}
.n2{--w:210px;--g:30px}.n5{--w:190px;--g:30px}.n7{--w:205px;--g:22px}
.tile{width:var(--w);display:flex;flex-direction:column;align-items:center;text-align:center;color:#1b1b1d}
.ph{width:100%;display:flex;align-items:flex-end;justify-content:center;border-bottom:0}
.ph img{width:auto;max-width:100%;object-fit:contain;filter:drop-shadow(0 10px 8px rgba(0,0,0,.22))}
.ph img.p4467{height:100%}.ph img.p0006{height:94%}.ph img.p0106{height:72%}.ph img.p0065{height:68%}
.ph img.p0242{height:64%}.ph img.p2864{height:64%}.ph img.p3150{height:64%}
.tile b{font-weight:900;margin-top:12px;line-height:1.1;white-space:nowrap}.tile small{color:#666;line-height:1.2;margin-top:2px;white-space:nowrap}
.n2 .ph{height:400px}.n2 b{font-size:28px}.n2 small{font-size:16px}
.n5 .ph{height:250px}.n5 b{font-size:22px}.n5 small{font-size:14.5px}
.n7 .ph{height:240px}.n7 b{font-size:21px}.n7 small{font-size:14px}
.foot{display:flex;justify-content:space-between;align-items:flex-end;margin-top:22px}
.foot img.w{height:62px}.foot img.h{height:54px}
</style></head><body><div class="poster">
<div class="head"><div class="bolt">⚡</div><div class="title">PAKEJ <span>25%</span> (SARANAN COACH)</div><div class="free">PEMBELIAN BEBAS</div></div>
<div class="cards">''' + ''.join(card(*p) for p in PROGS) + '''</div>
<div class="foot"><img class="w" src="img/logo-wdt.png" alt="WDT"><img class="h" src="img/logo-herbalife.png" alt="Herbalife"></div>
</div></body></html>'''
open('landscape.html', 'w').write(html)
