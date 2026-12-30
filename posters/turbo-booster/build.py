# Panduan Turbo Booster Program (TPFM) - A4 1240x1754, cream/brown TPFM style.
# Product lines follow Herbalife labels / herbalife-library product features (no medical claims).
import os, html
OUT = os.path.dirname(os.path.abspath(__file__))
E = html.escape
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,800;1,700&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
CSS = '''*{margin:0;padding:0;box-sizing:border-box}body{background:#ddd}
.poster{width:1240px;height:1754px;position:relative;overflow:hidden;background:#F7F0E5;font-family:Poppins,sans-serif;color:#2E1C14;font-weight:500}
.pf{font-family:'Playfair Display',serif}
.top{position:absolute;left:70px;right:70px;top:54px;display:flex;justify-content:space-between;align-items:center;font-size:26px;letter-spacing:3px;font-weight:600;color:#8B5A2B}.top img{height:62px}
.foot{position:absolute;left:70px;right:70px;bottom:40px;display:flex;justify-content:space-between;font-size:25px;letter-spacing:2px;color:#8B5A2B;border-top:2px solid #E3D3BD;padding-top:16px}
.h1{position:absolute;left:70px;right:70px;top:140px}
.tag{display:inline-block;background:#E07A1F;color:#fff;font-weight:700;font-size:26px;letter-spacing:3px;padding:8px 18px;border-radius:30px}
.h1 h1{font-family:'Playfair Display',serif;font-size:76px;line-height:1.05;margin-top:16px}.h1 p{font-size:34px;color:#3F2A1F;margin-top:10px}
.card{background:#fff;border-radius:28px;box-shadow:0 6px 24px rgba(90,60,40,.08)}
.ph{border-radius:24px;overflow:hidden}.ph img{width:100%;height:100%;object-fit:cover;display:block}
ul.l{list-style:none}ul.l li{position:relative;padding-left:1.1em;margin:.3em 0;line-height:1.35}
ul.l li:before{content:'';position:absolute;left:0;top:.52em;width:.42em;height:.42em;border-radius:50%;background:#2F6B4A}
ul.c{list-style:none}ul.c li{position:relative;padding-left:1.5em;margin:.35em 0;line-height:1.35}
ul.c li:before{content:'✓';position:absolute;left:0;top:.05em;width:1.1em;height:1.1em;border-radius:50%;background:#E07A1F;color:#fff;font-size:.8em;font-weight:800;display:flex;align-items:center;justify-content:center}
.lbl{font-weight:700;letter-spacing:3px;font-size:.78em;color:#8B5A2B;margin-bottom:.3em}
.badge{display:inline-flex;align-items:baseline;gap:6px;background:#173F2A;color:#F7F0E5;border-radius:40px;padding:10px 22px;font-weight:700;font-size:34px}
.badge small{font-size:25px;font-weight:500;opacity:.85}.badge.g{background:#E07A1F}.badge.o{background:#2F6B4A}
.pimg{background:radial-gradient(ellipse at 50% 45%,#fff 0,#F1E7D8 100%);border-radius:22px;display:flex;align-items:center;justify-content:center}
.pimg img{max-width:84%;max-height:84%;filter:drop-shadow(0 12px 14px rgba(60,35,15,.22))}
.pimg img[src$="f1.png"],.pimg img[src$="pc-0006.png"]{max-height:88%}.pimg img[src$="pc-0065.png"]{max-height:58%}.pimg img[src$="pc-0105.png"]{max-height:64%}.pimg img[src$="pc-3150.png"]{max-height:66%}.pimg img[src$="pc-2864.png"]{max-width:80%}
.dark{background:#173F2A;color:#F7F0E5;border-radius:28px}
.num{display:inline-flex;width:1.5em;height:1.5em;border-radius:50%;background:#2F6B4A;color:#fff;font-weight:800;align-items:center;justify-content:center;font-size:.8em;flex:none}
.fine{font-size:22px;color:#6A4A32;line-height:1.4}
'''
CODE = 'TURBO BOOSTER · TPFM'
pages = []
def add(body, sec=''): pages.append((body, sec))
def head(tag, title, sub=''):
    return f'<div class="h1"><span class="tag">{tag}</span><h1>{title}</h1>{f"<p>{sub}</p>" if sub else ""}</div>'

