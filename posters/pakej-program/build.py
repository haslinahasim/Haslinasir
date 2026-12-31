# 3 poster pakej program TPFM (Percubaan RM259, Turun Lemak RM459, Lengkap RM859) - 1080x1620.
# Program = tumpuan utama; produk kecil di bawah. Setiap pakej warna latar berbeza.
import os
OUT = os.path.dirname(os.path.abspath(__file__))
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Oswald:wght@500;600;700&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
Y = '#FFC21A'

ITEMS = [
 ('SET NUTRISI', 'Ganti sarapan &amp; makan malam (ikut pakej).'),
 ('E-BOOK PELAN PEMAKANAN', 'Video masakan. Masih boleh makan nasi &amp; makan luar.'),
 ('APLIKASI SENAMAN', 'Nak buat boleh, tak nak buat pun boleh.'),
 ('KELAS SETIAP MALAM', 'Topik diet &amp; kesihatan dalam WhatsApp.'),
 ('HADIAH 3 TERBAIK', 'Untuk 3 peserta turun paling banyak. Ada papan markah.'),
 ('JAMINAN WANG KEMBALI', 'Tak turun langsung walau ikut semua arahan.'),
]
SHAKER = '<img src="img/shaker.png" style="height:{h}px">'
def prod(src, h): return f'<img src="img/{src}" style="height:{h}px">'

def poster(name, bg, band, card, title, turun, tag, price, sub, products, nutri, bonus=False):
    css = f'''*{{margin:0;padding:0;box-sizing:border-box}}
.poster{{width:1080px;height:1620px;position:relative;overflow:hidden;background:{bg};font-family:Poppins,sans-serif;color:#fff}}
.bb{{font-family:'Bebas Neue',sans-serif;letter-spacing:1px;line-height:.92}}.os{{font-family:Oswald,sans-serif}}.y{{color:{Y}}}
.box{{border:2px solid {Y};border-radius:22px;background:rgba(0,0,0,.28)}}
.band{{background:linear-gradient(90deg,transparent,{band} 10%,{band} 90%,transparent);text-align:center}}
.it{{display:flex;gap:18px;align-items:center;padding:16px 20px;border-radius:20px;background:{card};border:1.5px solid rgba(255,194,26,.45)}}
.n{{flex:none;width:62px;height:62px;border-radius:50%;background:{Y};color:#111;font-family:'Bebas Neue';font-size:46px;display:flex;align-items:center;justify-content:center;padding-top:4px}}
.it b{{display:block;font-family:Oswald;font-weight:700;font-size:31px;line-height:1.1;color:{Y};letter-spacing:.5px}}
.it span{{display:block;font-size:25px;line-height:1.35;color:#f2f2f2;margin-top:4px}}
.pr img{{filter:drop-shadow(0 6px 8px rgba(0,0,0,.55))}}'''
    items = ''.join(f'<div class="it"><div class="n">{i+1}</div><div><b>{t}</b><span>{d}</span></div></div>' for i, (t, d) in enumerate(ITEMS))
    html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{css}</style></head><body><div class="poster">
<div style="position:absolute;left:36px;top:30px;width:330px;height:270px;background:#fff;border-radius:28px;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 30px rgba(0,0,0,.45)"><img src="img/logo-program.png" style="width:300px"></div>
<img src="img/logo-wdt.png" style="position:absolute;right:40px;top:36px;height:70px">
<div style="position:absolute;left:390px;right:36px;top:120px;text-align:center">
 <div class="os" style="font-weight:600;font-size:38px;color:#eee">CARA TERPANTAS UNTUK</div>
 <div class="bb y" style="font-size:{title[1]}px;margin-top:6px">{title[0]}</div></div>
<div class="band" style="position:absolute;left:0;right:0;top:330px;padding:8px 0"><div class="bb" style="font-size:66px">{turun}</div></div>
<div class="os" style="position:absolute;left:0;right:0;top:418px;text-align:center;font-size:27px;font-weight:600;letter-spacing:3px;color:#ddd">— SECARA PURATA —</div>

<div class="box" style="position:absolute;left:40px;right:40px;top:478px;height:176px;display:flex;align-items:center;padding:0 40px;gap:30px">
 <div style="flex:none"><div class="bb" style="background:{band};display:inline-block;padding:6px 22px;border-radius:10px;font-size:40px">{tag}</div>
  <div class="os" style="font-size:28px;font-weight:600;margin-top:12px;letter-spacing:1px">{sub}</div></div>
 <div class="bb" style="margin-left:auto;font-size:160px"><span style="font-size:80px">RM</span> <span class="y">{price}</span></div></div>

