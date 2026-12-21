# Carousel IG 1080x1350 — "Nak K*RUS bulan puasa? Ini pilihan saya" — scrapbook collage style, brown/cream.
# Outputs s-01.html .. s-09.html. Product claims follow the label wording ("bantu/sokong").
import os, html, random
OUT = os.path.dirname(os.path.abspath(__file__))
E = html.escape
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Bowlby+One&family=Permanent+Marker&family=Poppins:wght@500;600;700;800&display=swap" rel="stylesheet">'
CSS = '''
*{margin:0;padding:0;box-sizing:border-box}body{background:#ccc}
.poster{width:1080px;height:1350px;position:relative;overflow:hidden;background:#E6D6BD;font-family:Poppins,sans-serif;color:#2B1A12}
.grain{position:absolute;inset:0;background:radial-gradient(circle at 20% 15%,rgba(255,255,255,.35),transparent 40%),radial-gradient(circle at 85% 90%,rgba(120,80,40,.18),transparent 45%)}
.piece{position:absolute;overflow:hidden;box-shadow:0 8px 18px rgba(60,35,15,.25)}.piece img{width:100%;height:100%;object-fit:cover;display:block}
.tape{position:absolute;width:190px;height:54px;background:rgba(236,226,200,.82);box-shadow:0 2px 6px rgba(0,0,0,.12);clip-path:polygon(2% 10%,98% 0,100% 90%,0 100%)}
.lined{position:absolute;background:#FBFAF4;background-image:repeating-linear-gradient(#FBFAF4 0 46px,#B9C6D8 46px 48px);box-shadow:0 14px 30px rgba(60,35,15,.28)}
.kraft{position:absolute;background:#C9A57A;box-shadow:0 10px 22px rgba(60,35,15,.25)}
.hand{font-family:'Permanent Marker',cursive}
.cut{font-family:'Bowlby One',sans-serif;color:#1C120C;line-height:.92;letter-spacing:-1px;-webkit-text-stroke:18px #fff;paint-order:stroke fill}
.cut span{display:inline-block}
.note{position:absolute;background:#FFF8E7;padding:26px 32px;box-shadow:0 10px 24px rgba(60,35,15,.22);font-size:27px;line-height:1.38}
.note b{font-weight:800}
.lab{font-family:'Permanent Marker',cursive;color:#8B4A1E;font-size:30px;margin-bottom:4px}
.pg{position:absolute;right:46px;bottom:34px;background:#EFE6D2;padding:4px 18px;z-index:5;font-family:'Permanent Marker',cursive;font-size:30px;color:#5A3A22}
.disc{position:absolute;left:60px;bottom:40px;font-size:17px;color:#5A3A22;max-width:700px}
'''
def torn(seed, n=26, amp=2.2):
    r = random.Random(seed); pts = []
    for i in range(n + 1): pts.append(f'{i*100/n:.1f}% {r.uniform(0, amp):.1f}%')
    for i in range(n + 1): pts.append(f'{100 - r.uniform(0, amp):.1f}% {i*100/n:.1f}%')
    for i in range(n + 1): pts.append(f'{100 - i*100/n:.1f}% {100 - r.uniform(0, amp):.1f}%')
    for i in range(n + 1): pts.append(f'{r.uniform(0, amp):.1f}% {100 - i*100/n:.1f}%')
    return 'clip-path:polygon(' + ','.join(pts) + ')'
def cutword(text, size, seed):
    r = random.Random(seed)
    return ''.join('<span style="width:.3em"></span>' if c == ' ' else f'<span style="transform:rotate({r.uniform(-6,6):.1f}deg) translateY({r.uniform(-6,6):.0f}px)">{E(c)}</span>' for c in text)
def piece(im, x, y, w, h, rot, seed, extra=''):
    return f'<div class="piece" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);{torn(seed,18,3)};{extra}"><img src="img/{im}.jpg"></div>'
def tape(x, y, rot, w=190):
    return f'<div class="tape" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)"></div>'

def frame(n, body):
    doc = f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body><div class="poster"><div class="grain"></div>{body}</div></body></html>'
    open(os.path.join(OUT, f's-{n:02d}.html'), 'w').write(doc)

# decor layouts rotate so each slide looks a little different
DECOR = [
 lambda: piece('map', 640, -30, 520, 360, 4, 1) + piece('fern', -60, 1120, 700, 260, -3, 2) + tape(60, 70, -8),
 lambda: piece('map', -80, -40, 480, 330, -5, 3) + piece('frame', 800, 1030, 330, 360, 8, 4) + tape(820, 60, 10),
 lambda: piece('moon', 740, -40, 400, 330, 6, 5) + piece('fern', 520, 1170, 640, 220, 4, 6) + tape(40, 60, -6),
 lambda: piece('frame', -70, 980, 360, 400, -8, 7) + piece('map', 720, -50, 420, 300, -3, 8) + tape(470, 40, 3),
]

