# Tablet Herbalife: 2 landscape slides (1920x1080), red-black WDT style.
# Claims follow the Malaysian product labels (data/products.json); "bantu/sokong" wording.
TABS = [
    ("3115", "Multivitamin &amp; Minerals", "90 tablet",
     ["Vitamin &amp; mineral lengkap untuk bantu isi jurang nutrisi harian",
      "Sokong metabolisme tenaga &amp; perlindungan antioksidan"],
     "1 tablet · 3x sehari bersama makan"),
    ("0020", "Calcium Plus", "90 tablet",
     ["Kalsium + Vitamin D, magnesium, zink &amp; kuprum",
      "Bantu kekalkan tulang &amp; gigi yang sihat"],
     "1 tablet · 3x sehari bersama makan"),
    ("0065", "Omega 3 Fish Oil", "60 softgel",
     ["Asid lemak Omega-3 EPA &amp; DHA",
      "Bantu kekalkan badan yang sihat, bersama diet seimbang"],
     "1 softgel · 2–3x sehari bersama makan"),
    ("0104", "Celactivo", "90 kapsul sayuran",
     ["Alpha Lipoic Acid + aloe vera: sokongan antioksidan",
      "Vitamin B untuk metabolisme tenaga"],
     "1 kapsul · 3x sehari selepas makan"),
    ("0032", "Garlic Plus", "tablet",
     ["Ekstrak bawang putih + Vitamin C (antioksidan)",
      "Sokong kesihatan am, tanpa bau mulut"],
     "1 tablet · sekali sehari bersama makan"),
    ("0077", "TC Formula", "90 tablet",
     ["Ekstrak teh hijau, teh hitam, oolong &amp; halia",
      "Bantu sokong tenaga badan, kaya antioksidan"],
     "1 tablet · 3x sehari selepas makan"),
    ("218K", "TurmeriX 336mg", "30 kapsul sayuran",
     ["336mg ekstrak kunyit (Curcuma longa)",
      "Secara tradisional digunakan untuk legakan sakit sendi"],
     "1 kapsul · sekali sehari selepas makan"),
]

