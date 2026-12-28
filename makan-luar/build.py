# Overlay teks untuk video "makan kat luar tanpa rasa bersalah"
segs=[
 ("", "Makan kat luar <em>tanpa rasa bersalah?</em> 🍽️", "Senang je, ikut tips ni 👇", True),
 ("01", "Pilih bakar, rebus, kukus atau sup", "Goreng &amp; bersantan: sekali-sekala", False),
 ("02", "Separuh pinggan: sayur dulu 🥬", "", False),
 ("03", "Nasi secukupnya", "± segenggam je", False),
 ("04", "Wajib ada protein", "Ayam · ikan · telur · tauhu", False),
 ("05", "Kuah sikit, atau minta asing", "", False),
 ("06", "Air kosong / teh O kosong", "Jimat gula, jimat duit!", False),
 ("07", "Makan perlahan-lahan", "Berhenti bila dah cukup kenyang", False),
 ("", "1 kali makan luar <em>tak rosakkan</em> progress", "Yang penting: KONSISTEN 💪", True),
 ("", "Nak join program saya?", "DM atau komen <b>“CANTIK”</b> 🤎", True),
]
CSS="""@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,800;0,900;1,800&family=Poppins:wght@500;600;700&display=block');
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent;font-family:Poppins;font-variant-numeric:lining-nums}
.card{position:absolute;left:70px;right:70px;top:1040px;background:rgba(251,246,238,.94);border-radius:44px;padding:40px 50px 44px;box-shadow:0 18px 50px rgba(0,0,0,.35);color:#4A3426;display:flex;gap:34px;align-items:center}
.num{font-family:'Playfair Display';font-style:italic;font-weight:800;font-size:150px;line-height:.85;color:#B5713F}
.t{font-family:'Playfair Display';font-weight:900;font-size:68px;line-height:1.1}
.t em{color:#B5713F;font-style:italic}
.s{font-size:40px;font-weight:600;color:#7A5A42;margin-top:16px}
.s b{color:#B5713F}
.big .t{font-size:78px}.big{text-align:center;justify-content:center}
.tag{position:absolute;left:0;right:0;top:960px;text-align:center}
.tag span{background:#B5713F;color:#FFF8F0;font-size:34px;font-weight:600;padding:10px 30px;border-radius:999px}
"""
for i,(n,t,s,big) in enumerate(segs):
    num=f'<div class="num">{n}</div>' if n else ''
    sub=f'<div class="s">{s}</div>' if s else ''
    tag='<div class="tag"><span>Tips makan kat luar</span></div>' if n else ''
    html=f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{tag}<div class="card{" big" if big else ""}">{num}<div><div class="t">{t}</div>{sub}</div></div></body></html>'
    open(f'ov-{i:02d}.html','w').write(html)