P = {  # key: (name, size, image, label-based lines, how to use)
 'f1': ('Formula 1 Shake', '550g · 7 perisa', 'f1.png',
        ['Shake berkhasiat dengan protein, vitamin &amp; mineral', '24 vitamin &amp; mineral dalam setiap hidangan', 'Sesuai vegetarian &amp; bebas gluten', '7 perisa boleh pilih ikut citarasa'],
        'Asas setiap shake — 5 kali sehari'),
 'f3': ('Formula 3 Protein', 'Blended Soy &amp; Whey · 240g', 'pc-0242.png',
        ['Campuran protein soya &amp; whey', 'Protein soya: sumber asid amino lengkap', 'Bantu bina &amp; kekalkan otot tanpa lemak', 'Campur terus dalam shake'],
        'Tambah dalam shake pagi, tengahari &amp; malam'),
 'tea': ('Tea Mix', 'Lemon &amp; Hibiscus · 50g', 'pc-0105.png',
         ['Hanya 6 kalori sehidangan', 'Antioksida daripada teh', 'Mengandungi kafein semula jadi', 'Bantu kekal cergas &amp; aktif'],
         'Minum pagi &amp; malam'),
 'aloe': ('Herbal Aloe Concentrate', '473ml', 'pc-0006.png',
          ['Diperbuat daripada aloe vera', 'Bantu penghadaman', 'Tiada warna tiruan', 'Ganti minuman manis &amp; bergula'],
          'Minum pagi &amp; malam'),
 'omega': ('Omega 3 Fish Oil', '60 softgel', 'pc-0065.png',
           ['Mengandungi asid lemak Omega-3 EPA &amp; DHA', 'Bantu kekalkan badan sihat, sebagai sebahagian diet seimbang', 'Mengandungi Vitamin E', 'Softgel, mudah diambil'],
           'Pagi &amp; malam selepas shake'),
 'nw': ('NW Formula', 'Perisa Lemon · 150g', 'pc-3150.png',
        ['Mengandungi L-Arginina', 'Mengandungi Taurin, asid amino yang bantu kekalkan badan sihat', 'Vitamin C &amp; E untuk sokongan antioksida', 'Larut dalam air sejuk, rasa lemon'],
        'Dalam Air Booster setiap pagi'),
 'fibre': ('Mixed Fibres with Inulin', 'Perisa Epal · 210g', 'pc-2864.png',
        ['Sumber serat larut &amp; serat tidak larut', '5g serat dalam setiap hidangan', 'Saranan harian: 20–30g serat', 'Boleh campur dalam air, shake atau teh'],
        'Air Booster pagi &amp; shake malam'),
}
ORDER = ['f1', 'f3', 'tea', 'aloe', 'omega', 'nw', 'fibre']

# 1 cover
lineup = ''.join(f'<img src="img/{P[k][2]}" style="height:{ {"f1":415,"f3":210,"fibre":192,"tea":160,"aloe":415,"nw":178,"omega":140}[k] }px;flex:none;filter:drop-shadow(0 20px 20px rgba(60,35,15,.3))">' for k in ['f1','f3','fibre','tea','aloe','nw','omega'])
add(f'''<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 68%,#fff 0,#F1E4D0 55%,#E3CDAE 100%)"></div>
<div style="position:absolute;left:0;right:0;top:0;height:720px;background:#173F2A;border-radius:0 0 80px 80px"></div>
<img src="img/tpfm.png" style="position:absolute;left:70px;top:56px;height:120px;background:#F7F0E5;border-radius:24px;padding:8px">
<div style="position:absolute;right:70px;top:84px;background:#2F6B4A;color:#fff;font-weight:800;letter-spacing:3px;font-size:30px;padding:14px 30px;border-radius:40px">PANDUAN PESERTA</div>
<div style="position:absolute;left:0;right:0;top:215px;text-align:center;color:#F7F0E5">
 <div style="letter-spacing:8px;font-weight:700;font-size:32px;color:#F7C948">TEAM POWERFIT MALAYSIA</div>
 <div style="font-weight:800;font-size:184px;line-height:.95;margin-top:24px;letter-spacing:4px">TURBO</div>
 <div style="font-weight:800;font-size:184px;line-height:.95;letter-spacing:2px;color:#FFD23F">BOOSTER</div></div>
<div style="position:absolute;left:50%;top:680px;transform:translateX(-50%);background:#E07A1F;color:#fff;font-weight:800;font-size:44px;letter-spacing:10px;padding:16px 56px;border-radius:50px;white-space:nowrap;box-shadow:0 10px 24px rgba(0,0,0,.2)">PROGRAM</div>
<div style="position:absolute;left:20px;right:20px;top:880px;height:570px;display:flex;gap:8px;align-items:flex-end;justify-content:center">{lineup}</div>
<div style="position:absolute;left:70px;right:70px;top:1480px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;text-align:center">
 <div style="background:#2F6B4A;color:#fff;border-radius:28px;padding:18px 10px"><div style="font-weight:800;font-size:64px;line-height:1">5</div><div style="font-weight:700;font-size:28px">shake sehari</div></div>
 <div style="background:#E07A1F;color:#fff;border-radius:28px;padding:18px 10px"><div style="font-weight:800;font-size:64px;line-height:1">7</div><div style="font-weight:700;font-size:28px">produk Herbalife</div></div>
 <div style="background:#173F2A;color:#F7F0E5;border-radius:28px;padding:18px 10px"><div style="font-weight:800;font-size:64px;line-height:1">+1</div><div style="font-weight:700;font-size:28px">Air Booster pagi</div></div></div>
''', 'COVER')

