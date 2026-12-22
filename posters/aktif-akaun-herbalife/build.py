# Slide 52-57: Siapa suka diskaun / aktifkan akaun Herbalife Malaysia. 1920x1080, rendered 2x -> 4K.
# Fonts standardised: Anton (headings) + Montserrat (body), same as nf-kolaborasi-herbalife.
import os
OUT = os.path.dirname(os.path.abspath(__file__))
HEAD = ('<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8">'
        '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Montserrat:wght@500;600;700;800;900&display=swap" rel="stylesheet">')
CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:'Montserrat',Arial,sans-serif;color:#fff}
.poster{width:1920px;height:1080px;position:relative;overflow:hidden;background:linear-gradient(rgba(8,2,3,.5),rgba(8,2,3,.5)),#000 url(img/bg.jpg) center/cover no-repeat}
.lw{position:absolute;left:56px;bottom:40px;height:70px;mix-blend-mode:screen}
.lh{position:absolute;right:56px;bottom:52px;height:44px;mix-blend-mode:screen}
.kick{color:#F5C242;font-weight:800;font-size:22px;letter-spacing:8px}
.t{font-family:Anton,sans-serif;font-weight:400;line-height:1.02;text-transform:uppercase;letter-spacing:1px}
.t em{font-style:normal;color:#F5C242}
.card{background:#fff;color:#1b1b1d;border-radius:24px;box-shadow:0 18px 40px rgba(0,0,0,.55);overflow:hidden}
.dark{background:linear-gradient(160deg,rgba(70,10,12,.92),rgba(18,4,5,.94));border:2px solid #E8B84A;border-radius:24px;box-shadow:0 18px 40px rgba(0,0,0,.55)}
.num{flex:none;width:54px;height:54px;border-radius:50%;background:#C8161D;color:#fff;font-weight:900;font-size:28px;display:flex;align-items:center;justify-content:center;border:3px solid #F5C242}
.cap{font-weight:800;font-size:22px;letter-spacing:2px;color:#C8161D}
'''
def page(n, body):
    open(os.path.join(OUT, f'slide-{n}.html'), 'w').write(
        HEAD + f'<style>{CSS}</style></head><body><div class="poster">{body}'
        '<img class="lw" src="img/logo-wdt.jpg"><img class="lh" src="img/logo-hl.jpg"></div></body></html>')

def head(t, kick='AKAUN HERBALIFE MALAYSIA'):
    return (f'<div style="position:absolute;left:56px;top:50px"><div class="kick">{kick}</div>'
            f'<div class="t" style="font-size:80px;margin-top:8px">{t}</div></div>')

# 1 Siapa suka diskaun
def tag(x, y, r, txt, bg, fg='#fff', fs=58):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);background:{bg};color:{fg};font-family:Anton;font-size:{fs}px;'
            f'padding:10px 26px 10px 44px;border-radius:14px 40px 40px 14px;box-shadow:0 14px 26px rgba(0,0,0,.45);z-index:3">'
            f'<span style="position:absolute;left:14px;top:50%;width:16px;height:16px;margin-top:-8px;border-radius:50%;background:rgba(0,0,0,.35)"></span>{txt}</div>')
spark = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;color:#F5C242;font-size:{z}px;opacity:.9">✦</div>'
                for x, y, z in [(110, 160, 40), (860, 140, 30), (930, 520, 46), (90, 760, 34), (520, 90, 26), (760, 880, 30)])
conf = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};border-radius:4px;transform:rotate({r}deg);opacity:.9"></div>'
               for x, y, w, h, c, r in [(240, 130, 14, 34, '#2EA3F2', 25), (700, 110, 14, 30, '#E8352E', -30), (980, 330, 12, 30, '#7BC043', 40),
                                        (60, 480, 12, 30, '#F5C242', -20), (420, 900, 14, 32, '#2EA3F2', 60), (880, 720, 12, 28, '#E8352E', 15),
                                        (330, 60, 12, 26, '#7BC043', -50), (40, 280, 12, 28, '#E8352E', 70)])
page(1, f'''
<div style="position:absolute;left:100px;top:130px;width:820px;height:820px;border-radius:50%;background:radial-gradient(circle,rgba(245,194,66,.45) 0%,rgba(245,194,66,0) 65%)"></div>
{spark}{conf}
<img src="img/envelope.png" style="position:absolute;left:190px;top:220px;width:640px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.55));transform:rotate(-4deg);z-index:2">
{tag(90, 230, -14, '25%', '#E8352E')}{tag(690, 180, 12, '35%', '#2EA3F2')}{tag(720, 700, -8, '42%', '#7BC043')}{tag(110, 760, 10, '50%', '#F5C242', '#2a1300', 70)}
<div style="position:absolute;left:1000px;top:150px;width:880px">
 <div style="display:inline-block;background:#F5C242;color:#2a1300;font-weight:900;font-size:28px;letter-spacing:6px;padding:10px 26px;border-radius:40px">SOALAN CEPU EMAS</div>
 <div class="t" style="font-size:150px;margin-top:22px">Siapa suka</div>
 <div class="t" style="font-size:176px;color:#F5C242;white-space:nowrap">diskaun %?</div>
 <div style="display:flex;gap:20px;margin-top:30px">
  <div style="background:#fff;color:#C8161D;font-weight:900;font-size:40px;padding:18px 34px;border-radius:20px;box-shadow:0 10px 0 #9c1016">🙋 SAYA!</div>
  <div style="background:#C8161D;color:#fff;font-weight:900;font-size:40px;padding:18px 34px;border-radius:20px;box-shadow:0 10px 0 #6e0a0e;border:3px solid #F5C242">🙋‍♀️ SAYA JUGA!</div>
 </div>
 <div style="font-size:30px;font-weight:600;margin-top:34px;color:#eee;line-height:1.4">Taip <b style="color:#F5C242">"SAYA"</b> di chat Zoom sekarang! 👇</div>
</div>''')

# 2 Detail diperlukan
items = [('RM untuk pembelian produk nutrisi', 'Dimasukkan ke akaun Herbalife Malaysia. Cara membeli, harga &amp; pembayaran akan diterangkan oleh Coach selepas akaun aktif (24–48 jam).'),
         ('Salinan kad pengenalan', 'Depan &amp; belakang, hantar melalui WhatsApp sahaja.'),
         ('Alamat terkini', 'Alamat surat-menyurat untuk pendaftaran.'),
         ('Alamat e-mel yang aktif', ''),
         ('Kod Coach', 'Diperlukan untuk challenger daftar sendiri dalam sistem.')]
rows = ''.join(f'<div style="display:flex;gap:20px;align-items:flex-start;padding:15px 0;border-bottom:1px solid #eee"><div class="num">{i+1}</div>'
               f'<div><div style="font-weight:800;font-size:30px;line-height:1.2">{a}</div>'
               + (f'<div style="font-size:22px;font-weight:600;color:#555;margin-top:4px;line-height:1.35">{b}</div>' if b else '') + '</div></div>'
               for i, (a, b) in enumerate(items))
page(2, head('Detail untuk <em>aktifkan akaun</em>') + f'''
<div class="dark" style="position:absolute;left:56px;top:250px;width:640px;height:520px;padding:44px 40px;display:flex;flex-direction:column;justify-content:center;text-align:center">
 <div class="kick" style="font-size:24px;letter-spacing:5px">YURAN AKTIFKAN</div>
 <div style="font-size:38px;font-weight:800;margin-top:6px">AKAUN DIGITAL</div>
 <div class="t" style="font-size:136px;color:#F5C242;margin-top:20px">RM64.80</div>
 <div style="display:inline-block;margin:18px auto 0;border:2px solid #F5C242;border-radius:30px;padding:8px 24px;font-size:26px;font-weight:700">termasuk 8% SST</div>
</div>
<div class="card" style="position:absolute;left:730px;top:200px;width:1134px;padding:14px 38px 10px">{rows}</div>
<div style="position:absolute;left:730px;top:855px;width:1134px;font-size:21px;font-weight:600;color:#F5C242;line-height:1.4">*Pernah berdaftar dengan Herbalife sebelum ini? Semak dengan coach anda bila anda berdaftar, kerana pendaftaran perlu dibuat secara manual.</div>''')

# 3 Tujuan aktifkan akaun
page(3, head('Aktifkan akaun<br><em>Herbalife Malaysia</em>') + '''
<div class="card" style="position:absolute;left:56px;top:300px;width:1060px;padding:32px 40px;display:flex;gap:28px;align-items:center">
 <div style="flex:none;width:110px;height:110px;border-radius:50%;background:#1F7A3A;color:#fff;font-size:64px;display:flex;align-items:center;justify-content:center">✓</div>
 <div><div class="cap" style="color:#1F7A3A">TUJUAN</div>
 <div style="font-size:36px;font-weight:700;line-height:1.3;margin-top:6px">Membeli nutrisi dengan cara yang <b style="color:#1F7A3A">betul, beretika dan selamat</b>, terus dari Herbalife Malaysia.</div></div></div>
<div class="card" style="position:absolute;left:56px;top:580px;width:1060px;padding:32px 40px;display:flex;gap:28px;align-items:center;border:4px solid #C8161D">
 <div style="flex:none;width:110px;height:110px;border-radius:50%;background:#C8161D;color:#fff;font-size:64px;font-weight:900;display:flex;align-items:center;justify-content:center">!</div>
 <div><div class="cap">AWAS PRODUK PALSU</div>
 <div style="font-size:33px;font-weight:700;line-height:1.3;margin-top:6px">Lambakan produk <b style="color:#C8161D">palsu / rosak</b> di Shopee, Lazada &amp; laman web lain. Kami <b>tidak bertanggungjawab</b> terhadap isu tersebut.</div></div></div>
<div class="card" style="position:absolute;right:56px;top:50px;width:620px;height:880px;padding:14px;border:6px solid #F5C242">
 <img src="img/saluran.jpg" style="width:100%;height:100%;object-fit:contain"></div>''')

# 4 Kenapa perlu
page(4, head('Kenapa perlu <em>aktifkan akaun?</em>', 'BELI PRODUK TULEN, ELAK RISIKO') + '''
<div class="card" style="position:absolute;left:56px;top:220px;width:640px;height:700px;display:flex;flex-direction:column">
 <img src="img/star-head.jpg" style="width:100%;height:170px;object-fit:cover;object-position:top">
 <img src="img/star-photo.jpg" style="width:100%;flex:1;object-fit:cover;object-position:top">
 <div style="padding:16px 22px"><div class="cap">THE STAR · 20 APR 2026</div>
 <div style="font-weight:800;font-size:25px;line-height:1.25;margin-top:4px">Herbalife ingatkan pengguna supaya berwaspada dengan produk tiruan di pasaran.</div></div></div>
<div class="card" style="position:absolute;left:720px;top:220px;width:520px;height:700px;display:flex;flex-direction:column">
 <img src="img/amaran.jpg" style="width:100%;flex:1;object-fit:contain;object-position:top;background:#fff">
 <div style="padding:16px 22px;background:#1F7A3A;color:#fff"><div style="font-weight:800;font-size:20px;letter-spacing:2px;color:#F5C242">PENGUMUMAN RASMI</div>
 <div style="font-weight:800;font-size:25px;line-height:1.25;margin-top:4px">Amaran produk palsu daripada Herbalife Malaysia</div></div></div>
<div style="position:absolute;left:1264px;top:220px;width:600px;height:700px;display:flex;flex-direction:column;gap:16px">
 <div class="card" style="flex:1;position:relative"><img src="img/fake1.jpg" style="width:100%;height:100%;object-fit:cover"></div>
 <div class="card" style="flex:1;position:relative"><img src="img/fake2.jpg" style="width:100%;height:100%;object-fit:cover"></div>
 <img src="img/fake-stamp.png" style="position:absolute;left:60px;top:250px;width:480px;transform:rotate(-14deg);filter:drop-shadow(0 6px 10px rgba(0,0,0,.4))">
</div>
<div style="position:absolute;left:56px;top:935px;font-size:18px;color:#d8c8c8">Sumber: thestar.com.my/starpicks/2026/04/20/buy-genuine-products-avoid-risks</div>''')

# 5 Kelebihan
bens = [('🎁', 'Hadiah promo Herbalife', 'Layak tebus banyak hadiah promo dengan <b>redeem point</b>.'),
        ('📈', 'Kumpul point sehingga 50%', 'Point anda terkumpul terus dalam akaun sendiri.'),
        ('🤝', 'Coaching &amp; akses apps', 'Selama mana diperlukan, kerana item nutrisi yang diperlukan mencukupi.')]
bc = ''.join(f'<div class="card" style="display:flex;gap:24px;align-items:center;padding:24px 30px">'
             f'<div style="flex:none;width:84px;height:84px;border-radius:20px;background:#FFF3D6;font-size:46px;display:flex;align-items:center;justify-content:center">{e}</div>'
             f'<div><div style="font-weight:900;font-size:31px">{a}</div><div style="font-size:24px;font-weight:600;color:#555;margin-top:4px;line-height:1.3">{b}</div></div></div>'
             for e, a, b in bens)
page(5, head('Kelebihan <em>akaun sendiri</em>', 'COACH WDT YANG BERETIKA') + f'''
<div style="position:absolute;left:56px;top:215px;width:1100px;font-size:30px;font-weight:600;line-height:1.4;color:#eee">Kami galakkan peserta membeli nutrisi <b style="color:#F5C242">original</b> terus dari syarikat Herbalife Malaysia, kerana:</div>
<div style="position:absolute;left:56px;top:330px;width:1100px;display:flex;flex-direction:column;gap:20px">{bc}</div>
<div class="dark" style="position:absolute;right:56px;top:215px;width:640px;height:700px;padding:50px 44px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
 <div class="t" style="font-size:150px;color:#F5C242">Atau</div>
 <div style="font-size:42px;font-weight:800;line-height:1.25;margin-top:18px">beli terus dengan <span style="color:#F5C242">coach anda</span></div>
 <div style="width:120px;height:6px;background:#C8161D;border-radius:3px;margin:30px 0"></div>
 <div style="font-size:28px;font-weight:600;line-height:1.4">Boleh terus berhubung dengan coach masing-masing.</div>
</div>''')

# 6 Beberapa pilihan
page(6, '''
<div style="position:absolute;left:110px;top:200px;width:1100px">
 <div style="display:inline-block;background:#F5C242;color:#2a1300;font-weight:900;font-size:28px;letter-spacing:6px;padding:10px 26px;border-radius:40px">PILIH YANG SESUAI</div>
 <div class="t" style="font-size:136px;margin-top:24px">Beberapa pilihan<br>mengikut <em>target</em><br>anda</div>
</div>
<img src="img/arrows.png" style="position:absolute;right:40px;top:420px;width:660px;filter:drop-shadow(0 20px 30px rgba(0,0,0,.5))">''')
print('ok')
