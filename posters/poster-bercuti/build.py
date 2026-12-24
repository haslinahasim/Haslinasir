# Carousel IG 1080x1350 "Bercuti? Item wajib bawa" - scrapbook collage, brown/cream.
# Wording follows product labels only; no medical claims.
import os, html, random
OUT = os.path.dirname(os.path.abspath(__file__))
E = html.escape
IMG = '../vip-35/img/'
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Bowlby+One&family=Permanent+Marker&family=Poppins:wght@500;600;700;800&display=swap" rel="stylesheet">'
CSS = '''
*{margin:0;padding:0;box-sizing:border-box}body{background:#ccc}
.poster{width:1080px;height:1350px;position:relative;overflow:hidden;background:#E6D6BD;font-family:Poppins,sans-serif;color:#2B1A12}
.grain{position:absolute;inset:0;background:radial-gradient(circle at 20% 15%,rgba(255,255,255,.35),transparent 40%),radial-gradient(circle at 85% 90%,rgba(120,80,40,.18),transparent 45%)}
.piece{position:absolute;overflow:hidden;box-shadow:0 8px 18px rgba(60,35,15,.25)}.piece img{width:100%;height:100%;object-fit:cover;display:block}
.tape{position:absolute;width:190px;height:54px;background:rgba(236,226,200,.85);box-shadow:0 2px 6px rgba(0,0,0,.12);clip-path:polygon(2% 10%,98% 0,100% 90%,0 100%);z-index:6}
.lined{position:absolute;background:#FBFAF4;background-image:repeating-linear-gradient(#FBFAF4 0 46px,#B9C6D8 46px 48px);box-shadow:0 14px 30px rgba(60,35,15,.28)}
.kraft{position:absolute;background:#C9A57A;box-shadow:0 10px 22px rgba(60,35,15,.25)}
.hand{font-family:'Permanent Marker',cursive}
.cut{font-family:'Bowlby One',sans-serif;color:#1C120C;line-height:.92;letter-spacing:-1px;-webkit-text-stroke:18px #fff;paint-order:stroke fill}
.cut span{display:inline-block}
.note{position:absolute;background:#FFF8E7;padding:24px 30px;box-shadow:0 10px 24px rgba(60,35,15,.22);font-size:34px;line-height:1.4;font-weight:600}
.lab{font-family:'Permanent Marker',cursive;color:#8B4A1E;font-size:32px;margin-bottom:4px;font-weight:400}
.pg{position:absolute;right:46px;top:40px;background:#EFE6D2;padding:4px 18px;z-index:7;font-family:'Permanent Marker',cursive;font-size:30px;color:#5A3A22}
.sticker{filter:drop-shadow(6px 0 0 #fff) drop-shadow(-6px 0 0 #fff) drop-shadow(0 6px 0 #fff) drop-shadow(0 -6px 0 #fff) drop-shadow(0 16px 22px rgba(40,20,5,.35))}
.strip{position:absolute;left:40px;bottom:36px;width:1000px;height:150px;background:#5A3A22;display:flex;align-items:center;gap:12px;padding:0 20px;z-index:5;box-shadow:0 10px 22px rgba(60,35,15,.3)}
.strip .lb{font-family:'Permanent Marker',cursive;color:#F2D8B8;font-size:30px;line-height:1;width:110px;transform:rotate(-4deg)}
.strip .s{flex:1;height:118px;background:#FBFAF4;display:flex;align-items:center;justify-content:center;transform:rotate(var(--r))}
.strip .s img{max-height:104px;max-width:90%}
.strip .s.off{background:transparent;border:3px dashed rgba(242,216,184,.5)}
.strip .s.off b{font-family:'Permanent Marker',cursive;color:rgba(242,216,184,.7);font-size:44px;font-weight:400}
.strip .s.new{outline:5px solid #F2B36B}
'''
def torn(seed, n=26, amp=2.2):
    r = random.Random(seed); pts = []
    for i in range(n + 1): pts.append(f'{i*100/n:.1f}% {r.uniform(0, amp):.1f}%')
    for i in range(n + 1): pts.append(f'{100 - r.uniform(0, amp):.1f}% {i*100/n:.1f}%')
    for i in range(n + 1): pts.append(f'{100 - i*100/n:.1f}% {100 - r.uniform(0, amp):.1f}%')
    for i in range(n + 1): pts.append(f'{r.uniform(0, amp):.1f}% {100 - i*100/n:.1f}%')
    return 'clip-path:polygon(' + ','.join(pts) + ')'
def cutword(text, seed):
    r = random.Random(seed)
    return '<span style="white-space:nowrap;display:inline">' + ''.join('<span style="width:.3em"></span>' if c == ' ' else f'<span style="transform:rotate({r.uniform(-6,6):.1f}deg) translateY({r.uniform(-6,6):.0f}px)">{E(c)}</span>' for c in text) + '</span>'