# 2 sebelum mula
add(head('INFO PESERTA', 'Apa Itu Turbo Booster?', 'Program berasaskan minuman — 5 shake sehari ditambah Air Booster setiap pagi, dengan bimbingan coach.') + '''
<div style="position:absolute;left:70px;right:70px;top:470px;bottom:120px;display:flex;flex-direction:column;gap:20px;justify-content:space-between"><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">
''' + ''.join(f'<div class="card" style="padding:24px 22px;text-align:center"><div style="font-size:46px;line-height:1">{i}</div><div style="font-weight:800;font-size:34px;margin-top:10px">{t}</div><div style="font-size:29px;color:#4A3426;margin-top:8px;line-height:1.4">{d}</div></div>'
              for i, t, d in [('🥤', '5 shake sehari', 'Sarapan, minum pagi, tengahari, minum petang &amp; malam'),
                              ('💧', 'Air Booster', 'Minuman campuran 4 produk setiap pagi'),
                              ('🤝', 'Dibimbing coach', 'Lapor berat &amp; progress kepada coach setiap minggu')]) + '''</div>
<div class="dark" style="padding:32px 40px;display:flex;gap:26px">
 <div style="font-size:90px;line-height:1;color:#F7C948;font-weight:800">!</div>
 <div style="font-size:30px;line-height:1.45"><b>Penting sebelum mula</b><ul class="l" style="margin-top:8px">
  <li>Ikut tempoh program yang ditetapkan oleh coach anda.</li>
  <li>Hamil, menyusu, ada penyakit kronik atau sedang makan ubat? <b>Rujuk doktor &amp; coach dahulu.</b></li>
  <li>Ada alahan soya, susu atau makanan laut? Beritahu coach sebelum mula.</li>
  <li>NW Formula mengandungi arginina — tidak disyorkan selepas serangan jantung. Ada sakit jantung? <b>Rujuk doktor dahulu.</b></li>
  <li>Rasa pening, lemah atau tidak selesa — berhenti dan hubungi coach segera.</li></ul></div></div>
<div class="card" style="padding:26px 36px;display:flex;gap:28px;align-items:center">
 <div class="ph" style="width:170px;height:170px;flex:none"><img src="img/shake.jpg"></div>
 <div style="font-size:32px;line-height:1.5"><b style="font-size:34px">Apa yang anda perlukan</b><br>Set Turbo Booster (7 produk), botol shaker, botol 500ml, sudu Herbalife, sudu dalam tin NW &amp; Fibre, dan air kosong yang cukup.</div></div></div>''', 'SEBELUM MULA')

