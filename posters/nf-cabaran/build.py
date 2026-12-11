# NF Cabaran deck: rebuild product slides with clear product images on the original
# red-black background. Text/people slides stay as rendered from the original PDF.
# Fonts as in the original: Anton (yellow titles) + Arial (body).
# Output: slide-XX.html for the rebuilt slides (rendered to PNG by render step).

DISC = ('Penafian: Produk ini tidak bertujuan untuk mendiagnos, merawat, menyembuh, atau mencegah sebarang penyakit. '
        'Semua maklumat hanya bertujuan untuk pengetahuan umum anda dan bukan pengganti bagi nasihat perubatan atau '
        'rawatan keadaan perubatan tertentu. Maklumat ini tidak bertujuan untuk menggantikan nasihat doktor perubatan peribadi anda.')

CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:Arial,'Liberation Sans',Helvetica,sans-serif;color:#fff}
.poster{width:1920px;height:1080px;position:relative;overflow:hidden;background:#000 url(img/bg.jpg) center/cover no-repeat;
padding:26px 60px 0;display:flex;flex-direction:column}
.logo-w{position:absolute;left:0;bottom:4px;height:85px}
.logo-h{position:absolute;right:6px;bottom:22px;height:39px}
h1{font-family:'Anton',sans-serif;font-weight:400;color:#FFE600;text-align:center;font-size:84px;line-height:1.08;letter-spacing:.5px;
text-shadow:0 4px 14px rgba(0,0,0,.6)}
h1.sm{font-size:70px}
.sub{text-align:center;font-weight:700;font-size:34px;margin-top:6px}
.disc{position:absolute;left:250px;right:230px;bottom:16px;text-align:center;font-size:15.5px;line-height:1.32;color:#eee}
.area{flex:1;display:grid;gap:26px;margin:22px 0 118px;min-height:0}
.card{background:#fff;color:#1b1b1d;border-radius:22px;overflow:hidden;display:flex;flex-direction:column;
box-shadow:0 0 0 3px rgba(255,230,0,.25),0 18px 44px rgba(0,0,0,.6);min-height:0}
.ch{background:linear-gradient(90deg,#D3141C,#7a1546 55%,#2a2f8f);display:flex;align-items:center;gap:12px;padding:10px 16px}
.ch .t{font-family:'Anton',sans-serif;font-size:31px;letter-spacing:.5px;color:#fff;line-height:1.1}
.num{background:#FFE600;color:#000;font-family:Arial;font-weight:900;font-size:26px;min-width:44px;height:44px;border-radius:9px;
display:flex;align-items:center;justify-content:center;padding:0 8px;flex:none;box-shadow:0 2px 6px rgba(0,0,0,.35)}
.ims{display:flex;align-items:flex-end;justify-content:center;gap:16px;padding:18px 16px 6px}
.card>.ims{flex:1;align-items:center}
.ims img{filter:drop-shadow(0 8px 8px rgba(0,0,0,.22));object-fit:contain}
.plus{align-self:center;width:40px;height:40px;border-radius:50%;background:#C8161D;color:#fff;font-weight:900;font-size:30px;
display:flex;align-items:center;justify-content:center;flex:none}
.pills{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;padding:8px 14px 0}
.pill{font-size:17px;font-weight:700;padding:4px 11px;border-radius:20px;background:#FFF4D6;border:1.5px solid #F2C14E;color:#7a4a00}
.pill.le{background:#6b3fa0;border-color:#6b3fa0;color:#fff}
ul.b{list-style:none;padding:16px 24px 22px;display:flex;flex-direction:column;gap:13px}
ul.b li{position:relative;padding-left:34px;font-size:25px;line-height:1.28}
ul.b li::before{content:"✔";position:absolute;left:0;top:0;color:#C8161D;font-weight:900}
ul.b li b{font-weight:700}
ul.b li small{display:block;font-size:20.5px;color:#555;margin-top:2px}
.quote{margin:0 20px 18px;padding:12px 16px;border-left:5px solid #C8161D;background:#f6f6f7;border-radius:0 12px 12px 0;
font-style:italic;font-size:22px;line-height:1.35;color:#333}
.lbl{text-align:center;font-weight:900;font-size:22px;color:#1b1b1d;line-height:1.15}
.lbl small{display:block;font-weight:500;font-size:15px;color:#666}
'''


def page(body, h1, sub='', disc=True, h1cls='', css=''):
    return ('<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>NF Cabaran</title>'
            '<link href="https://fonts.googleapis.com/css2?family=Anton&display=swap" rel="stylesheet">'
            f'<style>{CSS}{css}</style></head><body><div class="poster">'
            f'<h1 class="{h1cls}">{h1}</h1>' + (f'<div class="sub">{sub}</div>' if sub else '') + body +
            (f'<div class="disc">{DISC}</div>' if disc else '') +
            '<img class="logo-w" src="img/logo-wdt.jpg" alt="WDT"><img class="logo-h" src="img/logo-hl.jpg" alt="Herbalife">'
            '</div></body></html>')


def imgs(items, h):
    """items: list of sku or '+' ; h: image height px (or (sku,h))."""
    out = []
    for it in items:
        if it == '+':
            out.append('<div class="plus">+</div>')
        else:
            sku, hh = it if isinstance(it, tuple) else (it, h)
            out.append(f'<img src="img/{sku}.png" style="height:{hh}px" alt="">')
    return '<div class="ims">' + ''.join(out) + '</div>'


def pills(ps):
    return '<div class="pills">' + ''.join(f'<span class="pill{" le" if le else ""}">{p}</span>' for p, le in ps) + '</div>'


def bl(items):
    li = []
    for it in items:
        if isinstance(it, tuple):
            li.append(f'<li><b>{it[0]}</b><small>{it[1]}</small></li>')
        else:
            li.append(f'<li>{it}</li>')
    return '<ul class="b">' + ''.join(li) + '</ul>'


def card(nums, title, inner, style=''):
    n = ''.join(f'<div class="num">{x}</div>' for x in nums)
    return f'<div class="card" style="{style}"><div class="ch">{n}<div class="t">{title}</div></div>{inner}</div>'


AREA = lambda cols, inner, extra='': f'<div class="area" style="grid-template-columns:{cols};{extra}">{inner}</div>'
S = {}

# ---- 3: F1 ----
F1 = [('4467', "Cookies 'n Cream"), ('4468', 'Smooth Chocolate'), ('4470', 'Summer Berries'), ('4465', 'Café Latte'),
      ('4462', 'Banana Cream'), ('4466', 'Vanilla Cream'), ('1927', 'Red Bean'), ('072K', 'F1 Select')]
grid = ('<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:18px 10px;padding:20px 20px 18px;flex:1;align-content:space-evenly">'
        + ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px"><img src="img/{s}.png" style="height:300px;filter:drop-shadow(0 8px 8px rgba(0,0,0,.22))" alt=""><div class="lbl">{n}</div></div>' for s, n in F1)
        + '</div>')
S[3] = page(AREA('1.55fr 1fr',
                 card(['1'], 'FORMULA 1 · PILIHAN PERISA', grid) +
                 card(['1'], 'KENAPA FORMULA 1?',
                      '<div style="flex:1;display:flex;flex-direction:column;justify-content:center">'
                      + bl([('Rendah kalori, tinggi protein', 'Sarapan yang mengenyangkan'),
                            ('Ada 24 vitamin dan mineral', 'Nutrisi lengkap dalam satu hidangan'),
                            ('Gluten-free', 'Sesuai untuk ramai orang'),
                            ('Low GI 15–33', 'Tenaga lebih stabil'),
                            ('Mudah nak disediakan', 'Bancuh &amp; minum, siap dalam 1 minit')]).replace('<ul class="b">', '<ul class="b" style="gap:26px">').replace('<li>', '<li style="font-size:31px">') + '</div>')),
            'BAGAIMANA HERBALIFE NUTRITION BANTU?')

ALOE_P = [('Grape · Limited Edition', True), ('Original', False), ('Mango', False), ('Mandarin', False)]
TEA_P = [('Original', False), ('Peach', False), ('Honey Ginger', False)]

# ---- 5 ----
S[5] = page(AREA('1.25fr 1fr 1fr',
    card(['2', '3'], 'HERBAL ALOE + TEA MIX',
         imgs(['0006', '2631', '+', '0106', '0190'], 300) + pills(ALOE_P + TEA_P) +
         bl(['Combo sedap, mudah cukupkan air, bakar kalori tanpa bersenam',
             'Tidak sampai 10kcal, kurang rindu dengan air manis sebab sedap. Best seller: Aloe Mandarin'])) +
    card(['4'], 'F3 BLENDED SOY &amp; WHEY PROTEIN',
         imgs([('0242', 250)], 0) +
         bl([('Sumber protein berkualiti tinggi', 'Bantu rasa kenyang lebih lama, 0 lemak tak sama macam makan ayam'),
             ('Stabilkan hormon lapar', 'Elak craving tak tentu hala'),
             ('Support otot &amp; pembakaran lemak', 'Tak flabby walaupun tengah kurus, tone up'),
             ('Mix 1–2 sudu dalam shake', 'Lagi sedap &amp; lebih mengenyangkan'),
             ('Low fat, low calorie', 'Sesuai untuk weight loss')])) +
    card(['5'], 'MIXED FIBRES WITH INULIN',
         imgs([('2864', 260)], 0) +
         bl(['Rasa kenyang lebih lama, elak kerap lapar', 'Stabilkan gula darah, craving pun kurang',
             'Usus sihat, lawas &amp; tak buncit', 'Detox ringan setiap hari']) +
         '<div class="quote">“Kalau you jenis kuat craving &amp; susah control selera, Fibre ni memang game changer. Ambil sebelum makan, terus rasa kenyang &amp; perut pun makin flat.”</div>')),
    'BAGAIMANA HERBALIFE NUTRITION BANTU?')

# ---- 7 ----
S[7] = page(AREA('1.2fr 1fr 1fr',
    card(['2', '5'], 'HERBAL ALOE + MIXED FIBRES',
         imgs(['0006', '2631', '+', ('2864', 250)], 360) + pills(ALOE_P) +
         bl(['Aloe &amp; Mixed Fibre membantu improve penghadaman dan penyerapan nutrien',
             'Kurangkan bloated di perut'])) +
    card(['4'], 'F3 BLENDED SOY &amp; WHEY PROTEIN',
         imgs([('0242', 250)], 0) +
         bl([('5g protein, 20 kcal setiap sudu', 'Protein tanpa lemak'),
             ('Seeloknya ambil pagi &amp; malam', 'Campur bersama shake')])) +
    card(['6'], 'OMEGA 3 FISH OIL',
         imgs([('0065', 360)], 0) +
         bl([('Bantu pecahkan lemak degil', 'Especially di bahagian perut'),
             ('Kurangkan keradangan dalaman', 'Bila inflamasi rendah, badan lebih mudah bakar lemak'),
             ('Stabilkan hormon &amp; kawal stress', 'Elak emotional eating')]))),
    'BAGAIMANA HERBALIFE NUTRITION BANTU?')

# ---- 11 ----
S[11] = page(AREA('1.15fr 1fr 1fr',
    card(['3', '7'], 'TEA MIX + GUARANA POWDER PLUS',
         imgs(['0106', '0190', '2121', '+', ('0102', 270)], 250) + pills(TEA_P) +
         bl([('Kafein semulajadi', 'Bantu bagi tenaga, rasa fresh, lebih fokus &amp; alert sepanjang hari'),
             ('Kombinasi antioksidan + kafein', 'Support badan untuk bakar lemak dengan bantu lepaskan lemak dari sel-sel lemak')])) +
    card(['8'], 'TC FORMULA',
         imgs([('0077', 270)], 0) +
         bl([('Bakar lebih banyak lemak', 'Bantu tingkatkan penggunaan lemak sebagai sumber tenaga, especially bila aktif'),
             ('Kawal selera makan', 'Bantu kurangkan craving &amp; elak makan berlebihan'),
             ('Support metabolisme sihat', 'Bantu badan stay on track untuk proses pembakaran kalori'),
             ('Botanikal + kafein semulajadi', 'Bagi tenaga, bantu fokus &amp; rasa bertenaga sepanjang hari')])) +
    card(['9'], 'MULTIVITAMIN &amp; MINERALS',
         imgs([('3115', 270)], 0) +
         bl([('Lengkapkan nutrisi masa diet', 'Elak badan lemah &amp; lemau'),
             ('Ada Thiamine (Vitamin B1)', 'Bantu tukar karbo &amp; lemak jadi tenaga'),
             ('Stabilkan hormon &amp; kawal craving', 'Senang jaga makan, tak stress'),
             ('Support metabolisme sihat', 'Bantu bakar kalori dengan efisien'),
             ('Kulit &amp; rambut maintain sihat', 'Walau tengah lose weight')]))),
    'BAGAIMANA HERBALIFE NUTRITION BANTU?')

# ---- 13 ----
S[13] = page(AREA('1fr 1fr 1fr',
    card(['10'], 'H24 FORMULA 1 SPORT',
         imgs([('1521', 285)], 0) +
         bl([('Ada 9g protein', 'Support muscle recovery &amp; energy'),
             ('Carbohydrate blend', 'Bagi tenaga sustain masa workout'),
             ('24 vitamin &amp; mineral', 'Untuk support performance &amp; immune system'),
             ('Tanpa susu (lactose-free)', 'Sesuai untuk yang ada lactose intolerance'),
             ('Tested untuk banned substances', 'Atlet pun boleh minum tanpa risau')])) +
    card(['11'], 'H24 RS PRO',
         imgs([('1459', 330)], 0) +
         bl([('40g protein berkualiti tinggi', 'Bantu muscle repair &amp; growth lepas workout berat'),
             ('6g BCAA', 'Kurangkan muscle soreness &amp; speed up recovery'),
             ('Glutamine tambahan', 'Support immune system &amp; muscle recovery'),
             ('Tiada gula tambahan &amp; low fat', 'Sesuai untuk cut fat &amp; build lean muscle'),
             ('Tanpa susu (lactose-free)', 'Tested for banned substances')])) +
    card(['12'], 'H24 CR7 DRIVE',
         imgs([('1463', 215)], 0) +
         bl([('Hydration power', 'Ada elektrolit (sodium, magnesium) untuk elak dehidrasi'),
             ('Boost tenaga', 'Carbohydrate blend untuk sustain energy masa workout'),
             ('Sukan-friendly', 'Low calorie, tanpa kafein &amp; tiada pewarna tiruan'),
             ('Performance support', 'Ada vitamin B12 untuk kurangkan rasa letih &amp; penat'),
             ('Rasa segar', 'Perisa acai berry yang sedap, tak muak')]))),
    'PRE, DURING &amp; POST WORKOUT <span style="color:#fff">(BLACK LABEL)</span>', h1cls='sm')

# ---- 15: Cabaran 5 (text + same illustration) ----
s15 = ('<div style="position:absolute;left:60px;top:270px;width:1480px">'
       '<div style="font-weight:700;font-size:44px;margin-bottom:30px">Faktor Kulit Tegang, Cantik, Awet Muda &amp; Badan Lebih Fit</div>'
       '<ul style="list-style:none;display:flex;flex-direction:column;gap:24px">'
       + ''.join(f'<li style="position:relative;padding-left:48px;font-weight:700;font-size:37px;line-height:1.3">'
                 f'<span style="position:absolute;left:0;top:6px;width:30px;height:30px;border-radius:50%;background:#FFE600;color:#000;font-size:20px;display:flex;align-items:center;justify-content:center">✔</span>{t}</li>'
                 for t in ['Usus sihat – bila usus bersih, penyerapan nutrisi jadi optimum.',
                           'Micronutrient cukup – vitamin &amp; mineral penting bantu kulit glowing &amp; firm.',
                           'Peraliran darah lancar – oksigen sampai ke sel kulit dengan baik, lawan kusam &amp; jerawat.',
                           'Kolagen makin menurun bila usia meningkat – sebab tu kena support dari awal!',
                           'Senaman + protein cukup – elak kulit menggelebeh, badan lebih shaping.',
                           'Hydration – air cukup bantu detox &amp; maintain kelembapan kulit.'])
       + '</ul></div><div style="position:absolute;left:1555px;top:330px;width:340px;background:#fff;padding:10px;border-radius:12px;transform:rotate(2deg);box-shadow:0 18px 40px rgba(0,0,0,.6),0 0 0 3px rgba(255,230,0,.35)"><img src="img/real-15.jpg" style="display:block;width:100%;aspect-ratio:1;object-fit:cover;border-radius:6px" alt=""></div>')
S[15] = page(s15, 'CABARAN 5 : Tak Nak Cengkung, Nak Lebih<br>Awet Muda &amp; Lebih Cantik Glowing', disc=False, h1cls='sm')

# ---- 16 ----
S[16] = page(AREA('1fr 1fr 1fr',
    card(['2', '5'], 'HERBAL ALOE + MIXED FIBRES',
         imgs(['0006', '2631', '+', ('2864', 110)], 150) +
         bl(['Aloe &amp; Mixed Fibre membantu improve penghadaman, penyerapan nutrien, kurangkan bloated di perut'])) +
    card(['13'], 'IMMULIFT',
         imgs([('145K', 140)], 0) +
         bl(['Kuatkan sistem imun – badan kurang senang jatuh sakit', 'Cantikkan kulit dari dalam – kulit lebih cerah dan sihat',
             'Lawan radikal bebas – lindungi sel kulit'])) +
    card(['14'], 'COLLAGEN PLUS POWDER',
         imgs([('0056', 105)], 0) +
         bl(['Tegangkan &amp; cantikkan kulit', 'Saiz halus, cepat serap · Marine collagen premium',
             'Kurangkan garis halus &amp; lambatkan penuaan', 'Tiada gula tambahan – sesuai diet &amp; jaga kalori'])) +
    card(['9'], 'MULTIVITAMIN &amp; MINERALS',
         imgs([('3115', 135)], 0) +
         bl(['Micronutrient cukup – vitamin &amp; mineral penting untuk kulit glowing &amp; firm']),
         'grid-column:1/2') +
    card(['15'], 'CELACTIVO',
         '<div style="display:flex;align-items:center;gap:8px;flex:1">' + imgs([('0104', 200)], 0) +
         bl(['Aktifkan sel badan – bantu pembakaran lemak', 'Tinggi antioksidan – lawan radikal bebas &amp; lambatkan penuaan',
             'Support metabolisme – badan senang bakar lemak', 'Kurangkan radang &amp; stress – hormon lebih stabil',
             'Badan lebih bertenaga &amp; ringan, kurang cepat penat']) + '</div>',
         'grid-column:2/4'),
    'grid-template-rows:1.5fr 1fr'),
    'BAGAIMANA HERBALIFE NUTRITION BANTU?', css='ul.b{gap:8px;padding:10px 20px 14px}ul.b li{font-size:21.5px}.card>.ims{flex:none;padding-top:12px}')

# ---- 17 ----
tiles = ''.join(f'<div style="display:flex;align-items:center;gap:16px;padding:10px 18px;border-bottom:1px solid #eee">'
                f'<div class="num">{n}</div><img src="img/{s}.png" style="height:{h}px;filter:drop-shadow(0 6px 6px rgba(0,0,0,.2))" alt="">'
                f'<div class="lbl" style="text-align:left;font-size:24px">{t}</div></div>'
                for n, s, h, t in [('16', '3150', 175, 'Niteworks'), ('6', '0065', 175, 'Omega 3<br>Fish Oil'), ('17', '0032', 175, 'Garlic Plus')])
body17 = ('<div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding:20px 34px;gap:26px;font-size:33px;line-height:1.38">'
          '<p>You all, jantung kita kerja non-stop 24 jam sehari tapi ramai mula jaga bila dah sakit.</p>'
          '<p>Set ni bukan biasa-biasa, dia protect dari dalam: lancarkan darah, kawal kolesterol &amp; kurangkan risiko tekanan darah tinggi.</p>'
          '<p>Kalau you sayang diri &amp; nak sihat long term, this is the set untuk pelaburan kesihatan. Bukan tunggu sakit baru cari ubat 💊</p>'
          + bl(['<b>Niteworks</b> – bantu jantung berfungsi optimum waktu tidur', '<b>Garlic Plus</b> – kawal tekanan darah &amp; kolesterol',
                '<b>Omega-3</b> – jaga jantung, otak &amp; sendi']).replace('<li>', '<li style="font-size:30px">') + '</div>')
S[17] = page(AREA('520px 1fr', card([], 'SET KESIHATAN JANTUNG', '<div style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly">' + tiles + '</div>') +
                  card([], 'KENAPA PERLU JAGA JANTUNG?', body17)),
             'KESIHATAN JANTUNG')

# ---- 21 ----
t21 = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:14px">'
              f'<div class="num">{n}</div><img src="img/{s}.png" style="height:{h}px;filter:drop-shadow(0 10px 10px rgba(0,0,0,.22))" alt="">'
              f'<div class="lbl" style="font-size:27px">{t}</div></div>'
              for n, s, h, t in [('1', '4467', 420, 'F1 Nutritious<br>Protein Drink'), ('4', '0242', 215, 'F3 Blended Soy &amp;<br>Whey Protein Powder'),
                                 ('7', '0102', 330, 'Guarana<br>Powder Plus'), ('9', '3115', 330, 'Multivitamin<br>&amp; Minerals')])
S[21] = page(AREA('1fr', card([], 'SET NAIKKAN BERAT: NUTRISI + PROTEIN + TENAGA',
                              f'<div style="flex:1;display:flex;justify-content:space-evenly;align-items:flex-end;padding:20px 30px 34px">{t21}</div>')),
             'BAGAIMANA HERBALIFE NUTRITION BANTU?')

# ---- 22 ----
S[22] = page(AREA('1fr 1fr',
    card(['23'], 'HIGH PROTEIN PREMIX COFFEE',
         imgs([('012K', 420)], 0) + '<div class="lbl" style="font-size:32px;margin-top:8px">Café Latte</div>' +
         bl(['Rendah kafein', 'Rendah kalori', 'Rendah asid'])) +
    card(['24'], 'HERBAL RETREAT POWDER',
         imgs([('044K', 420)], 0) +
         bl(['Menenangkan badan &amp; saraf (peppermint + chamomile)', 'Bantu tidur lebih lena &amp; berkualiti']))),
    'MUST HAVE ITEM', css='.card .t{font-size:34px}ul.b{gap:18px;padding:20px 40px 30px}ul.b li{font-size:36px;padding-left:46px}')

# ---- 23 ----
rec = [('💧', None, '1 liter', 'air kosong'), ('2', '0006', '5 caps', 'Herbal Aloe'), ('3', '0106', '2 sudu', 'Teamix (2.5g)'),
       ('16', '3150', '2 scoop', 'NW Formula'), ('5', '2864', '2 scoop', 'Fiber Inulin'), ('14', '0056', '2 scoop', 'Collagen')]
cells = []
for i, (n, s, q, t) in enumerate(rec):
    if i:
        cells.append('<div class="plus" style="width:56px;height:56px;font-size:42px;background:#FFE600;color:#C8161D">+</div>')
    pic = (f'<img src="img/{s}.png" style="max-height:300px;max-width:200px;filter:drop-shadow(0 8px 8px rgba(0,0,0,.22))" alt="">' if s else
           '<div style="width:170px;height:280px;border-radius:30px 30px 40px 40px;background:linear-gradient(180deg,#e8f6ff,#b9e2ff);'
           'border:4px solid #8cc9f0;display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:64px;color:#1f6fa8">1L</div>')
    num = f'<div class="num">{n}</div>' if s else '<div class="num" style="visibility:hidden">0</div>'
    cells.append(f'<div class="card" style="width:220px;align-items:center;padding:16px 10px 18px;gap:12px">{num}'
                 f'<div style="height:310px;display:flex;align-items:flex-end">{pic}</div>'
                 f'<div class="lbl" style="font-size:25px;color:#C8161D">{q}<small style="font-size:20px;color:#1b1b1d;font-weight:700">{t}</small></div></div>')
S[23] = page('<div style="flex:1;display:flex;align-items:center;justify-content:center;gap:14px;margin-bottom:110px">' + ''.join(cells) + '</div>',
             'RESEPI AIR BOOSTER KEMPIS PERUT',
             'RAHSIA CEPAT TURUN PERUT DAN MUDAH PEMBUANGAN<br><span style="color:#FFE600">TURUN LEBIH CEPAT · LAKUKAN PAGI &amp; MALAM</span>', disc=False)

# ---- 25 ----
def row(items, h):
    return ('<div style="display:flex;justify-content:space-evenly;align-items:flex-end;padding:14px 10px 12px">'
            + ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px"><img src="img/{s}.png" style="height:{hh or h}px;filter:drop-shadow(0 8px 8px rgba(0,0,0,.22))" alt="">'
                      f'<div class="lbl">{t}</div></div>' for s, t, hh in items) + '</div>')
left = (card([], 'SET UTAMA', row([('4467', 'Formula 1', 250), ('0242', 'F3 Whey', 130), ('0106', 'Teamix', 190)], 0)) +
        card([], 'BOOSTER &amp; JET DRINK', row([('0006', 'Aloe', 230), ('2864', 'Fibre Inulin', 150), ('3150', 'NW Formula', 160), ('145K', 'ImmuLift', 190)], 0)))
right = card([], 'MUST HAVE · TABLETS',
             '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;align-content:space-evenly;gap:18px;padding:16px">'
             + ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px"><img src="img/{s}.png" style="height:230px;filter:drop-shadow(0 8px 8px rgba(0,0,0,.22))" alt=""><div class="lbl">{t}</div></div>'
                       for s, t in [('0065', 'Omega 3'), ('0020', 'Calcium Plus'), ('0104', 'Celactivo'), ('0077', 'TC Formula')]) + '</div>')
S[25] = page(AREA('1.45fr 1fr', f'<div style="display:grid;grid-template-rows:1fr 1fr;gap:22px;min-height:0">{left}</div>' + right),
             'ALL TIME RESCUE KIT', '<i>“Set nutrisi wajib ada sempena musim kenduri kendara”</i>', disc=False)

# ================= remaining slides (restyled) =================
CSS2 = """.tc{background:#fff;color:#1b1b1d;border-radius:22px;overflow:hidden;box-shadow:0 0 0 3px rgba(255,230,0,.25),0 18px 44px rgba(0,0,0,.6);display:flex;flex-direction:column}
.tc .ch .t{font-size:34px}
ol.n{list-style:none;counter-reset:n;display:flex;flex-direction:column;justify-content:space-evenly;flex:1;padding:18px 28px 22px;gap:12px}
ol.n li{counter-increment:n;position:relative;padding-left:62px;font-size:33px;line-height:1.3;min-height:46px}
ol.n li::before{content:counter(n);position:absolute;left:0;top:-2px;width:46px;height:46px;border-radius:50%;background:#C8161D;color:#fff;
font-family:'Anton';font-size:26px;display:flex;align-items:center;justify-content:center}
ol.n li b{font-weight:900}
ol.n li small{display:block;font-size:25px;color:#555;margin-top:2px}
ul.c{list-style:none;display:flex;flex-direction:column;justify-content:space-evenly;flex:1;padding:18px 28px 22px;gap:12px}
ul.c li{position:relative;padding-left:56px;font-size:32px;line-height:1.3}
ul.c li::before{content:"✔";position:absolute;left:0;top:-1px;width:40px;height:40px;border-radius:50%;background:#1f9d55;color:#fff;font-size:22px;display:flex;align-items:center;justify-content:center}
.ppl{position:absolute}
.frame{background:#fff;padding:12px;border-radius:22px;box-shadow:0 0 0 3px rgba(255,230,0,.3),0 20px 50px rgba(0,0,0,.65)}
.frame img{display:block;border-radius:14px}
.tag{display:inline-block;background:#FFE600;color:#000;font-weight:900;font-size:22px;padding:6px 16px;border-radius:30px;letter-spacing:1px}
.ndisc{position:absolute;left:250px;right:230px;bottom:22px;text-align:center;font-size:18px;color:#eee}
"""


def tc(title, inner, style=''):
    return f'<div class="tc" style="{style}"><div class="ch"><div class="t">{title}</div></div>{inner}</div>'


def ol(items):
    out = []
    for it in items:
        if isinstance(it, tuple):
            out.append(f'<li><b>{it[0]}</b><small>{it[1]}</small></li>')
        else:
            out.append(f'<li>{it}</li>')
    return '<ol class="n">' + ''.join(out) + '</ol>'


def uc(items):
    return '<ul class="c">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


def P(body, h1, sub='', disc=False, h1cls='', css=''):
    return page(body, h1, sub, disc, h1cls, CSS2 + css)


def ppl(src, x, y, w):
    return f'<img class="ppl" src="img/{src}" style="left:{x}px;top:{y}px;width:{w}px" alt="">'


def phot(src, x, y, w, rot=0):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;background:#fff;padding:10px;border-radius:12px;'
            f'transform:rotate({rot}deg);box-shadow:0 18px 40px rgba(0,0,0,.6),0 0 0 3px rgba(255,230,0,.35)">'
            f'<img src="img/{src}" style="display:block;width:100%;aspect-ratio:1;object-fit:cover;border-radius:6px" alt=""></div>')


def box(x, y, w, h, inner):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;display:flex;flex-direction:column">{inner}</div>'


# 1 cover
REAL = [('real-01.jpg', 'UKUR PINGGANG', -4, 95, 70), ('real-02.jpg', 'SARAPAN SHAKE', 3, 500, 55),
        ('real-03.jpg', 'AKTIF BERGERAK', 3, 105, 545), ('real-04.jpg', 'NAMPAK HASIL', -3, 505, 530)]
pol = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:360px;background:#fff;padding:12px 12px 0;border-radius:10px;'
              f'transform:rotate({r}deg);box-shadow:0 18px 40px rgba(0,0,0,.6),0 0 0 3px rgba(255,230,0,.35)">'
              f'<img src="img/{f}" style="display:block;width:336px;height:336px;object-fit:cover;border-radius:6px" alt="">'
              f'<div style="font-family:Anton;font-size:34px;color:#C8161D;text-align:center;padding:8px 0 10px;letter-spacing:1px">{t}</div></div>'
              for f, t, r, x, y in REAL)
S[1] = P(pol +
         '<div style="position:absolute;left:900px;right:60px;top:170px;text-align:center">'
         '<span class="tag" style="font-size:30px;padding:8px 26px">#3RD SEGMENT</span>'
         '<div style="font-family:Anton;color:#FFE600;font-size:104px;line-height:1.12;margin-top:26px;text-shadow:0 6px 18px rgba(0,0,0,.6)">'
         'ANTARA CABARAN<br>YANG PALING<br>SELALU / KERAP<br>DIALAMI</div>'
         '<div style="margin-top:28px;display:flex;justify-content:center;gap:14px;flex-wrap:wrap">'
         + ''.join(f'<span style="background:rgba(255,255,255,.12);border:2px solid rgba(255,230,0,.6);border-radius:30px;padding:8px 18px;font-weight:700;font-size:22px">{x}</span>'
                   for x in ['Sarapan', 'Craving', 'Perut', 'Tenaga', 'Glowing', 'Naik berat']) +
         '</div></div>', '', h1cls='')

# 2 Cabaran 1
f1 = ('<div style="display:flex;align-items:center;gap:18px;margin:0 22px 22px;padding:12px 18px;background:#FFF4D6;border:2px solid #F2C14E;border-radius:16px">'
      '<img src="img/4467.png" style="height:120px" alt=""><div style="font-size:26px;line-height:1.3"><b style="color:#C8161D">Jawapan mudah:</b><br>'
      'Formula 1 shake: siap dalam 1 minit</div></div>')
S[2] = P(AREA('1fr 1fr',
              tc('FAHAMI APA TERJADI BILA TERSALAH PILIH SARAPAN',
                 ol(['Terlebih lapar pada waktu tengah hari', 'Kita cenderung untuk terlebih makan', 'Selalu rasa craving',
                     'Cepat penat dan senang mengantuk', 'Berat mudah naik tapi susah turun', 'Masalah kesihatan terutama diabetes'])) +
              tc('CIRI-CIRI SARAPAN SIHAT',
                 uc(['Perlu rendah kalori tapi tinggi protein', 'Tinggi nutrisi dan zat vitamin', 'Penuh dengan fiber',
                     'Nak yang mudah &amp; cepat disediakan, tapi biasanya kos mahal']) + f1), 'margin-bottom:110px'),
         'CABARAN 1: NAK MENDAPATKAN “SARAPAN SIHAT”')

# 4 Cabaran 2
S[4] = P(box(60, 150, 1320, 820, tc('FAHAMI KENAPA KITA SELALU LAPAR (BUKAN SEBAB PERUT JE!)',
         ol([('Craving bukan lapar', 'Tu signal otak minta gula atau comfort, bukan tenaga.'),
             ('Kurang protein &amp; serat', 'Bila nutrisi tak cukup, cepat rasa nak makan lagi.'),
             ('Gula darah tak stabil', 'Bila naik-turun mendadak, badan rasa lemau &amp; lapar balik.'),
             ('Kurang tidur &amp; stress', 'Ganggu hormon lapar (ghrelin naik, leptin turun).'),
             ('Dehidrasi', 'Kadang kita rasa lapar, padahal badan haus je pun!')]), 'height:100%')) +
         phot('real-04a.jpg', 1430, 290, 440, 2), 'CABARAN 2: CEPAT LAPAR / SUSAH KAWAL CRAVING')

# 6 Cabaran 3
S[6] = P(box(60, 150, 1350, 820, tc('FAHAMKAN: KENAPA PERUT KITA BUNCIT? BUKAN SEBAB MAKAN BANYAK JE!',
         ol([('Penghadaman tak lancar', 'Bila jarang membuang (tak lawas), toksin &amp; angin terkumpul = perut naik &amp; rasa sebu.<br>Usus tak sihat = nutrisi kurang serap, badan pun susah shaping.'),
             ('Lemak viseral (lemak dalam perut)', 'Lemak ni balut organ dalaman, bukan nampak luar tapi bahaya.<br>Ramai tak tahu berat turun tapi perut masih buncit sebab lemak viseral tak clear.'),
             ('Kurang senaman + tak cukup protein', 'Takde toning, otot lemah, kulit mula kendur.<br>Bila kurang protein, perut cepat lapar &amp; craving pun jadi-jadi.')]), 'height:100%')) +
         phot('real-06.jpg', 1450, 280, 420, -2), 'CABARAN 3: NAK KEMPIS PERUT, KECIL LENGAN / PEHA', h1cls='sm')

# 8 Omega
S[8] = P('<div class="frame" style="position:absolute;left:150px;top:40px;width:1620px"><img src="img/omega-08.jpg" style="width:100%" alt=""></div>', '')

# 9 Transformasi
S[9] = P('<div style="position:absolute;left:0;right:0;top:160px;display:flex;justify-content:center;gap:70px;align-items:flex-start">'
         '<div style="text-align:center"><div class="frame" style="transform:rotate(-2deg)"><img src="img/tf-09a.jpg" style="height:700px" alt=""></div>'
         '<div class="tag" style="margin-top:22px">3 BULAN · TUBUH MAKIN SHAPE</div></div>'
         '<div style="text-align:center;position:relative"><div class="frame" style="transform:rotate(2deg)"><img src="img/tf-09b.jpg" style="height:700px" alt=""></div>'
         '<img src="img/tpfm-09.jpg" style="position:absolute;top:-40px;left:50%;margin-left:-80px;width:160px;border-radius:50%;box-shadow:0 8px 20px rgba(0,0,0,.5)" alt="">'
         '<div class="tag" style="margin-top:22px">−12.95 KG · NOV 2024 → JAN 2025</div></div></div>'
         '<div class="ndisc">Penafian: Keputusan ini adalah tidak tipikal. Hasil individu mungkin berbeza-beza.</div>',
         'PERBEZAAN BILA RESHAPE, TAK SAMA DAH BENTUK BADAN', h1cls='sm')

# 10 Cabaran 4
stat = ('<div style="display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:16px;padding:20px 24px 6px">'
        '<div style="background:#C8161D;color:#fff;border-radius:18px;padding:16px;text-align:center"><div style="font-family:Anton;font-size:92px;line-height:1">10–20%</div><div style="font-size:28px;font-weight:700">Senaman membantu</div></div>'
        '<div style="background:#f4f4f6;border-radius:18px;padding:16px;text-align:center"><div style="font-size:72px">🏃</div><div style="font-size:28px"><b>Kardio / step</b><br>jantung &amp; stamina</div></div>'
        '<div style="background:#f4f4f6;border-radius:18px;padding:16px;text-align:center"><div style="font-size:72px">🏋️</div><div style="font-size:28px"><b>Bebanan</b><br>otot (muscle mass)</div></div></div>')
S[10] = P(box(60, 290, 1290, 680, tc('FAHAMKAN TENTANG FAKTA SENAMAN', stat +
          '<div style="padding:14px 28px;font-size:33px;line-height:1.4;flex:1;display:flex;align-items:center">Walaupun tak banyak, tapi penting untuk kita rasa lebih bertenaga dan tingkatkan metabolisma supaya lebih mudah membakar kalori.</div>'
          '<div style="margin:0 24px 24px;padding:16px 20px;background:#FFF4D6;border:2px solid #F2C14E;border-radius:16px;font-size:28px"><b style="color:#C8161D">Rules penting:</b> bersenam + jangan tambah kalori (cepat kurus)</div>',
          'height:100%')) + phot('real-10.jpg', 1400, 330, 470, 2),
          'CABARAN 4: TIADA MASA BERSENAM /<br>NAK LEBIH TENAGA', h1cls='sm')

# 12 Senaman / workout
phone = ('<div style="position:absolute;left:80px;top:150px;width:420px;height:880px;background:#111;border-radius:50px;padding:16px;box-shadow:0 0 0 3px rgba(255,230,0,.35),0 20px 50px rgba(0,0,0,.7)">'
         '<img src="img/app-12.jpg" style="width:100%;height:100%;object-fit:cover;object-position:top;border-radius:36px" alt=""></div>')
S[12] = P(phone + box(560, 150, 1300, 820,
          tc('SENAMAN PENTING UNTUK KURUS, BUKAN SEKADAR MAKAN JAGA',
             ol([('Boost metabolisma', 'Makin tinggi metabolisma, makin cepat bakar kalori.'),
                 ('Tingkatkan pembakaran lemak', 'Especially lemak tepu kat perut, lengan &amp; peha.'),
                 ('Elak loose skin lepas turun berat', 'Otot terbina, badan lebih firm &amp; cantik shape.'),
                 ('Tingkatkan hormon gembira', 'Bantu lawan stress &amp; craving makanan manis.'),
                 ('Support jantung &amp; kesihatan dalaman', 'Bukan kurus je, tapi sihat menyeluruh.')]).replace('font-size:29px', '') +
             '<div style="margin:0 24px 22px;padding:14px 20px;background:#FFF4D6;border:2px solid #F2C14E;border-radius:16px;font-size:23px;line-height:1.45">'
             '<b style="color:#C8161D;font-size:26px">📱 Guna App We Do Transformations</b><br>✔ Jadual senaman harian, level beginner sampai advanced · ✔ Tak perlu gym, boleh buat kat rumah je<br>'
             '✔ Tracking progress minggu ke minggu · ✔ Nutrition + workout seimbang = <b>PERFECT IDEAL WEIGHT</b></div>', 'height:100%')),
          '<span style="margin-left:420px">SENAMAN / WORKOUT</span>', css='ol.n li{font-size:26px}ol.n li small{font-size:21px}')

# 14 Cabaran 40an
S[14] = P(box(60, 150, 1310, 820, tc('FAHAMKAN TENTANG KESIHATAN WARGA USIA MENUJU EMAS',
          '<div style="padding:18px 28px 0;font-size:26px;color:#555">Beberapa faktor struggle mereka usia seperti ini:</div>' +
          uc(['Metabolisma makin slow', 'Badan cepat penat dan letih', 'Tidur kurang berkualiti (less deep sleep)', 'Cravings manis, berminyak',
              'Hormon tak stabil untuk wanita', 'Sendi, ligamen dan sakit-sakit badan', 'Penyakit 3 serangkai: kencing manis, darah tinggi', 'Kolesterol dan gout'])
          .replace('<ul class="c">', '<ul class="c" style="display:grid;grid-template-columns:1fr 1fr;align-content:space-evenly">'), 'height:100%')) +
          phot('real-14a.jpg', 1455, 160, 380, -2) + phot('real-14b.jpg', 1395, 600, 220, 2) + phot('real-14c.jpg', 1650, 620, 220, -2),
          'CABARAN UNTUK USIA 40an KE ATAS')

# 18a Skin routine
STEPS = [('CLEANSE', '0766', 'Cleanser', 'Bersihkan wajah pagi &amp; malam'),
         ('TONE', '0767', 'Toner', 'Menyeimbangkan &amp; menyegarkan kulit'),
         ('TREAT', '0768', 'Serum', 'Rawat &amp; kurangkan garis halus, tingkatkan keanjalan'),
         ('MOISTURIZE', '0769', 'Moisturizer', 'Lembapkan &amp; lindungi kulit sepanjang hari'),
         ('PROTECT', '0899', 'SPF 30', 'Lindungi kulit dari sinar UV &amp; kekalkan kulit sihat'),
         ('PURIFY', '0773', 'Clay Mask', 'Gunakan 1–2 kali seminggu untuk kulit lebih bersih')]
SKCSS = """.sk{position:absolute;left:60px;right:60px;top:345px;height:600px;display:flex;align-items:stretch;gap:0}
.st{flex:1;position:relative;background:linear-gradient(180deg,#f7f8fa 0%,#d9dde4 100%);border-radius:26px;margin:0 9px;display:flex;flex-direction:column;align-items:center;
box-shadow:0 0 0 2px rgba(255,255,255,.4),0 20px 44px rgba(0,0,0,.6);padding:52px 14px 18px;text-align:center;color:#1b1b1d}
.st .no{position:absolute;top:-30px;left:50%;margin-left:-32px;width:64px;height:64px;border-radius:50%;background:linear-gradient(135deg,#D3141C,#7a1546);
color:#fff;font-family:Anton;font-size:34px;display:flex;align-items:center;justify-content:center;border:4px solid #FFE600}
.st .lb{font-family:Anton;font-size:30px;color:#C8161D;letter-spacing:1px}
.st .im{flex:1;display:flex;align-items:flex-end;justify-content:center;padding:6px 0 10px}
.st .im img{max-height:340px;max-width:190px;filter:drop-shadow(0 14px 12px rgba(0,0,0,.28))}
.st .nm{font-weight:900;font-size:26px}.st .ds{font-size:20px;color:#555;line-height:1.3;margin-top:4px;min-height:50px}
.st.mask{background:linear-gradient(180deg,#f3fbf5,#dcefe2)}
.badges{position:absolute;left:250px;right:250px;bottom:34px;display:flex;justify-content:space-between;gap:10px}
.badges span{background:rgba(0,0,0,.45);border:1.5px solid rgba(255,255,255,.35);border-radius:30px;padding:9px 16px;font-size:19px;font-weight:700;white-space:nowrap}
.r7{position:absolute;left:0;right:0;top:125px;text-align:center}
.r7 b{font-family:Anton;font-weight:400;font-size:58px;color:#fff;letter-spacing:2px}.r7 b span{color:#FFE600}
.r7 div{display:inline-block;margin-top:8px;background:linear-gradient(90deg,#D3141C,#7a1546 55%,#2a2f8f);padding:8px 26px;border-radius:30px;font-weight:700;font-size:24px;letter-spacing:1px}
"""
steps = ''.join(f'<div class="st{" mask" if i == 5 else ""}"><div class="no">{i + 1}</div><div class="lb">{lb}</div>'
                f'<div class="im"><img src="img/{s}.png" alt=""></div><div class="nm">{nm}</div><div class="ds">{ds}</div></div>'
                for i, (lb, s, nm, ds) in enumerate(STEPS))
S['18a'] = P('<div class="r7"><b>RESULT IN <span>7 DAYS</span></b><br><div>KULIT LEBIH BERSIH · LEBIH LICIN · LEBIH CERAH · LEBIH BERSERI</div></div>'
             f'<div class="sk">{steps}</div>'
             '<div class="badges">' + ''.join(f'<span>{x}</span>' for x in ['🧪 Teruji secara klinikal', '🌿 Bebas paraben', '🔬 Dermatology tested',
                                                                            '🛡️ Sesuai semua jenis kulit', '☀️ Perlindungan UVA/UVB']) + '</div>',
             'MUST HAVE <span style="color:#fff">HERBALIFE SKIN</span> · 6 LANGKAH MUDAH', h1cls='sm', css=SKCSS)

# 18b Skin benefits + extra care
BEN = [('🫧', 'Membersih secara menyeluruh', 'Menanggalkan kotoran, minyak berlebihan &amp; kekotoran'),
       ('💧', 'Menyeimbang &amp; menyegarkan', 'Mengekalkan kelembapan semula jadi dan pH kulit'),
       ('✨', 'Mengurangkan garis halus', 'Membantu memperbaiki penampilan garis halus &amp; kedutan'),
       ('🛡️', 'Melembap &amp; melindungi', 'Kulit lebih lembut, licin &amp; terhidrat sepanjang hari'),
       ('🌸', 'Mencerah &amp; berseri', 'Kulit tampak lebih cerah, sekata &amp; berseri sihat')]
ben = ''.join(f'<div style="display:flex;gap:16px;align-items:center"><div style="width:62px;height:62px;flex:none;border-radius:50%;background:#FFF4D6;border:2px solid #F2C14E;display:flex;align-items:center;justify-content:center;font-size:32px">{e}</div>'
              f'<div><div style="font-weight:900;font-size:30px">{a}</div><div style="font-size:23px;color:#555">{b}</div></div></div>' for e, a, b in BEN)
EXTRA = [('0770', 'Firming Eye Gel', 'Segarkan kulit halus sekitar mata'), ('0771', 'Hydrating Eye Cream', 'Bantu garis halus sekitar mata, waktu tidur'),
         ('0774', 'Replenishing Night Cream', 'Krim kaya, bantu lembapkan kulit waktu malam'), ('111K', 'Vitamin Facial Mask', 'Hidrasi &amp; nutrisi untuk kulit')]
ext = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px"><div style="height:340px;display:flex;align-items:flex-end">'
              f'<img src="img/{s}.png" style="height:{ {'0770': 280, '0771': 280, '0774': 335}.get(s, 300)}px;max-width:200px;object-fit:contain;filter:drop-shadow(0 12px 10px rgba(0,0,0,.25))" alt=""></div>'
              f'<div style="font-weight:900;font-size:22px">{n}</div><div style="font-size:18px;color:#555;line-height:1.25">{d}</div></div>' for s, n, d in EXTRA)
inside = ('<div style="display:flex;align-items:center;gap:18px;margin:0 22px 20px;padding:12px 18px;background:#FFF4D6;border:2px solid #F2C14E;border-radius:16px">'
          '<img src="img/0056.png" style="height:110px" alt=""><div style="font-size:24px;line-height:1.3"><b style="color:#C8161D">Cantik luar + dalam:</b> '
          'gandingkan rutin SKIN dengan Collagen Plus Powder</div></div>')
S['18b'] = P(AREA('1fr 1.25fr',
              tc('MANFAAT UTAMA', f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly;padding:20px 28px">{ben}</div>') +
              tc('RAWATAN TAMBAHAN · MATA &amp; MALAM',
                 f'<div style="flex:1;display:grid;grid-template-columns:repeat(4,1fr);gap:12px;padding:20px 18px;align-items:start">{ext}</div>' + inside),
              'margin-bottom:110px'),
             'SAYANGI KULIT, <span style="color:#fff">YAKIN DIRI!</span> ♡')

# 19 skin transformation
S[19] = P('<div style="position:absolute;left:0;right:0;top:150px;display:flex;justify-content:center;gap:60px;align-items:flex-start">'
          '<div class="frame" style="transform:rotate(-1.5deg)"><img src="img/sk-19a.jpg" style="height:780px" alt=""></div>'
          '<div class="frame" style="transform:rotate(1.5deg)"><img src="img/sk-19b.jpg" style="height:780px" alt=""></div></div>',
          'TRANSFORMASI CABARAN KULIT MUKA')

# 20 Cabaran 6
S[20] = P(box(60, 290, 1340, 690, tc('TERDAPAT PELBAGAI PUNCA YANG BOLEH MENYEBABKAN KEKURANGAN BERAT BADAN',
          '<div style="display:grid;grid-template-columns:1fr 1.25fr;flex:1">'
          '<div style="border-right:2px solid #eee;display:flex;flex-direction:column"><div style="padding:18px 28px 0;font-weight:900;font-size:26px;color:#C8161D">PUNCA</div>'
          + ol(['Masalah genetik atau keturunan', 'Kurang makanan dan minuman yang berkhasiat', 'Stres atau tekanan emosi']) + '</div>'
          '<div style="display:flex;flex-direction:column"><div style="padding:18px 28px 0;font-weight:900;font-size:26px;color:#1f9d55">LANGKAH UNTUK NAIKKAN BERAT</div>'
          + uc(['Amalkan diet seimbang untuk menambah berat badan', 'Senaman untuk menambah berat badan', 'Membina otot',
                'Suplemen yang mengandungi vitamin dan mineral']) + '</div></div>', 'height:100%')) +
          phot('real-20.jpg', 1430, 310, 460, 2),
          'CABARAN 6: TERLAMPAU KURUS<br>(nak naikkan berat)', h1cls='sm', css='ol.n li,ul.c li{font-size:30px}')

# 24 video
S[24] = P('<div style="position:absolute;left:50%;margin-left:-250px;top:140px;width:500px;height:900px;background:#111;border-radius:50px;padding:16px;box-shadow:0 0 0 3px rgba(255,230,0,.35),0 20px 50px rgba(0,0,0,.7)">'
          '<img src="img/vid-24.jpg" style="width:100%;height:100%;object-fit:cover;border-radius:36px" alt="">'
          '<div style="position:absolute;left:50%;top:50%;margin:-55px 0 0 -55px;width:110px;height:110px;border-radius:50%;background:rgba(200,22,29,.9);display:flex;align-items:center;justify-content:center;font-size:50px;padding-left:10px;box-shadow:0 8px 24px rgba(0,0,0,.5)">▶</div></div>'
          '<div style="position:absolute;left:120px;top:420px;width:460px;text-align:center"><span class="tag" style="font-size:30px">▶ TONTON VIDEO</span>'
          '<div style="font-size:30px;font-weight:700;margin-top:20px;line-height:1.35">Cara buat air jamu kempis perut, langkah demi langkah</div></div>',
          'RESEPI AIR JAMU KEMPIS PERUT')

# Zoom-friendly: scale body text (14–60px) per slide; titles (h1) and small print untouched.
import re
FS = {5: 1.1, 11: 1.1, 13: 1.1, 15: 1.05, 16: 1.22, 25: 1.1}  # dense product slides
def bump(html, f):
    return re.sub(r'font-size:(\d+(?:\.\d+)?)px', lambda m: f'font-size:{float(m.group(1)) * f:.1f}px' if 17 <= float(m.group(1)) <= 60 else m.group(0), html)
for k in S:
    S[k] = bump(S[k], FS.get(k, 1.2))

for k, v in S.items():
    open(f'slide-{k:02d}.html' if isinstance(k, int) else f'slide-{k}.html', 'w').write(v)
print(len(S))
