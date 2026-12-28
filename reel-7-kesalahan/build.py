# Generates slide HTML for the "7 kesalahan" reel (earthy cream/brown theme).
import html
HANDLE = "@coach_haslina.nasir"
points = [
 ("Makan terlalu sedikit", "Cara lama “makan kurang + exercise” selalunya tak jalan lagi. Badan kurang tenaga & otot makin susut."),
 ("Kurang protein", "Protein bantu kekalkan otot yang makin berkurang. Sasar ±1.2–1.6 g per kg berat badan sehari."),
 ("Kardio je, skip latihan kekuatan", "Otot bakar lebih tenaga dari lemak. Buat latihan beban 2–3x seminggu."),
 ("Diet ekstrem, buang terus kumpulan makanan", "Kajian: kawal porsi lebih berkesan berbanding pantang terus satu-satu jenis makanan."),
 ("Kurang sayur & serat, banyak gula", "Diet tinggi sayur, buah & bijirin penuh bantu kawal kenaikan berat badan."),
 ("Kurang tidur", "Kurang tidur = lebih banyak snek & hormon lapar naik. Sasar 7–8 jam semalam."),
 ("Abaikan stres", "Kortisol tinggi dikaitkan dengan lemak perut, selera bertambah & otot susut."),
]
CSS = """@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,800;0,900;1,600;1,700&family=Poppins:wght@400;500;600;700&display=block');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;color:#4A3426}
body{background:#F6EFE6}
.wrap{position:relative;height:100%;display:flex;flex-direction:column;justify-content:center;padding:0 100px}
.frame{position:absolute;inset:50px;border:2px solid #D9C4AC;border-radius:40px;pointer-events:none}
.blob{position:absolute;border-radius:50%;background:#EADBC8}
.b1{width:620px;height:620px;top:-180px;right:-200px}
.b2{width:420px;height:420px;bottom:-140px;left:-160px;background:#E4CFB6}
.handle{position:absolute;bottom:130px;left:0;right:0;text-align:center;font-size:38px;font-weight:600;color:#8A6A52;letter-spacing:1px}
.kicker{align-self:flex-start;background:#B5713F;color:#FFF8F0;font-size:40px;font-weight:600;padding:14px 36px;border-radius:999px;margin-bottom:56px;position:relative}
.serif{font-family:'Playfair Display',serif}
h1{font-family:'Playfair Display',serif;font-weight:900;font-size:112px;line-height:1.02;position:relative}
h1 em{font-style:italic;font-weight:700;color:#B5713F}
.big7{font-size:210px;color:#B5713F;line-height:.9}
.sub{font-size:52px;font-weight:500;margin-top:50px;line-height:1.35;position:relative;color:#6B4F3A}
.num{font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:300px;line-height:.8;color:#C98B5E;position:relative}
.label{font-size:36px;font-weight:600;letter-spacing:8px;text-transform:uppercase;color:#A27C5E;margin:40px 0 24px;position:relative}
h2{font-family:'Playfair Display',serif;font-size:92px;font-weight:800;line-height:1.08;position:relative}
.desc{font-size:48px;line-height:1.5;margin-top:56px;background:#FFFBF5;padding:48px 54px;border-radius:36px;box-shadow:0 14px 40px rgba(107,79,58,.12);position:relative;border-left:12px solid #B5713F}
.center{text-align:center;align-items:center}
.icons{display:flex;gap:80px;justify-content:center;margin-top:80px;position:relative}
.ic{display:flex;flex-direction:column;align-items:center;gap:22px;font-size:44px;font-weight:700;letter-spacing:4px}
.ic div{width:200px;height:200px;border-radius:50%;background:#B5713F;display:flex;align-items:center;justify-content:center;box-shadow:0 14px 34px rgba(181,113,63,.35)}
.ic svg{width:96px;height:96px}
.cantik{font-family:"Playfair Display",serif;font-style:italic;font-weight:700;font-size:200px;color:#B5713F;line-height:1.1;margin-top:10px;position:relative;letter-spacing:4px}
.photo{position:absolute;left:0;right:0;top:0;height:1150px;background:url(coach.jpg) -230px -700px/1700px auto no-repeat}
.fade{position:absolute;left:0;right:0;top:800px;height:360px;background:linear-gradient(to bottom,rgba(246,239,230,0),#F6EFE6)}
.covertxt{position:absolute;left:100px;right:100px;top:1020px;display:flex;flex-direction:column}
.covertxt .kicker{margin-bottom:30px}
.portrait{width:340px;height:340px;border-radius:50%;background:url(coach.jpg) 44% 50%/900px auto;background-size:1300px auto;background-position:-402px -760px;border:10px solid #FFFBF5;box-shadow:0 16px 40px rgba(107,79,58,.25);position:relative}
.btn{margin-top:80px;background:#4A3426;color:#FFF8F0;font-size:58px;font-weight:700;padding:38px 90px;border-radius:999px;position:relative;letter-spacing:2px}
"""
def page(body, center=False):
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="wrap{" center" if center else ""}"><div class="blob b1"></div><div class="blob b2"></div><div class="frame"></div>{body}<div class="handle">{HANDLE}</div></div></body></html>'

slides = []
slides.append(page('<style>.frame,.b1{display:none}</style><div class="photo"></div><div class="fade"></div><div class="covertxt"><div class="kicker">Umur 35+? Baca ni</div><h1 style="font-size:92px"><span class="big7" style="font-size:140px">7</span> Kesalahan Wanita <em>Premenopause</em> Berdiet</h1><div class="sub" style="margin-top:30px;font-size:46px">Penyebab perut buncit<br>&amp; peha besar</div></div>'))
for i,(t,d) in enumerate(points,1):
    slides.append(page(f'<div class="num">0{i}</div><div class="label">Kesalahan #{i}</div><h2>{html.escape(t)}</h2><div class="desc">{html.escape(d)}</div>'))
save = '<svg viewBox="0 0 24 24" fill="none" stroke="#FFF8F0" stroke-width="2.2" stroke-linejoin="round"><path d="M6 3h12v18l-6-4-6 4z"/></svg>'
share = '<svg viewBox="0 0 24 24" fill="none" stroke="#FFF8F0" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"><path d="M22 2L11 13M22 2l-7 20-4-9-9-4z"/></svg>'
slides.append(page(f'<h1 style="font-size:120px">Info ni <em>bermanfaat?</em></h1><div class="icons"><div class="ic"><div>{save}</div>SAVE</div><div class="ic"><div>{share}</div>SHARE</div></div><div class="sub">Save untuk rujukan &amp;<br>tag kawan yang perlu tahu</div>', center=True))
chat = '<svg viewBox="0 0 24 24" fill="none" stroke="#FFF8F0" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" style="width:64px;height:64px"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>'
slides.append(page(f'<div class="portrait"></div><div class="kicker" style="align-self:center;margin-top:40px">Nak join program saya?</div><h1 style="font-size:130px">DM atau<br>komen</h1><div class="cantik">CANTIK</div><div class="sub">untuk saya bantu anda 🤎</div><div class="btn" style="display:flex;align-items:center;gap:24px">{chat} DM “CANTIK”</div>', center=True))
for n,s in enumerate(slides):
    open(f'slide-{n:02d}.html','w').write(s)
print(len(slides))
