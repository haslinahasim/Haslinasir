# Generates slide HTML for the "7 kesalahan" reel. Run, then render with Playwright.
import html
HANDLE = "@coach_haslina.nasir"
points = [
 ("Makan terlalu sedikit / skip makan", "Badan masuk mod jimat tenaga. Otot susut, metabolisme makin perlahan."),
 ("Kurang protein", "Selepas 40, otot susut lebih cepat. Pastikan ada protein setiap kali makan."),
 ("Kardio je, tak buat latihan kekuatan", "Otot bantu bakar kalori walaupun rehat. Buat latihan beban 2–3x seminggu."),
 ("Banyak gula & karbo ringkas", "Air manis, kuih & nasi berlebihan naikkan insulin. Lemak mudah tersimpan di perut."),
 ("Kurang tidur", "Tidur kurang 7 jam naikkan hormon lapar & kortisol. Craving makin kuat."),
 ("Stres tak dikawal", "Kortisol tinggi berpanjangan dikaitkan dengan lemak di bahagian perut."),
 ("Masih diet cara umur 20-an", "Hormon estrogen berubah. Badan perlukan strategi baru: protein, serat, air & aktif."),
]
CSS = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;font-family:"Poppins","Montserrat","Helvetica Neue",Arial,sans-serif;color:#fff}
body{background:linear-gradient(160deg,#0f5132 0%,#14804a 50%,#7cc242 100%)}
.wrap{position:relative;height:100%;display:flex;flex-direction:column;justify-content:center;padding:0 100px}
.handle{position:absolute;bottom:200px;left:0;right:0;text-align:center;font-size:44px;font-weight:700;opacity:.95}
.kicker{display:inline-block;align-self:flex-start;background:#ffe14d;color:#0f3d24;font-size:44px;font-weight:800;padding:14px 34px;border-radius:999px;margin-bottom:50px}
h1{font-size:130px;font-weight:900;line-height:1;letter-spacing:-2px}
h1 span{color:#ffe14d}
.sub{font-size:62px;font-weight:600;margin-top:46px;line-height:1.25}
.num{font-size:330px;font-weight:900;line-height:.85;color:#ffe14d;text-shadow:0 10px 30px rgba(0,0,0,.25)}
.label{font-size:42px;font-weight:700;letter-spacing:6px;text-transform:uppercase;opacity:.85;margin:20px 0 30px}
h2{font-size:96px;font-weight:900;line-height:1.05;letter-spacing:-1px}
.desc{font-size:54px;font-weight:500;line-height:1.4;margin-top:50px;background:rgba(0,0,0,.22);padding:44px 50px;border-radius:32px;border-left:12px solid #ffe14d}
.center{text-align:center;align-items:center}
.icons{display:flex;gap:60px;justify-content:center;margin-top:70px}
.ic{display:flex;flex-direction:column;align-items:center;gap:18px;font-size:46px;font-weight:800}
.ic div{width:190px;height:190px;border-radius:50%;background:#ffe14d;display:flex;align-items:center;justify-content:center}
.ic svg{width:96px;height:96px}
.note{font-size:30px;opacity:.75;position:absolute;bottom:120px;left:100px;right:100px;text-align:center}
"""
def page(body):
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="wrap">{body}<div class="handle">{HANDLE}</div></div></body></html>'

slides = []
slides.append(page('<div class="kicker">Umur 35+? Baca ni!</div><h1 style="font-size:104px"><span style="font-size:124px;white-space:nowrap">7 KESALAHAN</span><br>WANITA<br>PREMENOPAUSE<br>BERDIET</h1><div class="sub">Penyebab perut buncit<br>&amp; peha besar 😩</div>'))
for i,(t,d) in enumerate(points,1):
    slides.append(page(f'<div class="num">{i}</div><div class="label">Kesalahan #{i}</div><h2>{html.escape(t)}</h2><div class="desc">{html.escape(d)}</div>'))
save = '<svg viewBox="0 0 24 24" fill="none" stroke="#0f3d24" stroke-width="2.4" stroke-linejoin="round"><path d="M6 3h12v18l-6-4-6 4z"/></svg>'
share = '<svg viewBox="0 0 24 24" fill="none" stroke="#0f3d24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M22 2L11 13M22 2l-7 20-4-9-9-4z"/></svg>'
slides.append(page(f'<div class="center wrap" style="padding:0"><h1 style="font-size:120px">BERMANFAAT?</h1><div class="sub">Jangan scroll dulu!</div><div class="icons"><div class="ic"><div>{save}</div>SAVE</div><div class="ic"><div>{share}</div>SHARE</div></div><div class="sub" style="margin-top:70px">Tag kawan yang<br>perlu tahu info ini 👇</div></div>'))
for n,s in enumerate(slides):
    open(f'slide-{n:02d}.html','w').write(s)
print(len(slides))
