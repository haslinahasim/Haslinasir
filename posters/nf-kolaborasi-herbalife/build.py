# NF slide 14-20: "Kenapa WDT berkolaborasi dengan Herbalife?" redesigned, 1920x1080 (rendered 2x -> 4K).
import os
OUT = os.path.dirname(os.path.abspath(__file__))
HEAD = ('<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8">'
        '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Montserrat:wght@500;600;700;800;900&display=swap" rel="stylesheet">')
CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:'Montserrat',Arial,sans-serif;color:#fff}
.poster{width:1920px;height:1080px;position:relative;overflow:hidden;background:linear-gradient(rgba(8,2,3,.55),rgba(8,2,3,.55)),#000 url(img/bg.jpg) center/cover no-repeat}
.lw{position:absolute;left:56px;bottom:40px;height:70px;mix-blend-mode:screen}
.lh{position:absolute;right:56px;bottom:52px;height:44px;mix-blend-mode:screen}
.kick{color:#F5C242;font-weight:800;font-size:22px;letter-spacing:8px}
.t{font-family:Anton,sans-serif;font-weight:400;line-height:1.02;text-transform:uppercase;letter-spacing:1px}
.t em{font-style:normal;color:#F5C242}
.card{background:#fff;color:#1b1b1d;border-radius:24px;box-shadow:0 18px 40px rgba(0,0,0,.55);overflow:hidden}
.dark{background:linear-gradient(160deg,rgba(70,10,12,.92),rgba(18,4,5,.94));border:2px solid #E8B84A;border-radius:24px;box-shadow:0 18px 40px rgba(0,0,0,.55)}
.num{flex:none;width:58px;height:58px;border-radius:50%;background:#C8161D;color:#fff;font-weight:900;font-size:30px;display:flex;align-items:center;justify-content:center;border:3px solid #F5C242}
.src{position:absolute;left:56px;right:420px;bottom:126px;font-size:16px;color:#c9b9b9;line-height:1.4}
'''
def page(n, body, logos=True):
    lg = '<img class="lw" src="img/logo-wdt.jpg"><img class="lh" src="img/logo-hl.jpg">' if logos else ''
    open(os.path.join(OUT, f'slide-{n}.html'), 'w').write(
        HEAD + f'<style>{CSS}</style></head><body><div class="poster">{body}{lg}</div></body></html>')

def head(t, kick='KENAPA WDT × HERBALIFE', top=56):
    return (f'<div style="position:absolute;left:56px;top:{top}px"><div class="kick">{kick}</div>'
            f'<div class="t" style="font-size:84px;margin-top:8px">{t}</div></div>')

# 1 Cover
page(1, '''
<div style="position:absolute;left:110px;top:110px;width:900px">
 <div style="display:inline-block;background:#F5C242;color:#2a1300;font-weight:900;font-size:30px;letter-spacing:6px;padding:10px 28px;border-radius:40px">SEGMEN KEDUA</div>
 <div class="t" style="font-size:190px;color:#F5C242;margin-top:18px">#2ND<br>SEGMENT</div>
 <div style="width:140px;height:8px;background:#C8161D;border-radius:4px;margin:34px 0 30px"></div>
 <div class="t" style="font-size:80px">Kenapa WDT<br>berkolaborasi dengan<br><em>Herbalife?</em></div>
</div>
<div class="card" style="position:absolute;right:120px;top:170px;width:700px;height:700px;border-radius:50%;display:flex;align-items:center;justify-content:center;border:10px solid #F5C242">
 <div style="text-align:center;color:#1F6B34;font-weight:900;line-height:.95">
  <div style="font-size:30px;letter-spacing:10px;color:#4E9A3A;font-weight:800">HERBALIFE</div>
  <div style="font-size:112px;letter-spacing:-2px;margin-top:22px">WEIGHT</div>
  <div style="font-size:74px;letter-spacing:-1px;margin-top:6px">MANAGEMENT</div>
  <div style="display:inline-block;background:#1F6B34;color:#fff;font-size:42px;font-weight:700;letter-spacing:6px;padding:12px 40px;border-radius:14px;margin-top:22px">PROGRAM</div>
 </div>
</div>''')

# 2 Herbalife #1
pts = ['Beroperasi di <b>lebih 90 negara</b>',
       'Peneraju global dalam nutrisi &amp; peluang keusahawanan selama <b>lebih 40 tahun</b>',
       'Disokong pasukan <b>saintis, doktor &amp; pemegang PhD</b> bertaraf global',
       'Produk nutrisi berasaskan sains, hanya melalui <b>pengedar bebas terlatih</b>']
li = ''.join(f'<div style="display:flex;gap:22px;align-items:flex-start;margin-top:26px"><div class="num" style="width:50px;height:50px;font-size:26px">✓</div>'
             f'<div style="font-size:34px;font-weight:600;line-height:1.3;padding-top:4px">{p}</div></div>' for p in pts)
page(2, head('Jenama <em>#1</em> dalam gaya hidup<br>aktif &amp; nutrisi') + f'''
<div style="position:absolute;left:56px;top:300px;width:930px">{li}</div>
<div class="card" style="position:absolute;right:56px;top:290px;width:820px;height:520px;border:6px solid #F5C242">
 <img src="img/komuniti.jpg" style="width:100%;height:100%;object-fit:cover"></div>
<div class="src">Sumber: Euromonitor International Limited; Consumer Health 2023ed. Nutrisi aktif &amp; gaya hidup = pengurusan berat badan &amp; kesejahteraan, nutrisi sukan, serta vitamin &amp; suplemen diet; gabungan peratusan bahagian RSP GBO, data 2022.</div>''')

# 3 Proses kualiti
steps = [('Ujian selepas penanaman &amp; penuaian', 'q1'), ('Ujian bahan mentah', 'q2'), ('Ujian selepas sebati', 'q3'),
         ('Ujian selepas pengangkutan', 'q4'), ('Ujian selepas pembungkusan', 'q5')]
cards = ''
for i, (s, im) in enumerate(steps):
    x = 56 + i * 366
    cards += (f'<div class="card" style="position:absolute;left:{x}px;top:330px;width:342px;height:560px;display:flex;flex-direction:column">'
              f'<img src="img/{im}.jpg" style="width:100%;height:330px;object-fit:cover">'
              f'<div style="padding:22px 22px;flex:1;display:flex;flex-direction:column;gap:14px"><div class="num">{i+1}</div>'
              f'<div style="font-size:30px;font-weight:800;line-height:1.2">{s}</div></div></div>')
    if i < 4:
        cards += f'<div style="position:absolute;left:{x+342-6}px;top:585px;width:36px;text-align:center;color:#F5C242;font-size:40px;font-weight:900;z-index:2">›</div>'
page(3, head('Proses <em>kualiti saintifik</em>') +
     '<div style="position:absolute;left:56px;top:230px;font-size:32px;font-weight:600;color:#eee">5 peringkat ujian, dari ladang sampai ke tangan anda</div>' + cards)

# 4 Pakar
boards = [('Nutrition Advisory Board', 'Lembaga Penasihat Nutrisi', 27, 'nab'),
          ('Outer Nutrition Advisory Board', 'Lembaga Penasihat Nutrisi Luaran', 6, 'onab'),
          ('Dietetic Advisory Board', 'Lembaga Penasihat Dietetik', 23, 'dab'),
          ('Fitness Advisory Board', 'Lembaga Penasihat Kecergasan', 18, 'fab')]
bc = ''
for i, (en, ms, n, im) in enumerate(boards):
    x = 56 + (i % 2) * 914; y = 240 + (i // 2) * 370
    bc += (f'<div class="card" style="position:absolute;left:{x}px;top:{y}px;width:894px;height:350px;display:flex">'
           f'<div style="flex:0 0 300px;background:#C8161D;color:#fff;padding:28px 26px;display:flex;flex-direction:column;justify-content:center">'
           f'<div class="t" style="font-size:96px;color:#F5C242">{n}</div><div style="font-size:24px;font-weight:800">PAKAR</div>'
           f'<div style="font-size:23px;font-weight:700;margin-top:16px;line-height:1.25">{ms}</div></div>'
           f'<div style="flex:1;display:flex;flex-direction:column"><div style="padding:16px 22px 8px;font-weight:900;font-size:25px">{en}</div>'
           f'<div style="flex:1;padding:0 14px 14px"><img src="img/ex-{im}.jpg" style="width:100%;height:100%;object-fit:contain"></div></div></div>')
page(4, head('Disokong <em>pakar bertaraf dunia</em>', 'EXCELLENCE IN SCIENCE') + bc)

# 5 Atlet
stats = [('150+', 'Atlet &amp; pasukan'), ('40+', 'Jenis sukan'), ('5', 'Jawatankuasa Olimpik Kebangsaan')]
st = ''.join(f'<div class="dark" style="flex:1;padding:22px 20px;text-align:center"><div class="t" style="font-size:86px;color:#F5C242">{a}</div>'
             f'<div style="font-size:23px;font-weight:700;margin-top:6px;line-height:1.2">{b}</div></div>' for a, b in stats)
page(5, head('Atlet di <em>Olimpik Paris 2024</em>', 'MEMBANTU ATLET MENANG DI SELURUH DUNIA') + f'''
<div class="card" style="position:absolute;left:56px;top:250px;width:860px;padding:28px 32px;display:flex;gap:26px;align-items:center">
 <img src="img/india.jpg" style="width:170px;height:250px;object-fit:cover;object-position:top;border-radius:12px;border:1px solid #ddd">
 <div><div style="font-weight:800;font-size:20px;letter-spacing:3px;color:#C8161D">RAKAN NUTRISI RASMI</div>
 <div style="font-weight:900;font-size:40px;line-height:1.15;margin-top:6px">Team India, Sukan Olimpik Paris 2024</div>
 <div style="font-size:25px;font-weight:600;margin-top:12px;color:#444;line-height:1.35">Kali ketiga berturut-turut Herbalife menjadi rakan nutrisi rasmi Team India di Sukan Olimpik Musim Panas.</div></div></div>
<div style="position:absolute;left:56px;top:620px;width:860px;display:flex;gap:18px">{st}</div>
<div class="card" style="position:absolute;right:56px;top:200px;width:900px;height:500px;border:6px solid #F5C242">
 <img src="img/kunlavut.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 30%"></div>
<div style="position:absolute;right:56px;top:720px;width:900px;display:flex;gap:18px">
 <div class="card" style="flex:1.3;height:210px"><img src="img/kunlavut2.jpg" style="width:100%;height:100%;object-fit:cover"></div>
 <div class="card" style="flex:1;height:210px"><img src="img/bola.jpg" style="width:100%;height:100%;object-fit:cover"></div></div>
<div style="position:absolute;right:76px;top:640px;background:#F5C242;color:#2a1300;font-weight:900;font-size:22px;padding:8px 18px;border-radius:12px">Kunlavut Vitidsarn · Perak, Badminton Perseorangan Lelaki</div>''')

# 6 Anugerah
page(6, '''
<div style="position:absolute;inset:0;background:url(img/anugerah.jpg) center/cover"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:170px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.85))"></div>
<div class="dark" style="background:rgba(70,10,12,.86);backdrop-filter:blur(2px);position:absolute;left:510px;top:170px;width:900px;height:680px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
 <div class="kick">PENGIKTIRAFAN</div>
 <div class="t" style="font-size:280px;color:#F5C242;line-height:1">174</div>
 <div class="t" style="font-size:78px">Anugerah kecemerlangan</div>
 <div style="font-size:40px;font-weight:700;margin-top:14px">di Asia Pasifik (2015 – 2024)*</div>
 <div style="font-size:20px;color:#d8c8c8;margin-top:22px">*Setakat April 2024</div>
</div>''')
print('ok')