HEAD = '''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>Tablet Herbalife</title>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Roboto:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:'Roboto',Arial,sans-serif;color:#fff}
.poster{width:1920px;height:1080px;position:relative;overflow:hidden;padding:40px 56px 34px;display:flex;flex-direction:column;
background:radial-gradient(ellipse at 0% 0%,#9b0f16 0%,#3a0709 35%,#0b0b0c 65%),#0b0b0c}
.poster::after{content:"";position:absolute;left:30%;right:0;bottom:-30%;height:60%;background:radial-gradient(ellipse at 50% 50%,rgba(170,20,25,.45),transparent 70%);z-index:0}
.poster>*{position:relative;z-index:1}
.head{display:flex;align-items:center;gap:26px}
.bolt{font-size:80px;line-height:1;filter:drop-shadow(0 0 18px rgba(242,193,78,.7))}
.title{font-family:'Anton',sans-serif;font-size:70px;letter-spacing:1px;line-height:1;padding:12px 34px;border:3px solid #F2C14E;border-radius:20px;
box-shadow:0 0 30px rgba(242,193,78,.35),inset 0 0 20px rgba(242,193,78,.12)}
.title span{color:#F2C14E}
.sub{font-family:'Anton',sans-serif;color:#F2C14E;font-size:38px;letter-spacing:1.5px;line-height:1.1}
.sub small{display:block;font-family:'Roboto';font-weight:500;color:#eee;font-size:21px;letter-spacing:0;margin-top:6px}
.foot{display:flex;justify-content:space-between;align-items:flex-end;margin-top:16px;gap:30px}
.foot img.w{height:56px}.foot img.h{height:48px}
.disc{flex:1;text-align:center;font-size:15px;color:#c9c9c9;line-height:1.35}
/* slide 1 */
.grid{flex:1;display:grid;grid-template-columns:repeat(8,1fr);grid-template-rows:1fr 1fr;gap:22px;margin-top:28px}
.c{grid-column:span 2;background:#fff;border-radius:22px;color:#1b1b1d;display:flex;flex-direction:column;overflow:hidden;
box-shadow:0 0 0 3px #F2C14E33,0 16px 40px rgba(0,0,0,.55)}
.grid .c:nth-child(5){grid-column:2/span 2}
.ct{background:linear-gradient(90deg,#D3141C,#7a1546 55%,#2a2f8f);color:#fff;padding:10px 16px 9px}
.ct b{font-family:'Anton',sans-serif;font-weight:400;font-size:29px;letter-spacing:.5px;display:block;line-height:1.05;white-space:nowrap}
.ct small{font-size:14px;opacity:.85;letter-spacing:.5px}
.cb{flex:1;display:flex;gap:14px;padding:14px 16px 12px;align-items:center}
.cb .im{width:150px;height:100%;display:flex;align-items:center;justify-content:center;flex:none}
.cb img{max-width:150px;max-height:250px;filter:drop-shadow(0 8px 8px rgba(0,0,0,.22))}
.cb ul{list-style:none;display:flex;flex-direction:column;gap:12px}
.cb li{font-size:19.5px;line-height:1.28;padding-left:24px;position:relative;font-weight:500}
.cb li::before{content:"✔";position:absolute;left:0;top:0;color:#C8161D;font-weight:900}
.dose{margin:0 14px 14px;background:#FFF4D6;border:1.5px solid #F2C14E;border-radius:12px;padding:8px 10px;font-size:17px;font-weight:700;color:#7a4a00;text-align:center}
/* slide 2 */
.s2{flex:1;display:grid;grid-template-columns:560px 1fr;gap:28px;margin-top:26px;min-height:0}
.box{background:#fff;color:#1b1b1d;border-radius:22px;overflow:hidden;box-shadow:0 0 0 3px #F2C14E33,0 16px 40px rgba(0,0,0,.55);display:flex;flex-direction:column}
.bh{background:linear-gradient(90deg,#D3141C,#7a1546 55%,#2a2f8f);color:#fff;font-family:'Anton',sans-serif;font-size:31px;letter-spacing:.5px;padding:12px 20px}
.shake{display:flex;gap:18px;padding:18px 20px 6px;align-items:center}
.shake img{height:270px;filter:drop-shadow(0 8px 8px rgba(0,0,0,.22))}
.facts{display:flex;flex-direction:column;gap:7px}
.facts div{font-size:22px;font-weight:500}.facts div b{color:#C8161D;font-weight:900;font-size:30px}
.facts small{font-size:13px;color:#777}
.mm{padding:10px 20px 16px;display:flex;flex-direction:column;gap:14px}
.mm .r{border-radius:14px;padding:14px 16px;font-size:19.5px;line-height:1.32}
.mm .r b{display:block;font-size:23px;font-weight:900;margin-bottom:2px}
.mm .mac{background:#F3F3F5}.mm .mic{background:#FFF4D6;border:1.5px solid #F2C14E}
.verdict{margin:auto 20px 18px;background:#C8161D;color:#fff;border-radius:14px;padding:14px 16px;font-size:21px;font-weight:700;text-align:center;line-height:1.3}
.right{display:flex;flex-direction:column;gap:20px;min-height:0}
.why{flex:1;display:flex;flex-direction:column}
.why ol{flex:1;list-style:none;counter-reset:n;padding:18px 24px 18px;display:grid;grid-template-columns:1fr 1fr;gap:14px 30px;align-content:space-evenly}
.why li{counter-increment:n;position:relative;padding-left:60px;font-size:20px;line-height:1.32}
.why li::before{content:counter(n);position:absolute;left:0;top:2px;width:46px;height:46px;border-radius:50%;background:#C8161D;color:#fff;font-family:'Anton';font-size:24px;display:flex;align-items:center;justify-content:center}
.why li b{display:block;font-size:23.5px;font-weight:900;margin-bottom:2px}
.map{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;padding:16px 20px 18px}
.m{border:2px solid #eee;border-radius:16px;padding:10px 10px 12px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px}
.m .g{font-size:15px;font-weight:900;color:#C8161D;letter-spacing:.5px;text-transform:uppercase}
.m .imgs{height:120px;display:flex;align-items:flex-end;gap:6px}
.m .imgs img{height:120px;filter:drop-shadow(0 6px 6px rgba(0,0,0,.2))}
.m .p{font-size:18px;font-weight:700;line-height:1.2}
</style></head><body><div class="poster">'''
FOOT = '''<div class="foot"><img class="w" src="img/logo-wdt.png" alt="WDT"><div class="disc">{d}</div><img class="h" src="img/logo-herbalife.png" alt="Herbalife"></div></div></body></html>'''
DISC = 'Produk ini tidak bertujuan untuk mendiagnosis, merawat, menyembuhkan atau mencegah sebarang penyakit. TurmeriX: tidak sesuai untuk ibu mengandung.'


