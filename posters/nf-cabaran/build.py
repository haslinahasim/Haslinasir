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
         imgs([('0242', 330)], 0) +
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
         imgs([('1521', 250)], 0) +
         bl([('Ada 9g protein', 'Support muscle recovery &amp; energy'),
             ('Carbohydrate blend', 'Bagi tenaga sustain masa workout'),
             ('24 vitamin &amp; mineral', 'Untuk support performance &amp; immune system'),
             ('Tanpa susu (lactose-free)', 'Sesuai untuk yang ada lactose intolerance'),
             ('Tested untuk banned substances', 'Atlet pun boleh minum tanpa risau')])) +
    card(['11'], 'H24 RS PRO',
         imgs([('1459', 250)], 0) +
         bl([('40g protein berkualiti tinggi', 'Bantu muscle repair &amp; growth lepas workout berat'),
             ('6g BCAA', 'Kurangkan muscle soreness &amp; speed up recovery'),
             ('Glutamine tambahan', 'Support immune system &amp; muscle recovery'),
             ('Tiada gula tambahan &amp; low fat', 'Sesuai untuk cut fat &amp; build lean muscle'),
             ('Tanpa susu (lactose-free)', 'Tested for banned substances')])) +
    card(['12'], 'H24 CR7 DRIVE',
         imgs([('1463', 250)], 0) +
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
       + '</ul></div><img src="img/ppl-15.jpg" style="position:absolute;left:1549px;top:340px;width:344px" alt="">')
S[15] = page(s15, 'CABARAN 5 : Tak Nak Cengkung, Nak Lebih<br>Awet Muda &amp; Lebih Cantik Glowing', disc=False, h1cls='sm')

# ---- 16 ----
S[16] = page(AREA('1fr 1fr 1fr',
    card(['2', '5'], 'HERBAL ALOE + MIXED FIBRES',
         imgs(['0006', '2631', '+', ('2864', 130)], 175) +
         bl(['Aloe &amp; Mixed Fibre membantu improve penghadaman, penyerapan nutrien, kurangkan bloated di perut'])) +
    card(['13'], 'IMMULIFT',
         imgs([('145K', 170)], 0) +
         bl(['Kuatkan sistem imun – badan kurang senang jatuh sakit', 'Cantikkan kulit dari dalam – kulit lebih cerah dan sihat',
             'Lawan radikal bebas – lindungi sel kulit'])) +
    card(['14'], 'COLLAGEN PLUS POWDER',
         imgs([('0056', 150)], 0) +
         bl(['Tegangkan &amp; cantikkan kulit', 'Saiz halus, cepat serap · Marine collagen premium',
             'Kurangkan garis halus &amp; lambatkan penuaan', 'Tiada gula tambahan – sesuai diet &amp; jaga kalori'])) +
    card(['9'], 'MULTIVITAMIN &amp; MINERALS',
         imgs([('3115', 200)], 0) +
         bl(['Micronutrient cukup – vitamin &amp; mineral penting untuk kulit glowing &amp; firm']),
         'grid-column:1/2') +
    card(['15'], 'CELACTIVO',
         '<div style="display:flex;align-items:center;gap:8px;flex:1">' + imgs([('0104', 200)], 0) +
         bl(['Aktifkan sel badan – bantu pembakaran lemak', 'Tinggi antioksidan – lawan radikal bebas &amp; lambatkan penuaan',
             'Support metabolisme – badan senang bakar lemak', 'Kurangkan radang &amp; stress – hormon lebih stabil',
             'Badan lebih bertenaga &amp; ringan, kurang cepat penat']) + '</div>',
         'grid-column:2/4'),
    'grid-template-rows:1.18fr 1fr'),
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
              for n, s, h, t in [('1', '4467', 420, 'F1 Nutritious<br>Protein Drink'), ('4', '0242', 330, 'F3 Blended Soy &amp;<br>Whey Protein Powder'),
                                 ('7', '0102', 330, 'Guarana<br>Powder Plus'), ('9', '3115', 330, 'Multivitamin<br>&amp; Minerals')])
S[21] = page(AREA('1fr', card([], 'SET NAIKKAN BERAT: NUTRISI + PROTEIN + TENAGA',
                              f'<div style="flex:1;display:flex;justify-content:space-evenly;align-items:flex-end;padding:20px 30px 34px">{t21}</div>')),
             'BAGAIMANA HERBALIFE NUTRITION BANTU?')

# ---- 22 ----
S[22] = page(AREA('1fr 1fr 1fr',
    card(['23'], 'HIGH PROTEIN PREMIX COFFEE',
         imgs([('012K', 380)], 0) + '<div class="lbl" style="font-size:22px;margin-top:6px">Café Latte</div>' +
         bl(['Rendah kafein', 'Rendah kalori', 'Rendah asid'])) +
    card(['24'], 'HERBAL RETREAT POWDER',
         imgs([('044K', 380)], 0) +
         bl(['Menenangkan badan &amp; saraf (peppermint + chamomile)', 'Bantu tidur lebih lena &amp; berkualiti'])) +
    card(['25'], 'TURMERIX 336MG <span style="background:#FFE600;color:#C8161D;font-size:22px;padding:2px 10px;border-radius:8px;margin-left:6px;vertical-align:middle">MUST HAVE</span>',
         imgs([('218K', 380)], 0) +
         bl([('Jamu moden', 'Stabilkan hormon (PCOS, thyroid, pre-menopause)'), 'Untuk sakit sendi &amp; otot']))),
    'MUST HAVE ITEM')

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
left = (card([], 'SET UTAMA', row([('4467', 'Formula 1', 250), ('0242', 'F3 Whey', 190), ('0106', 'Teamix', 190)], 0)) +
        card([], 'BOOSTER &amp; JET DRINK', row([('0006', 'Aloe', 230), ('2864', 'Fibre Inulin', 150), ('3150', 'NW Formula', 160), ('145K', 'ImmuLift', 190)], 0)))
right = card([], 'MUST HAVE · TABLETS',
             '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;align-content:space-evenly;gap:18px;padding:16px">'
             + ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px"><img src="img/{s}.png" style="height:230px;filter:drop-shadow(0 8px 8px rgba(0,0,0,.22))" alt=""><div class="lbl">{t}</div></div>'
                       for s, t in [('0065', 'Omega 3'), ('0020', 'Calcium Plus'), ('0104', 'Celactivo'), ('0077', 'TC Formula')]) + '</div>')
S[25] = page(AREA('1.45fr 1fr', f'<div style="display:grid;grid-template-rows:1fr 1fr;gap:22px;min-height:0">{left}</div>' + right),
             'ALL TIME RESCUE KIT', '<i>“Set nutrisi wajib ada sempena musim kenduri kendara”</i>', disc=False)

for k, v in S.items():
    open(f'slide-{k:02d}.html', 'w').write(v)
print(sorted(S))