# 3 isi set
cards = ''.join(f'''<div class="card" style="padding:22px;display:flex;flex-direction:column{';grid-column:span 3;flex-direction:row;gap:30px;align-items:center' if k=='f1' else ''}">
 <div class="pimg" style="{'width:480px;height:230px;flex:none' if k=='f1' else 'height:175px'}"><img src="img/{P[k][2]}"></div>
 <div style="{'' if k=='f1' else 'margin-top:16px'}"><div style="display:flex;gap:12px;align-items:center"><span class="badge o" style="font-size:29px;padding:6px 16px">1X</span><b style="font-size:{36 if k=='f1' else 28}px;line-height:1.1">{P[k][0]}</b></div>
 <div style="font-size:25px;color:#6A4A32;margin-top:8px">{P[k][1]}</div><div style="font-size:25px;margin-top:8px;color:#E07A1F;font-weight:700;line-height:1.3">{P[k][4]}</div></div></div>''' for k in ORDER)
add(head('ISI SET', 'Apa Dalam Set Anda?', 'Satu set mengandungi 7 produk Herbalife.') +
    f'<div style="position:absolute;left:70px;right:70px;top:380px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px">{cards}</div>', 'ISI SET')

# 3b perisa shake
FLV=[('4466','Krim Vanilla','#F3E6C4'),('4468','Smooth Coklat','#E3C9AE'),('4470','Beri Summer','#F4D3DC'),('4462','Krim Banana','#F6EBB0'),
     ('4465','Cafe Latte','#E8D3BD'),('4467','Cookie Crunch','#E6DCCF'),('1927','Kacang Merah &amp; Barli','#EBCFC6')]
def fl(sku,n,c): return (f'<div class="card" style="padding:18px;text-align:center"><div style="background:radial-gradient(ellipse at 50% 55%,#fff 0,{c} 100%);border-radius:22px;height:330px;display:flex;align-items:center;justify-content:center">'
    f'<img src="img/pc-{sku}.png" style="height:88%;filter:drop-shadow(0 12px 12px rgba(60,35,15,.25))"></div><div style="font-weight:800;font-size:31px;margin-top:14px;line-height:1.15">{n}</div></div>')
add(head('PERISA SHAKE', '7 Perisa Formula 1', 'Pilih perisa kegemaran anda. Boleh tukar-tukar perisa supaya tak jemu.') +
    f'<div style="position:absolute;left:70px;right:70px;top:460px;display:grid;grid-template-columns:repeat(4,1fr);gap:20px">{"".join(fl(*f) for f in FLV[:4])}</div>'
    f'<div style="position:absolute;left:210px;right:210px;top:950px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px">{"".join(fl(*f) for f in FLV[4:])}</div>'
    '<div class="dark" style="position:absolute;left:70px;right:70px;top:1450px;padding:30px 40px;font-size:30px;line-height:1.45;text-align:center"><b style="color:#F7C948">Semua perisa sukatan sama:</b> 4–5 sudu besar F1 dalam 400ml air. Mengandungi susu &amp; soya.</div>', 'PERISA SHAKE')

# 4-5 kenali produk
def prow(k):
    n, sz, im, lines, use = P[k]
    return (f'<div class="card" style="padding:26px 30px;display:flex;gap:30px;align-items:center;flex:1">'
            f'<div class="pimg" style="width:250px;height:250px;flex:none"><img src="img/{im}"></div>'
            f'<div><div style="font-weight:800;font-size:41px;line-height:1.1">{n}</div><div style="font-size:27px;color:#8B5A2B;margin-top:4px">{sz}</div>'
            f'<ul class="c" style="font-size:32px;margin-top:12px">{"".join(f"<li>{x}</li>" for x in lines)}</ul></div></div>')
add(head('KENALI PRODUK', 'Kenali Produk Anda', 'Maklumat ikut label produk Herbalife.') +
    f'<div style="position:absolute;left:70px;right:70px;top:420px;display:flex;flex-direction:column;gap:24px">{prow("f1")}{prow("f3")}{prow("tea")}</div>', 'KENALI PRODUK')
add(head('KENALI PRODUK', 'Kenali Produk Anda', 'Maklumat ikut label produk Herbalife.') +
    f'<div style="position:absolute;left:70px;right:70px;top:420px;display:flex;flex-direction:column;gap:24px">{prow("aloe")}{prow("omega")}{prow("fibre")}</div>', 'KENALI PRODUK')