PROD = [
 ('pc-4462', 'F1 Shake', 'Pilihan #1:', ['18.5g protein* & 24 vitamin + mineral', 'Ganti hidangan dengan kalori terkawal'],
  'Sahur & berbuka — 2 scoop + 250ml air sejuk'),
 ('pc-0106', 'Tea Mix', 'Pilihan #2:', ['Bantu kekal segar & aktif', 'Hanya 6 kcal sehidangan'],
  'Selepas berbuka — elak dekat waktu tidur (ada kafein semula jadi)'),
 ('pc-0006', 'Aloe', 'Pilihan #3:', ['Sokong penghadaman', 'Diperbuat daripada aloe vera'],
  'Waktu sahur / selepas berbuka — campur dalam 500ml air'),
 ('pc-2864', 'Fibre', 'Pilihan #4:', ['Sokong penghadaman & bakteria baik usus', '5g serat sehidangan'],
  '1 sudu dalam air atau shake'),
 ('pc-0242', 'F3 Protein', 'Pilihan #5:', ['Bantu bina & kekalkan otot', 'Gabungan protein soya & whey'],
  'Tambah 1 scoop dalam shake sahur'),
 ('pc-0065', 'Fish Oil', 'Pilihan #6:', ['Omega-3 EPA & DHA', 'Sokong badan yang sihat'],
  'Selepas makan berbuka — ikut sukatan label'),
 ('pc-3115', 'Multi vitamin', 'Pilihan #7:', ['Bantu isi kekurangan nutrien harian', 'Sokong metabolisme tenaga'],
  'Selepas makan — ikut sukatan label'),
]
TOTAL = len(PROD) + 2

# 1 cover
frame(1, DECOR[0]() + f'''
<div class="lined" style="left:110px;top:230px;width:780px;height:880px;transform:rotate(-2deg);{torn(11)}"></div>
<div class="hand" style="position:absolute;left:90px;top:120px;font-size:48px;transform:rotate(-3deg);background:#EFE6D2;padding:10px 26px;{torn(12,14,4)}">Bulan puasa ni:</div>
<div class="cut" style="position:absolute;left:150px;top:300px;width:820px;font-size:170px">{cutword('Saya', 170, 1)}<br>{cutword('nak', 170, 2)}<br>{cutword('K*RUS', 190, 3)}</div>
<div class="hand" style="position:absolute;left:170px;top:930px;font-size:44px;color:#8B4A1E;transform:rotate(-2deg)">Ini 7 pilihan saya →</div>
<div class="pg">swipe →</div>''')

# product slides
for i, (im, name, lab, why, when) in enumerate(PROD):
    n = i + 2
    words = name.split(' ')
    big = '<br>'.join(cutword(w, 0, n * 10 + k) for k, w in enumerate(words))
    fs = 165 if max(len(w) for w in words) <= 6 else 150
    frame(n, DECOR[i % 4]() + f'''
<div class="lined" style="left:60px;top:190px;width:960px;height:560px;transform:rotate(-1.5deg);{torn(n*7)}"></div>
<div class="hand" style="position:absolute;left:80px;top:105px;font-size:46px;transform:rotate(-3deg);background:#EFE6D2;padding:8px 24px;{torn(n*7+1,14,4)}">{E(lab)}</div>
<div class="cut" style="position:absolute;left:110px;top:250px;width:880px;font-size:{fs}px">{big}</div>
<div class="kraft" style="left:660px;top:600px;width:360px;height:520px;transform:rotate(4deg);{torn(n*7+2,16,3)}"></div>
<img src="img/{im}.png" style="position:absolute;left:680px;top:630px;width:320px;height:460px;object-fit:contain;filter:drop-shadow(0 14px 18px rgba(40,20,5,.35));transform:rotate(3deg)">
{tape(760, 580, -12, 170)}
<div class="note" style="left:70px;top:790px;width:600px;transform:rotate(-1deg)">
 <div class="lab">Kenapa:</div>{''.join(f'<div>• {E(w)}</div>' for w in why)}
 <div class="lab" style="margin-top:12px">Bila ambil:</div><div>{E(when)}</div>
 <div style="font-size:16px;color:#6A4A32;margin-top:14px;line-height:1.35">{'*Disediakan dengan 240ml susu rendah lemak. ' if im == 'pc-4462' else ''}Ikut label produk. Hasil berbeza ikut individu.</div></div>
{tape(260, 765, 4, 150)}
<div class="pg">{n}/{TOTAL}</div>''')

# CTA
frame(TOTAL, DECOR[2]() + f'''
<div class="lined" style="left:110px;top:230px;width:840px;height:860px;transform:rotate(2deg);{torn(99)}"></div>
<div class="hand" style="position:absolute;left:90px;top:120px;font-size:48px;transform:rotate(-3deg);background:#EFE6D2;padding:10px 26px;{torn(98,14,4)}">Remember this:</div>
<div class="cut" style="position:absolute;left:150px;top:280px;width:820px;font-size:120px">{cutword('Puasa pun', 0, 91)}<br>{cutword('boleh', 0, 92)}<br>{cutword('K*RUS', 0, 93)}</div>
<div class="note" style="left:160px;top:900px;width:760px;transform:rotate(-1.5deg);text-align:center;font-size:30px">Nak set ni ikut bajet anda?<br><span class="hand" style="font-size:54px;color:#8B4A1E">DM "CANTIK"</span><br>Coach bantu susun ikut keperluan anda.</div>
<div style="position:absolute;left:600px;top:450px;width:350px;height:430px;background:#fff;padding:14px 14px 50px;transform:rotate(5deg);box-shadow:0 14px 26px rgba(40,20,5,.35)"><img src="img/coach.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%;display:block"><div class="hand" style="position:absolute;left:0;right:0;bottom:8px;text-align:center;font-size:28px;color:#3A2418">Coach Haslina</div></div>
{tape(700, 430, -8, 170)}
{tape(450, 880, -3, 180)}
<div class="pg">{TOTAL}/{TOTAL}</div>''')
print(TOTAL, 'slides')
