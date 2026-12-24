# Carousel IG 1080x1350 "Bina set anda satu demi satu" - scrapbook collage, brown/cream.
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
PRODS = [('f1-group.png', 'Shake F1'), ('pc-0106.png', 'Teamix'), ('pc-0006.png', 'Aloe'),
         ('pc-0065.png', 'Fish Oil'), ('pc-0242.png', 'F3'), ('pc-2864.png', 'Fibre')]
def strip(n):
    r = random.Random(n); cells = ''
    for i, (im, nm) in enumerate(PRODS):
        rot = f'--r:{r.uniform(-3,3):.1f}deg'
        if i < n:
            cells += f'<div class="s{" new" if i == n-1 else ""}" style="{rot}"><img src="{IMG}{im}" alt="{nm}"></div>'
        else:
            cells += f'<div class="s off" style="{rot}"><b>+</b></div>'
    return f'<div class="strip" style="{torn(200+n,30,1.5)}"><div class="lb">Set<br>anda:</div>{cells}</div>'

COACH = '<img class="sticker" src="img/coach-half.png" style="position:absolute;{pos};z-index:4">'

# 1 cover
frame(1, DECOR[0]() + f'''
<div class="lined" style="left:60px;top:200px;width:640px;height:660px;transform:rotate(-2deg);{torn(11)}"></div>
<div class="hand" style="position:absolute;left:70px;top:110px;font-size:46px;transform:rotate(-3deg);background:#EFE6D2;padding:10px 26px;{torn(12,14,4)};z-index:3">Ikut langkah ni:</div>
<div class="cut" style="position:absolute;left:100px;top:260px;width:760px;font-size:150px;z-index:2">{cutword('Bina', 1)}<br>{cutword('SET', 2)}<br>{cutword('anda', 3)}</div>
<div class="hand" style="position:absolute;left:90px;top:760px;font-size:46px;color:#8B4A1E;transform:rotate(-2deg);z-index:3">satu demi satu →</div>
''' + COACH.format(pos='right:-20px;bottom:0;height:860px') + tape(700, 470, 18, 160) + strip(0) + '<div class="pg">swipe →</div>')

STEPS = [
 ('Kalau anda ambil:', 'Shake F1', 'f1-group.png', 'width:400px', ['Gantikan 2 hidangan sehari', 'Hidangan seimbang, kalori terkawal']),
 ('Kalau anda tambah:', 'Teamix', 'pc-0106.png', 'height:440px', ['Mudahkan anda minum air', 'Hanya 6 kalori sehidangan']),
 ('Kalau anda tambah:', 'Aloe', 'pc-0006.png', 'height:500px', ['Sokong penghadaman', 'Campur dalam air, mudah diminum']),
 ('Kalau anda tambah:', 'Fish Oil', 'pc-0065.png', 'height:420px', ['Tambah lemak baik dalam diet', 'Mengandungi EPA &amp; DHA']),
 ('Kalau anda tambah:', 'F3', 'pc-0242.png', 'height:340px', ['Tambah protein dalam diet harian', 'Campur terus dalam shake']),
 ('Bila anda tambah:', 'Fibre', 'pc-2864.png', 'height:340px', ['Tambah serat dalam pemakanan harian', '5g serat sehidangan']),
]
for i, (lab, name, im, st, pts) in enumerate(STEPS):
    n = i + 2
    fs = {2: 230, 4: 200, 6: 170, 8: 150}[min(k for k in (2, 4, 6, 8) if k >= len(name))]
    frame(n, DECOR[i % 4]() + f'''
<div class="lined" style="left:50px;top:170px;width:900px;height:330px;transform:rotate(-1.5deg);{torn(n*7)}"></div>
<div class="hand" style="position:absolute;left:60px;top:95px;font-size:46px;transform:rotate(-3deg);background:#EFE6D2;padding:8px 24px;{torn(n*7+1,14,4)};z-index:3">{lab}</div>
<div class="cut" style="position:absolute;left:100px;top:240px;width:900px;font-size:{fs}px;z-index:2">{cutword(name, n*10)}</div>
<div class="kraft" style="left:590px;top:520px;width:440px;height:590px;transform:rotate(4deg);{torn(n*7+2,16,3)}"></div>
<img src="{IMG}{im}" style="position:absolute;left:810px;top:815px;transform:translate(-50%,-50%) rotate(3deg);{st};max-width:400px;filter:drop-shadow(0 16px 20px rgba(40,20,5,.35));z-index:3">
{tape(720, 500, -12, 170)}
<div class="note" style="left:60px;top:600px;width:520px;transform:rotate(-1deg);z-index:3">
 {''.join(f'<div style="margin-bottom:10px">✓ {p}</div>' for p in pts)}
 <div style="font-size:18px;font-weight:500;color:#6A4A32;margin-top:6px;line-height:1.35">Ikut label produk. Hasil berbeza ikut individu.</div></div>
{tape(230, 575, 4, 150)}
{strip(i+1)}<div class="pg">{i+1}/6</div>''')

# 8 tahniah
frame(8, DECOR[2]() + f'''
<div class="lined" style="left:60px;top:190px;width:720px;height:560px;transform:rotate(2deg);{torn(99)}"></div>
<div class="hand" style="position:absolute;left:60px;top:100px;font-size:46px;transform:rotate(-3deg);background:#EFE6D2;padding:10px 26px;{torn(98,14,4)};z-index:3">Remember this:</div>
<div class="cut" style="position:absolute;left:100px;top:250px;width:900px;font-size:128px;z-index:2">{cutword('Tahniah!', 91)}</div>
<div class="note" style="left:100px;top:440px;width:600px;transform:rotate(-1deg);font-size:32px;z-index:3">Anda dah dapat <b style="color:#8B4A1E">satu set lengkap</b> untuk perjalanan pengurusan berat badan anda.</div>
''' + COACH.format(pos='right:-10px;top:330px;height:760px') + f'''
<div class="note" style="left:60px;top:830px;width:540px;transform:rotate(-2deg);text-align:center;font-size:28px;z-index:6">Nak join program saya?<br><span class="hand" style="font-size:52px;color:#8B4A1E;font-weight:400">DM "CANTIK"</span><br>untuk saya bantu anda.</div>
{tape(220, 810, -4, 170)}{strip(6)}<div class="pg">lengkap!</div>''')
print('ok')