{'<div class="os" style="position:absolute;left:70px;top:454px;background:#FFC21A;color:#111;font-weight:700;font-size:25px;padding:6px 20px;border-radius:30px;box-shadow:0 6px 14px rgba(0,0,0,.4)">🎁 PERCUMA AKTIVASI AHLI</div>' if bonus else ''}
<div class="band" style="position:absolute;left:0;right:0;top:684px;padding:8px 0"><div class="bb" style="font-size:54px">PESERTA DAPAT PELBAGAI BIMBINGAN PREMIUM</div></div>
<div class="os" style="position:absolute;left:0;right:0;top:762px;text-align:center;font-size:27px;font-weight:500;color:#eee">+ Bimbingan berkumpulan &amp; bimbingan individu 1-ke-1 <span class="y" style="font-weight:700">PERCUMA</span></div>
<div style="position:absolute;left:40px;right:40px;top:812px;display:grid;grid-template-columns:1fr 1fr;gap:16px">{items}</div>

<div style="position:absolute;left:40px;right:40px;top:1262px;height:118px;display:flex;align-items:center;gap:20px;border-top:1px solid rgba(255,255,255,.18);border-bottom:1px solid rgba(255,255,255,.18)">
 <div class="os" style="font-size:28px;line-height:1.3;font-weight:500;flex:1">TERMASUK SET NUTRISI<br><span class="y" style="font-weight:700">{nutri}</span> · sarapan + makan malam</div>
 <div class="pr" style="display:flex;align-items:flex-end;gap:12px;height:110px">{products}</div></div>

<div class="box" style="position:absolute;left:40px;top:1404px;width:500px;height:150px;padding:12px 20px;text-align:center">
 <div class="bb y" style="font-size:38px">PILIHAN INTAKE</div>
 <div style="display:flex;justify-content:center;align-items:center;gap:18px;margin-top:6px">
  <div style="background:#fff;color:#111;border-radius:12px;width:110px;overflow:hidden"><div style="background:#C8102E;height:12px"></div><div class="bb" style="font-size:54px;padding-top:6px">2 <span style="font-size:24px">HB</span></div></div>
  <div class="bb" style="font-size:32px">ATAU</div>
  <div style="background:#fff;color:#111;border-radius:12px;width:130px;overflow:hidden"><div style="background:#C8102E;height:12px"></div><div class="bb" style="font-size:54px;padding-top:6px">17 <span style="font-size:24px">HB</span></div></div>
  <div class="os" style="font-size:22px;font-weight:600;line-height:1.2;text-align:left">SETIAP<br>BULAN</div></div></div>
<div style="position:absolute;left:570px;right:40px;top:1404px;height:150px;display:flex;flex-direction:column;justify-content:center">
 <div class="os" style="font-size:27px;font-weight:600;line-height:1.15">ADAKAH ANDA BERANI<br>MENYAHUT CABARAN?</div>
 <div class="bb y" style="font-size:82px;margin-top:4px">DAFTAR SEGERA!</div></div>
<div class="os" style="position:absolute;left:40px;right:40px;bottom:14px;display:flex;justify-content:space-around;font-size:23px;font-weight:500;padding-top:8px;color:#ddd">
 <span>🏆 LEBIH FOKUS · LEBIH TERATUR</span><span>🏃 LEBIH SIHAT · LEBIH BERTENAGA</span><span>🛡️ LEBIH YAKIN · LEBIH HEBAT</span></div>
</div></body></html>'''
    open(os.path.join(OUT, name + '.html'), 'w').write(html)

F1 = 'pc-4470.png'; F1C = 'pc-4468.png'
poster('pakej-trial-259', 'radial-gradient(ellipse at 50% 25%,#2a2a2a 0,#0a0a0a 70%)', '#C8102E', 'rgba(255,255,255,.06)',
       ('TURUN BERAT!', 140), 'TURUN <span class="y">2 KG</span> SEBULAN', 'PAKEJ PERCUBAAN', '259', 'CUBA DULU, RASA SENDIRI',
       SHAKER.format(h=86) + prod(F1, 96), '1 item')
poster('pakej-fatloss-459', 'radial-gradient(ellipse at 50% 25%,#7a1020 0,#3a0610 75%)', '#111111', 'rgba(0,0,0,.30)',
       ('KURUS &amp; SIHAT!', 126), 'FOKUS TURUN <span class="y">3–4 KG</span> SEBULAN', 'PAKEJ TURUN LEMAK', '459', 'PROGRAM LENGKAP 21 HARI',
       SHAKER.format(h=86) + prod(F1, 96) + prod(F1C, 96), '2 item', bonus=True)
poster('pakej-lengkap-859', 'radial-gradient(ellipse at 50% 25%,#14406a 0,#071a33 75%)', '#C8102E', 'rgba(0,0,0,.28)',
       ('KURUS &amp; SIHAT!', 126), 'TURUN <span class="y">4–5 KG</span> SEBULAN', 'PAKEJ LENGKAP', '859', 'PROGRAM LENGKAP 21 HARI',
       prod(F1, 96) + prod(F1C, 96) + prod('pc-0006.png', 108) + '<img src="img/pc-0105.png" style="height:64px;margin-left:-10px">' + SHAKER.format(h=88), '4 item', bonus=True)
print('ok')
