# Carousel IG 1080x1350: "Bina set anda satu demi satu" (cream/brown).
# Wording follows product labels only; no medical claims.
import os
OUT = os.path.dirname(os.path.abspath(__file__))
IMG = '../vip-35/img/'
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,800;0,900;1,700&family=Poppins:wght@500;600;700;800&display=swap" rel="stylesheet">'
CSS = '''*{margin:0;padding:0;box-sizing:border-box}
.poster{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Poppins,sans-serif;color:#3B2416;
background:radial-gradient(circle at 85% 10%,#FFF9F0 0,rgba(255,249,240,0) 45%),linear-gradient(160deg,#F6EEE3,#E9D9C4)}
.pf{font-family:'Playfair Display',serif}
.step{position:absolute;left:70px;top:70px;background:#5A3A22;color:#F6EEE3;font-weight:700;font-size:26px;letter-spacing:5px;padding:10px 26px;border-radius:40px}
.pg{position:absolute;right:70px;top:76px;font-weight:700;font-size:24px;color:#9C7556;letter-spacing:3px}
.h{position:absolute;left:70px;top:150px;width:940px}
.h .k{font-size:34px;font-weight:600;color:#9C7556}
.h .t{font-size:104px;font-weight:900;line-height:1;color:#3B2416;margin-top:6px}
.h .t em{font-style:italic;color:#A0623A}
.stage{position:absolute;left:70px;top:420px;width:940px;height:470px;border-radius:40px;background:radial-gradient(ellipse at 50% 60%,#FFFFFF 0,#F7EFE4 55%,#EBDCC8 100%);box-shadow:0 20px 50px rgba(90,58,34,.18)}
.stage img{position:absolute;left:50%;top:52%;transform:translate(-50%,-50%);filter:drop-shadow(0 22px 24px rgba(60,35,15,.28))}
.pts{position:absolute;left:70px;top:920px;width:940px;display:flex;flex-direction:column;gap:14px}
.pt{background:#FFFBF5;border-radius:22px;padding:18px 26px;display:flex;align-items:center;gap:20px;font-size:31px;font-weight:600;box-shadow:0 8px 20px rgba(90,58,34,.10)}
.pt i{flex:none;width:46px;height:46px;border-radius:50%;background:#A0623A;color:#fff;font-style:normal;font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center}
.tray{position:absolute;left:70px;bottom:46px;width:940px;height:118px;border-radius:24px;background:#5A3A22;display:flex;align-items:center;padding:0 24px;gap:14px}
.tray .lb{color:#F2D8B8;font-weight:700;font-size:20px;letter-spacing:3px;width:120px;line-height:1.2}
.tray .s{flex:1;height:92px;border-radius:16px;background:#F6EEE3;display:flex;align-items:center;justify-content:center;position:relative}
.tray .s img{max-height:80px;max-width:92%}
.tray .s.off{background:rgba(246,238,227,.15);border:2px dashed rgba(246,238,227,.4)}
.tray .s.off span{color:rgba(246,238,227,.55);font-size:34px;font-weight:700}
.tray .s.new{box-shadow:0 0 0 4px #E8B07A}
'''
PRODS = [('f1-group.png', 'Shake F1'), ('pc-0106.png', 'Teamix'), ('pc-0006.png', 'Aloe'),
         ('pc-0065.png', 'Fish Oil'), ('pc-0242.png', 'F3'), ('pc-2864.png', 'Fibre')]

def tray(n):
    cells = ''
    for i, (im, nm) in enumerate(PRODS):
        if i < n:
            cells += f'<div class="s{" new" if i == n - 1 else ""}"><img src="{IMG}{im}" alt="{nm}"></div>'
        else:
            cells += '<div class="s off"><span>+</span></div>'
    return f'<div class="tray"><div class="lb">SET<br>ANDA</div>{cells}</div>'