add(head('KENALI PRODUK', 'Kenali Produk Anda', 'Maklumat ikut label produk Herbalife.') +
    f'''<div style="position:absolute;left:70px;right:70px;top:420px;display:flex;flex-direction:column;gap:24px">{prow("nw")}</div>
<div class="dark" style="position:absolute;left:70px;right:70px;top:820px;padding:30px 40px;font-size:30px;line-height:1.45"><b style="color:#F7C948;font-size:34px">Perhatian NW Formula (ikut label)</b><ul class="l" style="margin-top:8px">
 <li>Arginina tidak disyorkan untuk pesakit selepas serangan jantung.</li>
 <li>Sedang makan ubat lain? Rujuk doktor atau ahli farmasi dahulu.</li>
 <li>Tidak sesuai untuk kanak-kanak, wanita hamil atau menyusu.</li></ul></div>
<div class="card" style="position:absolute;left:70px;right:70px;top:1220px;padding:30px 40px;display:flex;gap:30px;align-items:center">
 <div class="ph" style="width:170px;height:170px;flex:none"><img src="img/evco.jpg"></div>
 <div style="font-size:32px;line-height:1.5"><b style="font-size:34px">Pilihan tambahan: EVCO</b><br>1 sudu makan Extra Virgin Coconut Oil boleh dicampur dalam shake pagi &amp; malam (tidak wajib).</div></div>
<div class="fine" style="position:absolute;left:70px;right:70px;top:1480px">Produk ini tidak bertujuan untuk mendiagnosis, merawat, menyembuhkan atau mencegah sebarang penyakit.</div>''', 'KENALI PRODUK')

# air booster
ING=[('pc-0006.png','5 penutup','Herbal Aloe Concentrate'),('pc-0105.png','1 sudu kecil','Tea Mix'),('pc-3150.png','3 sudu','NW Formula (sudu dalam tin)'),('pc-2864.png','1 sudu','Fibre (sudu dalam tin)')]
add(head('AIR BOOSTER', 'Cara Buat Air Booster', 'Diminum setiap pagi, sebelum shake sarapan.') + f'''
<div class="ph" style="position:absolute;left:70px;top:400px;width:560px;height:560px"><img src="img/air-booster.jpg"></div>
<div style="position:absolute;left:660px;right:70px;top:400px;height:560px;display:flex;flex-direction:column;gap:14px">
 <div style="background:#E07A1F;color:#fff;border-radius:22px;padding:14px 20px;font-weight:800;font-size:32px;text-align:center">500ml air sejuk +</div>
{''.join(f'<div class="card" style="flex:1;padding:10px 16px;display:flex;gap:14px;align-items:center"><div class="pimg" style="width:84px;height:84px;flex:none"><img src="img/{im}"></div><div style="line-height:1.2"><div style="font-weight:800;font-size:31px;color:#8B5A2B">{q}</div><div style="font-size:24px">{n}</div></div></div>' for im,q,n in ING)}</div>
<div class="dark" style="position:absolute;left:70px;right:70px;top:1000px;padding:36px 44px;font-size:32px;line-height:1.5">
 <div style="font-weight:800;font-size:37px;color:#F7C948;margin-bottom:10px">Cara bancuh</div>
 <ul class="l"><li>Isi botol dengan <b>500ml air sejuk</b>.</li>
 <li>Masukkan Aloe, Tea Mix, NW Formula dan Fibre.</li>
 <li>Tutup botol, goncang perlahan sehingga larut.</li>
 <li>Minum perlahan-lahan waktu pagi, kemudian ambil shake sarapan.</li></ul></div>''', 'AIR BOOSTER')

# 6 sukatan
meas = [('pc-0006.png', 'Aloe', 'Penutup botol penuh'), ('pc-0105.png', 'Tea Mix', 'Sudu kecil'), ('f1.png', 'Formula 1', 'Sudu besar'),
        ('pc-0242.png', 'Formula 3', 'Sudu besar'), ('pc-3150.png', 'NW Formula', 'Sudu dalam tin'), ('pc-2864.png', 'Fibre', 'Sudu dalam tin')]