def card(sku, name, size, pts, dose):
    li = ''.join(f'<li>{p}</li>' for p in pts)
    return (f'<div class="c"><div class="ct"><b>{name}</b><small>{size}</small></div>'
            f'<div class="cb"><div class="im"><img src="img/{sku}.png" alt="{name}"></div><ul>{li}</ul></div>'
            f'<div class="dose">💊 {dose}</div></div>')


s1 = (HEAD + '<div class="head"><div class="bolt">💊</div><div class="title">TABLET <span>HERBALIFE</span></div>'
      '<div class="sub">7 SUPLEMEN HARIAN<small>Nama, kelebihan &amp; cara ambil</small></div></div>'
      '<div class="grid">' + ''.join(card(*t) for t in TABS) + '</div>' + FOOT.format(d=DISC))

WHY = [
    ("Shake = 1 hidangan, bukan 24 jam",
     "Shake ganti 1–2 hidangan. Keperluan vitamin &amp; mineral dikira untuk sepanjang hari."),
    ("Makan kurang, nutrien pun kurang",
     "Masa turun berat, kalori dikurangkan. Bila pinggan kecil, vitamin &amp; mineral yang masuk pun berkurang."),
    ("Vitamin B &amp; C tak disimpan lama",
     "Vitamin larut air perlu diambil setiap hari. Sebab itu dos tablet dibahagi ikut waktu makan."),
    ("Omega-3 EPA &amp; DHA",
     "Sumber utamanya ikan berlemak. Ramai jarang makan, dan shake bukan sumber EPA &amp; DHA."),
    ("Kalsium untuk tulang",
     "Dewasa perlukan kira-kira 1,000mg kalsium sehari. Kalau jarang minum susu atau makan ikan bilis, mudah tak cukup."),
    ("Diet harian tak selalu seimbang",
     "Kurang sayur &amp; buah, banyak makan di luar, sibuk. Tablet bantu tutup jurang ini."),
]
MAP = [("Vitamin &amp; Mineral", ["3115"], "Multivitamin &amp; Minerals"),
       ("Kalsium + Vit D", ["0020"], "Calcium Plus"),
       ("Omega-3", ["0065"], "Omega 3 Fish Oil"),
       ("Antioksidan", ["0104", "0032", "0077"], "Celactivo · Garlic Plus<br>TC Formula")]

s2 = (HEAD + '<div class="head"><div class="bolt">💡</div><div class="title">KENAPA SHAKE <span>SAJA TAK CUKUP?</span></div>'
      '<div class="sub">KEPERLUAN HARIAN<small>Makronutrien vs mikronutrien</small></div></div>'
      '<div class="s2"><div class="box"><div class="bh">APA SHAKE BAGI (1 HIDANGAN)</div>'
      '<div class="shake"><img src="img/4467.png" alt="Formula 1"><div class="facts">'
      '<div><b>221</b> kalori</div><div><b>18.5g</b> protein</div><div><b>4.5g</b> serat</div>'
      '<div><b>24</b> vitamin &amp; mineral</div><small>Dibancuh dengan 240ml susu rendah lemak</small></div></div>'
      '<div class="mm"><div class="r mac"><b>🍽️ Makronutrien</b>Protein, karbohidrat &amp; lemak: tenaga dan bahan binaan badan. Shake + makanan seimbang.</div>'
      '<div class="r mic"><b>🔑 Mikronutrien</b>Vitamin, mineral, Omega-3 &amp; antioksidan: "kunci" yang bantu badan guna makanan dengan baik. Perlu cukup setiap hari.</div></div>'
      '<div class="verdict">Shake kuat di makro untuk 1 hidangan.<br>Tablet bantu lengkapkan mikro untuk sepanjang hari.</div></div>'
      '<div class="right"><div class="box why"><div class="bh">6 SEBAB PERLU TABLET</div><ol>'
      + ''.join(f'<li><b>{t}</b>{d}</li>' for t, d in WHY) +
      '</ol></div><div class="box"><div class="bh">JURANG NUTRISI → TABLET YANG BANTU</div><div class="map">'
      + ''.join('<div class="m"><div class="g">' + g + '</div><div class="imgs">'
                + ''.join(f'<img src="img/{s}.png" alt="">' for s in ss) + f'</div><div class="p">{p}</div></div>'
                for g, ss, p in MAP) +
      '</div></div></div></div>'
      + FOOT.format(d='Suplemen bukan pengganti pemakanan seimbang. Ambil bersama makanan, cukup air &amp; gaya hidup aktif. Tidak bertujuan mendiagnosis, merawat atau mencegah penyakit.'))

open('slide-1.html', 'w').write(s1)
open('slide-2.html', 'w').write(s2)