def frame(n, body):
    open(os.path.join(OUT, f's-{n:02d}.html'), 'w').write(
        f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body><div class="poster">{body}</div></body></html>')

# 1 cover
thumbs = ''.join(f'<div style="width:136px;height:140px;border-radius:22px;background:#FFFBF5;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(90,58,34,.12)"><img src="{IMG}{im}" style="max-width:88%;max-height:84%"></div>' for im, _ in PRODS)
frame(1, f'''
<div style="position:absolute;right:-60px;bottom:0;width:600px;height:1240px;border-radius:300px 320px 0 0;background:linear-gradient(180deg,#D9B994,#B98B62)"></div>
<img src="img/coach-cut.png" style="position:absolute;right:40px;bottom:0;height:1180px;filter:drop-shadow(0 20px 30px rgba(60,35,15,.3))">
<div style="position:absolute;left:60px;top:80px;width:440px">
 <div style="display:inline-block;background:#5A3A22;color:#F6EEE3;font-weight:700;font-size:24px;letter-spacing:5px;padding:10px 24px;border-radius:40px">SWIPE ➜</div>
 <div class="pf" style="font-size:84px;font-weight:900;line-height:1;margin-top:30px">Bina <em style="color:#A0623A">set</em> anda</div>
 <div class="pf" style="font-size:58px;font-weight:800;line-height:1.05;margin-top:14px;color:#5A3A22">satu demi satu</div>
 <div style="font-size:28px;font-weight:600;line-height:1.4;margin-top:24px;color:#6E4A31">Mula dengan shake, kemudian tambah satu produk setiap langkah.</div>
</div>
<div style="position:absolute;left:60px;top:760px;width:440px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px">{thumbs}</div>
''')

STEPS = [
 ('Kalau anda ambil', '<em>Shake F1</em>', 'f1-group.png', 'height:330px', ['Gantikan 2 hidangan sehari dengan shake', 'Hidangan seimbang dengan kalori terkawal']),
 ('Kalau anda tambah', '+ <em>Teamix</em>', 'pc-0106.png', 'height:380px', ['Mudahkan anda minum air setiap hari', 'Hanya 6 kalori sehidangan']),
 ('Kalau anda tambah', '+ <em>Aloe</em>', 'pc-0006.png', 'height:420px', ['Sokong penghadaman', 'Campur dalam air, mudah diminum']),
 ('Kalau anda tambah', '+ <em>Fish Oil</em>', 'pc-0065.png', 'height:360px', ['Tambah lemak baik dalam diet', 'Mengandungi EPA &amp; DHA']),
 ('Kalau anda tambah', '+ <em>F3 Protein</em>', 'pc-0242.png', 'height:300px', ['Tambah protein dalam diet harian', 'Campur terus dalam shake anda']),
 ('Bila anda tambah', '+ <em>Fibre</em>', 'pc-2864.png', 'height:300px', ['Tambah serat dalam pemakanan harian', '5g serat sehidangan']),
]
for k, (kk, t, im, st, pts) in enumerate(STEPS):
    n = k + 1
    p = ''.join(f'<div class="pt"><i>✓</i>{x}</div>' for x in pts)
    frame(n + 1, f'''<div class="step">LANGKAH {n}</div><div class="pg">{n} / 6</div>
<div class="h"><div class="k">{kk}</div><div class="t pf">{t}</div></div>
<div class="stage"><img src="{IMG}{im}" style="{st};max-width:86%"></div>
<div class="pts">{p}</div>{tray(n)}''')

# 8 tahniah
grid = ''.join(f'<div style="background:#FFFBF5;border-radius:24px;height:230px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding:14px;box-shadow:0 10px 24px rgba(90,58,34,.12)"><img src="{IMG}{im}" style="max-height:160px;max-width:90%"><div style="font-weight:700;font-size:22px;margin-top:8px;color:#5A3A22">{nm}</div></div>' for im, nm in PRODS)
frame(8, f'''
<div style="position:absolute;left:70px;top:80px;width:620px">
 <div style="display:inline-block;background:#A0623A;color:#fff;font-weight:700;font-size:24px;letter-spacing:5px;padding:10px 24px;border-radius:40px">LENGKAP! 🎉</div>
 <div class="pf" style="font-size:110px;font-weight:900;line-height:1;margin-top:24px">Tahniah!</div>
 <div style="font-size:34px;font-weight:600;line-height:1.35;margin-top:20px;color:#5A3A22">Anda dah dapat <b style="color:#A0623A">satu set lengkap</b> untuk perjalanan pengurusan berat badan anda.</div>
</div>
<img src="img/coach-cut.png" style="position:absolute;right:10px;top:40px;height:560px;filter:drop-shadow(0 16px 24px rgba(60,35,15,.3))">
<div style="position:absolute;left:70px;top:620px;width:940px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px">{grid}</div>
<div style="position:absolute;left:70px;bottom:60px;width:940px;background:#5A3A22;color:#F6EEE3;border-radius:28px;padding:28px 34px;text-align:center">
 <div style="font-size:34px;font-weight:700">Nak join program saya?</div>
 <div style="font-size:28px;font-weight:500;margin-top:6px">DM atau komen <b style="color:#F2C48D">CANTIK</b> untuk saya bantu anda</div>
</div>''')
print('ok')