def piece(im, x, y, w, h, rot, seed):
    return f'<div class="piece" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);{torn(seed,18,3)}"><img src="img/{im}.jpg"></div>'
def tape(x, y, rot, w=190):
    return f'<div class="tape" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)"></div>'
def frame(n, body):
    open(os.path.join(OUT, f's-{n:02d}.html'), 'w').write(
        f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body><div class="poster"><div class="grain"></div>{body}</div></body></html>')

DECOR = [
 lambda: piece('map', 660, -40, 480, 330, 4, 1) + piece('fern', -80, 860, 420, 240, -6, 2),
 lambda: piece('map', -80, -40, 420, 300, -5, 3) + piece('frame', 860, 820, 280, 320, 8, 4),
 lambda: piece('moon', 760, -50, 380, 310, 6, 5) + piece('fern', 760, 860, 420, 220, 4, 6),
 lambda: piece('frame', -70, 800, 300, 340, -8, 7) + piece('map', 740, -60, 400, 290, -3, 8),
]

ITEMS = [('f1-group.png', 'Shake F1', 'Sarapan mudah bila jadual lari', 'width:92%'),
         ('pc-0106.png', 'Teamix', 'Hanya 6 kalori sehidangan', 'height:88%'),
         ('pc-0006.png', 'Aloe', 'Campur terus dalam botol air', 'height:94%'),
         ('pc-0065.png', 'Fish Oil', 'Lemak baik EPA &amp; DHA', 'height:86%'),
         ('pc-0077.png', 'TC Formula', 'Tablet, senang dibawa', 'height:86%'),
         ('pc-145K.png', 'ImmuLift', 'Sachet, senang masuk beg', 'height:90%')]
r = random.Random(7)
cards = ''
for k, (im, nm, ln, st) in enumerate(ITEMS):
    cards += (f'<div style="position:relative;background:#FBFAF4;padding:14px 14px 16px;box-shadow:0 10px 22px rgba(60,35,15,.25);transform:rotate({r.uniform(-2.5,2.5):.1f}deg)">'
              f'<div style="height:230px;background:radial-gradient(ellipse at 50% 45%,#fff 0,#EFE4D3 100%);position:relative">'
              f'<img src="{IMG}{im}" style="position:absolute;left:50%;top:52%;transform:translate(-50%,-50%);{st};max-width:92%;max-height:92%;filter:drop-shadow(0 10px 12px rgba(40,20,5,.3))"></div>'
              f'<div style="font-family:Bowlby One;font-size:32px;margin-top:10px;line-height:1">{nm}</div>'
              f'<div style="font-size:21px;font-weight:600;color:#6A4A32;margin-top:4px;line-height:1.25">{ln}</div>'
              f'<div class="tape" style="left:50%;top:-20px;width:120px;height:40px;transform:translateX(-50%) rotate({r.uniform(-8,8):.0f}deg)"></div></div>')
body = (piece('map', 700, -50, 440, 300, 5, 1) + piece('fern', -90, 1060, 380, 260, -6, 2) + piece('frame', 900, 1120, 240, 280, 8, 4) + f'''
<div class="lined" style="left:50px;top:110px;width:780px;height:300px;transform:rotate(-1.5deg);{torn(11)}"></div>
<div class="hand" style="position:absolute;left:60px;top:50px;font-size:46px;transform:rotate(-3deg);background:#EFE6D2;padding:8px 24px;{torn(12,14,4)};z-index:3">Nak pergi bercuti?</div>
<div class="cut" style="position:absolute;left:90px;top:160px;width:900px;font-size:120px;z-index:2">{cutword('Item WAJIB', 1)}<br>{cutword('bawa', 2)}</div>
<div class="hand" style="position:absolute;left:510px;top:315px;font-size:44px;color:#8B4A1E;transform:rotate(-3deg);z-index:3">dalam beg ✈️</div>
<div style="position:absolute;left:60px;top:450px;width:960px;display:grid;grid-template-columns:repeat(3,1fr);gap:30px 26px;z-index:4">{cards}</div>
<div class="note" style="left:200px;top:1218px;width:680px;transform:rotate(-1deg);text-align:center;font-size:26px;z-index:5;padding:16px 24px">Bercuti tetap ikut rutin · <span class="hand" style="color:#8B4A1E;font-weight:400">DM "CANTIK"</span><div style="font-size:16px;font-weight:500;color:#6A4A32;margin-top:4px">Ikut label produk. Hasil berbeza ikut individu.</div></div>''')
frame(1, body)
print('ok')