add(head('SUKATAN', 'Cara Menyukat', 'Sukatan sama setiap hari supaya hasil konsisten.') + f'''
<div class="ph" style="position:absolute;left:70px;top:400px;width:620px;height:620px"><img src="img/sukatan.jpg"></div>
<div style="position:absolute;left:720px;right:70px;top:400px;height:620px;display:flex;flex-direction:column;gap:12px">
{''.join(f'<div class="card" style="flex:1;padding:8px 16px;display:flex;gap:14px;align-items:center"><div class="pimg" style="width:78px;height:78px;flex:none"><img src="img/{im}"></div><div style="line-height:1.15"><div style="font-weight:800;font-size:28px">{n}</div><div style="font-weight:700;color:#E07A1F;font-size:25px">{m}</div></div></div>' for im, n, m in meas)}</div>
<div class="dark" style="position:absolute;left:70px;right:70px;top:1060px;padding:36px 44px;font-size:32px;line-height:1.5">
 <div style="font-weight:800;font-size:37px;color:#F7C948;margin-bottom:10px">Tips menyukat</div>
 <ul class="l"><li><b>Aloe:</b> isi penutup botol sehingga penuh ("fullcap").</li>
 <li><b>Tea Mix:</b> hujung kecil sudu Herbalife.</li>
 <li><b>F1 &amp; F3:</b> hujung besar sudu Herbalife.</li>
 <li><b>NW &amp; Fibre:</b> guna sudu yang disediakan dalam tin.</li>
 <li><b>Sudu rata</b> — ratakan serbuk, jangan munjung.</li></ul></div>''', 'SUKATAN')

# 7 jadual harian
SLOT = [('SARAPAN', '7:00 – 9:00 pagi', '#2F6B4A', [('pc-3150.png', 'Air Booster', '500ml air + 5 penutup Aloe + 1 sudu kecil Tea Mix + 3 sudu NW + 1 sudu Fibre'),
         ('f1.png', 'Shake', '400ml air + 4 sudu F1 + 1 sudu F3'), ('pc-0065.png', 'Omega 3', '3 biji')]),
        ('MINUM PAGI', '10:00 pagi', '#E07A1F', [('f1.png', 'Shake', '400ml air + 5 sudu F1')]),
        ('TENGAHARI', '1:00 – 3:00 ptg', '#E07A1F', [('f1.png', 'Shake', '400ml air + 4 sudu F1 + 1 sudu F3')]),
        ('MINUM PETANG', '4:00 – 6:00 ptg', '#E07A1F', [('f1.png', 'Shake', '400ml air + 5 sudu F1')]),
        ('MALAM', '8:00 – 10:00 malam', '#173F2A', [('pc-0006.png', 'Aloe', '400ml air + 5 penutup Aloe'), ('pc-0105.png', 'Tea Mix', '400ml air + 1 sudu kecil Tea Mix'),
         ('f1.png', 'Shake', '400ml air + 4 sudu F1 + 1 sudu F3 + 1 sudu Fibre'), ('pc-0065.png', 'Omega 3', '3 biji')])]
def slot(t, w, c, items):
    its = ''.join(f'<div style="display:flex;gap:12px;align-items:center;background:#F7F0E5;border-radius:16px;padding:8px 14px 8px 8px"><div class="pimg" style="width:78px;height:78px;flex:none;border-radius:12px"><img src="img/{im}"></div><div style="line-height:1.25"><b style="font-size:31px">{i+1}. {n}</b><div style="font-size:27px">{d}</div></div></div>' for i, (im, n, d) in enumerate(items))
    cols = 2 if len(items) == 4 else 1
    return (f'<div class="card" style="display:flex;overflow:hidden;flex:{2.4 if len(items)==4 else (2.6 if len(items)==3 else 1)}">'
            f'<div style="background:{c};color:#fff;width:270px;flex:none;padding:16px 20px;display:flex;flex-direction:column;justify-content:center"><b style="font-size:34px;letter-spacing:1px;line-height:1.1">{t}</b><div style="font-size:27px;margin-top:6px;opacity:.9">{w}</div></div>'
            f'<div style="flex:1;padding:14px;display:grid;grid-template-columns:repeat({cols},1fr);gap:10px;align-content:center">{its}</div></div>')
add(head('JADUAL HARIAN', 'Jadual Turbo Booster', 'Ikut turutan nombor dalam setiap waktu.') +
    f'<div style="position:absolute;left:70px;right:70px;top:400px;bottom:200px;display:flex;flex-direction:column;gap:18px">{"".join(slot(*s) for s in SLOT)}</div>'
    '<div class="card" style="position:absolute;left:70px;right:70px;bottom:110px;padding:18px 28px;font-size:29px;text-align:center"><b>Pilihan:</b> + 1 sudu EVCO dalam shake pagi &amp; malam</div>', 'JADUAL HARIAN')

