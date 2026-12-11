# Awareness deck (obesiti): redesign of the 8-slide awareness PDF.
# WDT red-black theme with a darkened background, Anton titles, Montserrat body text,
# real-style photos (AI-generated, illustrative only) for the complication slides.

CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:'Montserrat',Arial,sans-serif;color:#fff}
.poster{width:1920px;height:1080px;position:relative;overflow:hidden;
background:linear-gradient(rgba(8,2,3,.62),rgba(8,2,3,.62)),#000 url(img/bg.jpg) center/cover no-repeat}
.lw{position:absolute;left:58px;bottom:34px;height:62px;mix-blend-mode:screen}
.lh{position:absolute;right:58px;bottom:44px;height:38px;mix-blend-mode:screen}
.kick{color:#F5C242;font-weight:800;font-size:22px;letter-spacing:6px}
h1{font-family:'Anton',Impact,sans-serif;font-weight:400;font-size:92px;line-height:1.02;letter-spacing:1px;text-transform:uppercase}
h1 em{font-style:normal;color:#F5C242}
.gold{color:#F5C242}
.dark{background:linear-gradient(160deg,rgba(70,10,12,.88),rgba(18,4,5,.92));border:2px solid rgba(232,184,74,.75);border-radius:24px;
box-shadow:0 18px 40px rgba(0,0,0,.55)}
.white{background:#fff;color:#1b1b1d;border-radius:24px;box-shadow:0 18px 40px rgba(0,0,0,.55)}
.photo{border-radius:20px;object-fit:cover;border:4px solid #fff;box-shadow:0 16px 36px rgba(0,0,0,.6)}
.pill{display:inline-block;background:linear-gradient(180deg,#FFD567,#E8AE2E);color:#2a1300;font-weight:800;font-size:24px;letter-spacing:2px;
padding:9px 26px;border-radius:40px}
.src{font-size:15px;color:#bdb3b3;line-height:1.4}
.note{position:absolute;right:58px;bottom:14px;font-size:13px;color:#8d8585}
'''

HEAD = ('<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>Awareness Obesiti</title>'
        '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Montserrat:wght@500;600;700;800;900&display=swap" rel="stylesheet">')


def page(body, css='', logos=True, ai=False):
    return (HEAD + f'<style>{CSS}{css}</style></head><body><div class="poster">' + body
            + ('<img class="lw" src="img/logo-wdt.jpg" alt="WDT"><img class="lh" src="img/logo-hl.jpg" alt="Herbalife">' if logos else '')
            + ('<div class="note">Gambar hiasan</div>' if ai else '') + '</div></body></html>')


S = {}

# 1 ---------------------------------------------------------------- news + stats
stat = lambda big, txt, w='100%': (
    f'<div class="dark" style="width:{w};padding:22px 30px;display:flex;align-items:center;gap:26px">'
    f'<div style="font-family:Anton;font-size:84px;line-height:1;color:#F5C242;white-space:nowrap">{big}</div>'
    f'<div style="font-size:27px;font-weight:700;line-height:1.3">{txt}</div></div>')
S[1] = page(
    '<div style="position:absolute;left:58px;top:56px;width:1000px">'
    '<div class="kick">REALITI MALAYSIA HARI INI</div>'
    '<h1 style="margin-top:10px">Apakah kita masih <em>belum mahu berubah?</em></h1></div>'
    '<img src="img/news-crop.jpg" class="photo" style="position:absolute;left:70px;top:330px;width:560px;height:600px;transform:rotate(-3deg)" alt="Keratan akhbar Rakyat Malaysia Semakin Gemuk">'
    '<img src="img/waist.jpg" class="photo" style="position:absolute;left:560px;top:520px;width:380px;height:400px;transform:rotate(4deg)" alt="">'
    '<div style="position:absolute;left:1030px;top:290px;width:832px;display:flex;flex-direction:column;gap:22px">'
    + stat('1 DARI 2', 'individu dewasa di Malaysia mengalami berat badan berlebihan dan obes')
    + stat('11 JUTA', 'orang dewasa terkesan, daripada kira-kira 22 juta rakyat dewasa berusia 18 tahun ke atas')
    + stat('54.4%', 'rakyat dewasa berlebihan berat badan (NHMS 2023), naik daripada 50.1% pada tahun 2019')
    + '<div class="src" style="padding:0 6px">Sumber: Laporan Tinjauan Kebangsaan Kesihatan dan Morbiditi (NHMS) 2023, Kementerian Kesihatan Malaysia. Laporan berita, Shah Alam, 4 Jun 2024.</div>'
    '</div>', ai=True)


# 2, 3 -------------------------------------------------------------- complications
def comp(items, sub, part):
    rows = ''.join(
        f'<div class="dark" style="display:flex;align-items:center;gap:30px;padding:18px;height:240px">'
        f'<img src="img/{img}" style="width:340px;height:204px;object-fit:cover;border-radius:16px;flex:none" alt="">'
        f'<div><div style="display:flex;align-items:center;gap:16px"><div style="width:52px;height:52px;border-radius:50%;background:#C8161D;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:26px;flex:none">{i}</div>'
        f'<div class="gold" style="font-size:44px;font-weight:900;line-height:1.1">{h}</div></div>'
        f'<div style="font-size:34px;font-weight:600;line-height:1.35;margin-top:12px">{t}</div></div></div>'
        for i, (img, h, t) in enumerate(items, start=1 + 3 * (part - 1)))
    return page(
        '<div style="position:absolute;left:58px;top:46px;right:58px;display:flex;align-items:flex-end;justify-content:space-between">'
        f'<div><div class="kick">BUKAN SEKADAR BERAT NAIK · {part}/2</div><h1 style="margin-top:8px">Komplikasi berkaitan <em>obesiti</em></h1></div>'
        f'<div class="pill" style="margin-bottom:14px">{sub}</div></div>'
        f'<div style="position:absolute;left:58px;right:58px;top:222px;display:flex;flex-direction:column;gap:26px">{rows}</div>',
        css='.lw,.lh{display:none}', ai=True)


S[2] = comp([
    ('bp.jpg', 'Penyakit jantung &amp; tekanan darah tinggi', 'Lemak berlebihan ganggu aliran darah, jantung kena kerja lebih kuat'),
    ('brain.jpg', 'Stroke &amp; masalah otak', 'Risiko saluran darah tersumbat dan tekanan darah tak stabil'),
    ('glucose.jpg', 'Diabetes Type 2', 'Obesiti buat badan kurang sensitif pada insulin, gula dalam darah meningkat')],
    'JANTUNG · OTAK · GULA', 1)
S[3] = comp([
    ('knee.jpg', 'Masalah sendi &amp; lutut', 'Berat berlebihan beri tekanan pada sendi, cepat sakit dan susah bergerak'),
    ('snore.jpg', 'Tidur terganggu (sleep apnea)', 'Lemak di leher dan dada sekat saluran pernafasan semasa tidur'),
    ('hormone.jpg', 'Hormon tak stabil &amp; kesuburan terganggu', 'Wanita mudah alami PCOS dan haid tak teratur; lelaki kurang hormon testosteron')],
    'SENDI · TIDUR · HORMON', 2)

# 4 ---------------------------------------------------------------- SLIM-TARGET chart
ROWS = [('Diabetes Jenis 2, IGT (HbA1c)', 3, '3% atau lebih, semakin banyak turun semakin baik', 's'),
        ('Dislipidemia (Trigliserida Tinggi)', 10, '10% atau lebih', 's'),
        ('Dislipidemia (LDL-C Tinggi)', 5, 'Cenderung bertambah baik pada 5% atau lebih, semakin banyak turun semakin baik', 's'),
        ('Hipertensi', 3, '3% atau lebih', 's'),
        ('MASLD', 3, '3% atau lebih, semakin banyak turun semakin baik', 's'),
        ('Hiperurisemia dan Gout', 5, 'Cenderung bertambah baik pada 5% atau lebih', 's'),
        ('Penyakit Buah Pinggang Berkaitan Obesiti', 5, 'Belum jelas', 'd'),
        ('Osteoartritis', 5, 'Cenderung bertambah baik pada 5% atau lebih', 's')]
X0, XW = 560, 1080  # chart area inside card: 0% at X0, 15% at X0+XW
bars = ''
for i, (lab, start, txt, kind) in enumerate(ROWS):
    y = 112 + i * 70
    left = X0 + XW * start / 15
    style = ('background:linear-gradient(90deg,#C8161D,#E8452E);color:#fff' if kind == 's'
             else 'border:3px dashed #999;color:#666;background:#f4f4f4')
    fs = 22 if len(txt) < 50 else 19
    bars += (f'<div style="position:absolute;left:30px;top:{y}px;width:{X0 - 50}px;height:58px;display:flex;align-items:center;font-size:25px;font-weight:700;line-height:1.1">{lab}</div>'
             f'<div style="position:absolute;left:{left:.0f}px;top:{y + 4}px;width:{X0 + XW - left:.0f}px;height:50px;border-radius:8px 26px 26px 8px;{style};'
             f'display:flex;align-items:center;justify-content:center;font-weight:800;font-size:{fs}px;padding:0 14px;text-align:center">{txt}</div>')
ticks = ''.join(
    f'<div style="position:absolute;left:{X0 + XW * v / 15 - 30:.0f}px;top:62px;width:60px;text-align:center;font-weight:800;font-size:24px">{v}</div>'
    f'<div style="position:absolute;left:{X0 + XW * v / 15:.0f}px;top:100px;width:2px;height:578px;background:{"#bbb" if v else "#333"}"></div>'
    for v in (0, 5, 10, 15))
S[4] = page(
    '<div style="position:absolute;left:58px;top:40px;right:58px;display:flex;align-items:flex-end;justify-content:space-between">'
    '<div><div class="kick">KAJIAN SLIM-TARGET · BUKTI DARI JEPUN</div><h1 style="margin-top:8px;font-size:84px">Jadi, berapa banyak <em>perlu turun?</em></h1></div></div>'
    '<div class="white" style="position:absolute;left:58px;top:200px;width:1804px;height:720px">'
    '<div style="position:absolute;left:30px;top:28px;font-weight:900;font-size:27px;color:#C8161D">Penurunan berat badan diperlukan untuk memperbaiki masalah kesihatan berkaitan obesiti</div>'
    f'<div style="position:absolute;left:{X0 + XW - 330}px;top:30px;width:330px;text-align:right;font-weight:700;font-size:18px;color:#666;display:none">Penurunan berat badan (%)</div>'
    + ticks + bars +
    f'<div style="position:absolute;left:{X0 + XW + 20}px;top:62px;font-weight:700;font-size:20px;color:#666;width:120px;line-height:1.15">Turun berat badan (%)</div>'
    '<div class="src" style="position:absolute;left:30px;bottom:10px;font-size:14px;color:#777">Yokote, Koshizaka, SLIM-TARGET study group. Unpublished observation.</div></div>'
    '<div style="position:absolute;left:58px;right:58px;top:938px;display:flex;justify-content:center">'
    '<div style="background:linear-gradient(180deg,#FFD567,#E8AE2E);color:#2a1300;border-radius:20px;padding:14px 40px;display:flex;align-items:center;gap:24px;box-shadow:0 14px 30px rgba(0,0,0,.5)">'
    '<div style="font-family:Anton;font-size:52px;line-height:1">TURUN ±5%</div>'
    '<div style="font-size:24px;font-weight:700;line-height:1.25">untuk membantu kebanyakan masalah metabolik<br><span style="font-weight:600;font-size:20px">Penurunan kira-kira 5% daripada berat badan semasa boleh memperbaiki kebanyakan masalah metabolik</span></div></div></div>',
    css='.lw{bottom:22px;height:52px}.lh{bottom:30px;height:32px}')

# 5 ---------------------------------------------------------------- family
PRODS = [('4468', 360, 1310, 'Formula 1 Shake'), ('0106', 225, 1505, 'Teamix'), ('0006', 300, 1640, 'Herbal Aloe'), ('2864', 180, 1748, 'Fibre')]
prods = ''.join(f'<img src="img/{s}.png" style="position:absolute;left:{x}px;bottom:{1080 - 935}px;height:{h}px;filter:drop-shadow(0 14px 14px rgba(0,0,0,.55))" alt="{n}">' for s, h, x, n in PRODS)
S[5] = page(
    '<img src="img/family2-crop.jpg" style="position:absolute;right:0;top:0;width:1350px;height:1080px;object-fit:cover" alt="Keluarga minum shake bersama">'
    '<div style="position:absolute;left:0;top:0;width:900px;height:1080px;background:linear-gradient(90deg,rgba(14,3,4,1) 0%,rgba(14,3,4,1) 66%,rgba(14,3,4,0) 100%)"></div>'
    + prods +
        '<div style="position:absolute;left:80px;top:150px;width:640px">'
    '<div class="kick">SIHAT SEKELUARGA</div>'
    '<h1 style="margin-top:14px;font-size:84px">Kongsi apa yang kita rasa dalam program kepada <em>orang yang kita sayang</em></h1>'
    '<div style="margin-top:40px;display:flex;align-items:center;gap:20px">'
    '<div style="width:8px;height:130px;background:#F5C242;border-radius:4px;flex:none"></div>'
    '<div style="font-size:36px;font-weight:700;line-height:1.3">Produk Herbalife bukan hanya untuk <span class="gold">K*RUS</span>, tapi untuk seisi keluarga.</div></div></div>',
    css='.lh{bottom:40px}', ai=True)

# 6 ---------------------------------------------------------------- meal replacement stats
big = lambda v, u, l: (
    f'<div class="dark" style="flex:1;padding:50px 20px;text-align:center">'
    f'<div style="font-family:Anton;font-size:120px;line-height:1;color:#F5C242">↓{v}<span style="font-size:60px"> {u}</span></div>'
    f'<div style="font-size:30px;font-weight:900;letter-spacing:3px;margin-top:10px">{l}</div></div>')
pt = lambda ic, t: (f'<div style="display:flex;gap:20px;align-items:flex-start"><div style="width:52px;height:52px;border-radius:50%;background:#C8161D;display:flex;align-items:center;justify-content:center;font-size:26px;flex:none">{ic}</div>'
                    f'<div style="font-size:31px;font-weight:600;line-height:1.35;padding-top:4px">{t}</div></div>')
S[6] = page(
    '<div style="position:absolute;left:58px;top:46px;right:58px">'
    '<div class="kick">KAJIAN KLINIKAL: KEBERKESANAN MEAL REPLACEMENT</div>'
    '<h1 style="margin-top:8px;font-size:72px">Meal replacement membantu <em>pengurusan berat badan</em></h1></div>'
    '<div class="white" style="position:absolute;left:58px;right:58px;top:230px;padding:28px 40px;display:flex;flex-direction:column;gap:20px">'
    + pt('🥤', 'Mengawal kalori, portion dan nutrisi, <b>bukan ditambah selepas makan</b>.')
    + pt('📊', '7 kajian: <b>±4.0 kg lebih</b> pada 6 bulan dan <b>±3.8 kg lebih</b> pada 12 bulan berbanding diet biasa.')
    + pt('🏃', 'Maintenance perlukan pemakanan sihat, aktiviti fizikal dan follow-up.') + '</div>'
    '<div style="position:absolute;left:58px;right:58px;top:560px">'
    '<div class="kick" style="font-size:20px;margin-bottom:14px">META-ANALISIS 2025 · 70 KAJIAN RAWAK TERKAWAL</div>'
    '<div style="display:flex;gap:26px">' + big('3.35', 'kg', 'BERAT BADAN') + big('2.77', 'kg', 'LEMAK BADAN') + big('2.82', 'cm', 'LILIT PINGGANG') + '</div></div>'
    '<div class="src" style="position:absolute;left:300px;right:300px;bottom:22px;text-align:center;font-size:14px">'
    'Rujukan: Yan M. et al. Crit Rev Food Sci Nutr. 2025;65(30):7270–7278. DOI: 10.1080/10408398.2025.2465768 · Franz MJ. et al. J Am Diet Assoc. 2007;107(10):1755–1767. DOI: 10.1016/j.jada.2007.07.017<br><i>*Purata dapatan kajian; hasil individu mungkin berbeza.</i></div>',
    css='.lw{height:52px;bottom:26px}.lh{height:32px;bottom:34px}')

# 7 ---------------------------------------------------------------- weight-loss outcomes chart
S[7] = page(
    '<div style="position:absolute;left:58px;top:46px;width:640px">'
    '<div class="kick" style="letter-spacing:3px">KAJIAN KLINIKAL: PENURUNAN BERAT BADAN</div>'
    '<div style="margin-top:22px;font-size:48px;font-weight:800;line-height:1.25">Penggantian makanan terbukti memberi penurunan berat badan yang <span class="gold">setanding dengan beberapa kaedah diet lain</span>, dengan kenaikan semula berat yang <span class="gold">lebih terkawal</span>.</div>'
    '<div class="dark" style="margin-top:40px;padding:22px 26px;display:flex;gap:18px;align-items:center">'
    '<div style="width:60px;height:8px;border-radius:4px;background:#1f3bd6;flex:none"></div>'
    '<div style="font-size:26px;font-weight:700;line-height:1.3">Garis biru = <span class="gold">Penggantian hidangan</span></div></div></div>'
    '<div class="white" style="position:absolute;left:740px;top:60px;width:1122px;height:860px;padding:26px 26px 18px;display:flex;flex-direction:column">'
    '<img src="img/chart-crop.jpg" style="width:100%;flex:1;object-fit:contain" alt="Graf penurunan berat badan mengikut kaedah">'
    '<div class="src" style="color:#666;font-size:14px;margin-top:10px">Franz MJ, VanWormer JJ, Crain AL, Boucher JL, Histon T, Caplan W, Bowman JD, Pronk NP. Weight-Loss Outcomes: A Systematic Review and Meta-Analysis of Weight-Loss Clinical Trials with a Minimum 1-Year Follow-Up. J Am Diet Assoc. 2007;107(10).</div></div>')

# 8 ---------------------------------------------------------------- 3 clinical studies
card = lambda title, sub, pts: (
    f'<div class="dark" style="flex:1;padding:26px 28px;display:flex;flex-direction:column;gap:14px">'
    f'<div><div class="gold" style="font-weight:900;font-size:28px;line-height:1.15">{title}</div><div style="font-size:19px;font-weight:700;color:#ddd;letter-spacing:1px;margin-top:4px">{sub}</div></div>'
    + ''.join(f'<div style="display:flex;gap:12px;font-size:24px;font-weight:600;line-height:1.35"><span class="gold" style="font-weight:900">▸</span><span>{p}</span></div>' for p in pts)
    + '</div>')
S[8] = page(
    '<div style="position:absolute;left:58px;right:58px;top:36px;text-align:center">'
    '<div class="kick">KAJIAN KLINIKAL</div>'
    '<h1 style="margin-top:6px;font-size:66px">Diet konvensional vs diet dengan <em>protein shake Herbalife</em></h1></div>'
    '<div class="white" style="position:absolute;left:58px;right:58px;top:196px;padding:18px 34px;display:flex;gap:24px;align-items:center">'
    '<div style="font-family:Anton;font-size:64px;color:#C8161D;line-height:1">3</div>'
    '<div style="font-size:24px;font-weight:700;line-height:1.35">kajian klinikal bebas yang berasingan menunjukkan bahawa <b style="color:#C8161D">Herbalife Formula 1 lebih berkesan untuk pengurusan berat badan berbanding diet konvensional</b>. '
    '<span style="font-weight:500;font-size:20px;color:#555">University of California, Los Angeles · University of Ulm, Jerman · Seoul National University Hospital, Korea</span></div></div>'
    '<div style="position:absolute;left:58px;right:58px;top:340px;height:700px;display:flex;gap:24px">'
    + card('Seoul National University Hospital, Korea', 'KAJIAN KLINIKAL · 12 MINGGU', [
        '75 lelaki dan wanita obes dengan sindrom metabolik (tekanan darah, ukuran pinggang, gula darah dan trigliserida tinggi, HDL rendah).',
        'Ganti 2 hidangan sehari dengan Herbalife Formula 1 (formula Korea).',
        'Dua kumpulan: protein standard (~15% kalori) atau protein 2× lebih tinggi.',
        'Kedua-dua kumpulan hilang berat dan lemak perut; kumpulan protein tinggi hilang lebih banyak lemak badan.'])
    + card('University of Ulm, Jerman', 'KAJIAN KLINIKAL · 12 BULAN', [
        '110 individu berat badan berlebihan.',
        '3 bulan pertama: kumpulan protein tinggi ganti 2 hidangan sehari dengan Formula 1 + susu + Personalized Protein Powder.',
        'Kumpulan protein standard ikut diet biasa yang dikawal kalori, tanpa shake.',
        '9 bulan seterusnya: kedua-dua kumpulan ganti 1 hidangan sehari dengan shake dan kekalkan tahap protein.'])
    + '<div class="white" style="flex:1;padding:26px 30px;display:flex;flex-direction:column;gap:18px">'
    '<div style="font-weight:900;font-size:28px;color:#C8161D">Dapatan penyelidik</div>'
    '<div style="font-size:24px;font-weight:600;line-height:1.4;font-style:italic;border-left:6px solid #F5C242;padding-left:16px">“Penemuan ini menunjukkan bahawa pengganti makanan merupakan strategi yang sangat bernilai untuk kehilangan berat badan dan lemak badan.”</div>'
    '<div style="font-size:24px;font-weight:600;line-height:1.4;font-style:italic;border-left:6px solid #F5C242;padding-left:16px">“Dengan peningkatan kejadian berat badan berlebihan dan obesiti di Korea, terdapat keperluan kritikal untuk mencari cara membantu individu menurunkan berat badan dan mengurangkan risiko gangguan berkaitan obesiti seperti sindrom metabolik.”</div>'
    '<div style="font-size:18px;font-weight:800;color:#444">Belong Cho, M.D., Ph.D.<br><span style="font-weight:600;color:#777">Department of Family Medicine, Seoul National University Hospital, penyelidik utama</span></div></div>'
    '</div>',
    css='.lw,.lh{display:none}')

for k, v in S.items():
    open(f'slide-{k}.html', 'w').write(v)
print(sorted(S))