# 8 ringkasan + tips
TOT = [('f1.png', '22', 'sudu besar F1'), ('pc-0242.png', '3', 'sudu besar F3'), ('pc-0105.png', '2', 'sudu kecil Tea Mix'),
       ('pc-0006.png', '10', 'penutup Aloe'), ('pc-0065.png', '6', 'biji Omega 3'), ('pc-3150.png', '3', 'sudu NW'), ('pc-2864.png', '2', 'sudu Fibre')]
TIPS = [('Air kosong', 'Selain minuman program, teruskan minum air kosong sepanjang hari.'),
        ('Shake lebih sedap', 'Guna air sejuk. Goncang perlahan atau kacau supaya kurang berbuih — buih boleh buat perut rasa bergelodak.'),
        ('Pantau progress', 'Timbang &amp; ukur pinggang seminggu sekali, waktu pagi selepas bangun tidur.'),
        ('Hubungi coach', 'Ada soalan atau rasa tidak selesa? Terus WhatsApp coach anda.')]
add(head('RINGKASAN', 'Jumlah Sehari &amp; Tips', 'Ringkasan penggunaan produk dalam satu hari.') + f'''
<div style="position:absolute;left:70px;right:70px;top:390px;display:flex;flex-wrap:wrap;justify-content:center;gap:16px">
{''.join(f'<div class="card" style="padding:18px 12px;text-align:center;width:262px"><div class="pimg" style="height:120px"><img src="img/{im}"></div><div style="font-weight:800;font-size:44px;color:#8B5A2B;margin-top:10px;line-height:1">{n}</div><div style="font-size:25px;margin-top:6px;line-height:1.25">{d}</div></div>' for im, n, d in TOT)}</div>
<div class="lbl" style="position:absolute;left:70px;top:1000px;font-size:31px">TIPS BERJAYA</div>
<div style="position:absolute;left:70px;right:70px;top:1050px;display:grid;grid-template-columns:1fr 1fr;gap:20px">
{''.join(f'<div class="card" style="padding:26px 28px;display:flex;gap:18px"><span class="num" style="font-size:34px">{i+1}</span><div><b style="font-size:31px">{t}</b><div style="font-size:29px;color:#4A3426;margin-top:4px;line-height:1.4">{d}</div></div></div>' for i, (t, d) in enumerate(TIPS))}</div>''', 'RINGKASAN')

# 9 back cover
add('''<div style="position:absolute;inset:0;background:#173F2A"></div>
<div style="position:absolute;left:0;right:0;top:420px;text-align:center;color:#F7F0E5">
 <img src="img/tpfm.png" style="height:220px;background:#F7F0E5;border-radius:40px;padding:20px">
 <div class="pf" style="font-size:96px;margin-top:50px;line-height:1.05">Anda Boleh!</div>
 <div style="font-size:34px;margin-top:24px;line-height:1.5;color:#E8D6BC">Konsisten setiap hari, ikut sukatan,<br>dan kongsi progress dengan coach anda.</div>
 <div style="display:inline-block;margin-top:60px;background:#2F6B4A;color:#fff;font-weight:800;font-size:37px;padding:20px 44px;border-radius:50px">Ada soalan? WhatsApp coach anda</div>
 <div style="letter-spacing:8px;font-size:31px;margin-top:120px;color:#F7C948">LOOK GREAT · FEEL GREAT · BE GREAT</div></div>''', '')

for n, (b, s) in enumerate(pages, 1):
    top = f'<div class="top"><span>{E(s)}</span><img src="img/tpfm.png"></div>' if s and s!='COVER' else ''
    foot = '' if s=='COVER' else f'<div class="foot" style="{"color:#F7C948;border-color:#2f5a43" if not s else ""}"><span>#TEAMPOWERFITMALAYSIA</span><span>{CODE}</span><span>{n:02d}</span></div>'
    open(os.path.join(OUT, f'p-{n:02d}.html'), 'w').write(f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body><div class="poster">{top}{b}{foot}</div></body></html>')
print(len(pages), 'pages')
