# Diskaun / VIP deck: redesign of slides 2, 4, 5, 7, 8 in the style of the kept slides 1, 3, 6
# (red-black gradient, gold kicker, white title with gold accent, gold pill, WDT + Herbalife logos).
# Slides 1, 3, 6 are used unchanged (rendered from the original PDF).

CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:'Montserrat',Arial,sans-serif;color:#fff}
.poster{width:1920px;height:1080px;position:relative;overflow:hidden;background:linear-gradient(rgba(8,2,3,.62),rgba(8,2,3,.62)),#000 url(img/bg.jpg) center/cover no-repeat}
.lw{position:absolute;left:58px;top:52px;height:74px;mix-blend-mode:screen}
.lh{position:absolute;right:58px;top:72px;height:40px;mix-blend-mode:screen}
.kick{position:absolute;left:0;right:0;top:30px;text-align:center;color:#E8B84A;font-weight:700;font-size:20px;letter-spacing:9px}
h1{position:absolute;left:0;right:0;top:62px;text-align:center;font-weight:900;font-size:76px;line-height:1;letter-spacing:-1px}
h1 em{font-style:normal;color:#F5C242}
.pill{position:absolute;left:50%;transform:translateX(-50%);top:152px;background:linear-gradient(180deg,#FFD567,#E8AE2E);color:#2a1300;
font-weight:800;font-size:24px;letter-spacing:4px;padding:9px 30px;border-radius:40px;white-space:nowrap;box-shadow:0 6px 18px rgba(0,0,0,.45)}
.gold{color:#F5C242}
.dark{background:linear-gradient(160deg,rgba(70,10,12,.92),rgba(18,4,5,.94));border:2px solid #E8B84A;border-radius:24px;
box-shadow:0 0 0 1px rgba(255,214,102,.15),0 18px 40px rgba(0,0,0,.55)}
.white{background:#fff;color:#1b1b1d;border-radius:24px;box-shadow:0 18px 40px rgba(0,0,0,.55)}
.ck{flex:none;width:44px;height:44px;border-radius:50%;background:#C8161D;color:#fff;display:flex;align-items:center;justify-content:center;
font-size:24px;font-weight:900}
.tag{display:inline-block;background:#FFE27A;color:#3a1d00;font-weight:800;font-size:24px;padding:5px 14px;border-radius:10px;margin-top:8px}
.lab{font-weight:800;letter-spacing:3px;font-size:20px;color:#E8B84A}
.foot{position:absolute;right:58px;bottom:22px;font-size:15px;color:#bbb}
'''

HEAD = ('<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>Diskaun VIP</title>'
        '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800;900&display=swap" rel="stylesheet">')


def page(body, title, pill='', css=''):
    return (HEAD + f'<style>{CSS}{css}</style></head><body><div class="poster">'
            '<img class="lw" src="img/logo-wdt.jpg" alt="WDT"><img class="lh" src="img/logo-hl.jpg" alt="Herbalife">'
            '<div class="kick">TEAM POWERFIT MALAYSIA · TOTAL NUTRITION</div>'
            f'<h1>{title}</h1>' + (f'<div class="pill">{pill}</div>' if pill else '') + body + '</div></body></html>')


S = {}


# ---------- Pakej VIP / VVIP ----------
def pakej(pct, items, excl, hero_sub, hero_lines, fire=False):
    rows = ''.join(
        f'<div style="display:flex;gap:18px;align-items:flex-start"><div class="ck">✓</div>'
        f'<div style="font-size:34px;font-weight:700;line-height:1.25;padding-top:2px">{t}'
        + (f'<br><span class="tag">{tag}</span>' if tag else '') + '</div></div>' for t, tag in items)
    ex = ''.join(
        f'<div style="display:flex;gap:16px;align-items:flex-start"><div class="ck" style="background:#F5C242;color:#3a1d00">★</div>'
        f'<div style="font-size:31px;font-weight:700;line-height:1.25;padding-top:2px">{t}'
        + (f'<br><span class="tag">{tag}</span>' if tag else '') + '</div></div>' for t, tag in excl)
    hero = (f'<div style="text-align:center;padding:26px 20px 22px;border-bottom:2px solid rgba(232,184,74,.45)">'
            f'<div class="lab">DISKAUN SEUMUR HIDUP</div>'
            f'<div style="font-size:150px;font-weight:900;line-height:1;color:#F5C242;text-shadow:0 8px 24px rgba(0,0,0,.5)">{pct}%</div>'
            f'<div style="font-size:24px;font-weight:700;margin-top:4px">{hero_sub}</div>'
            + ''.join(f'<div style="display:inline-block;margin:12px 6px 0;padding:6px 16px;border-radius:30px;border:2px solid #E8B84A;font-weight:700;font-size:20px">{h}</div>' for h in hero_lines)
            + '</div>')
    body = (
        '<div style="position:absolute;left:58px;top:232px;width:1080px;height:790px;padding:34px 40px;display:flex;flex-direction:column" class="white">'
        '<div style="display:flex;align-items:center;gap:14px;margin-bottom:22px"><div style="width:8px;height:36px;background:#C8161D;border-radius:4px"></div>'
        '<div style="font-weight:900;font-size:32px;letter-spacing:1px">APA YANG ANDA DAPAT</div></div>'
        f'<div style="display:flex;flex-direction:column;justify-content:space-evenly;flex:1">{rows}</div></div>'
        '<div class="dark" style="position:absolute;left:1170px;top:232px;width:692px;height:790px;display:flex;flex-direction:column">'
        + hero +
        '<div style="padding:22px 30px 26px;display:flex;flex-direction:column;justify-content:space-evenly;flex:1">'
        '<div style="display:flex;align-items:center;justify-content:space-between;gap:10px">'
        '<div style="font-weight:900;font-size:28px;letter-spacing:1px" class="gold">KEISTIMEWAAN EKSKLUSIF</div>'
        '<img src="img/promo.jpg" style="height:44px;border-radius:6px;transform:rotate(-3deg)" alt="Promosi terhebat"></div>'
        f'{ex}</div></div>'
        + ('<div style="position:absolute;left:1700px;top:196px;font-size:64px;transform:rotate(12deg)">🔥</div>' if fire else ''))
    return body


S[2] = page(pakej('35', [
    ('Diskaun 35% untuk semua produk sepanjang hayat', ''),
    ('Lifetime coaching bersama WDT', ''),
    ('Langganan WDT apps percuma selama 5 bulan', ''),
    ('Bekalan nutrisi lengkap untuk 5 bulan', 'Direka khas untuk penurunan berat badan 10–15kg'),
    ('Set promosi bundle produk untuk penggunaan dengan nilai terbaik', '')],
    [('Penyertaan automatik dalam Program Ambassador', 'Layak menerima komisen 35%'),
     ('Akses percuma ke Program Tambahan Senior', '')],
    'untuk semua produk Herbalife', ['5 bulan nutrisi', '5 bulan WDT apps']),
    'PAKEJ VIP <em>35%</em>', 'AKSES ISTIMEWA UNTUK ANDA')

S[5] = page(pakej('42', [
    ('Diskaun 42% untuk semua produk sepanjang hayat', ''),
    ('Lifetime coaching bersama team WDT', ''),
    ('Langganan WDT apps percuma selama 10 bulan', ''),
    ('Bekalan nutrisi lengkap selama 8–10 bulan', 'Direka khas untuk penurunan berat badan 15–30kg / family consumption'),
    ('Set promosi bundle produk dengan nilai PENJIMATAN terbaik', '')],
    [('Penyertaan automatik dalam Program Ambassador', 'Layak menerima komisen 42%'),
     ('Akses percuma ke Program Tambahan Senior', 'Tanpa sebarang yuran tambahan')],
    'untuk semua produk Herbalife', ['8–10 bulan nutrisi', '10 bulan WDT apps'], fire=True),
    'PAKEJ VVIP <em>42%</em>', 'AKSES ISTIMEWA UNTUK ANDA',
    css='.dark .tag{font-size:19px}')


# ---------- shared tracker pieces ----------
def member(name, w=900, x=None, logo='👤'):
    icon = (f'<img src="img/{logo}" style="width:62px;height:56px;object-fit:cover;border-radius:12px" alt="">' if logo.endswith('.jpg')
            else f'<div style="width:56px;height:56px;border-radius:50%;border:2px solid #E8B84A;display:flex;align-items:center;justify-content:center;font-size:28px">{logo}</div>')
    return (f'<div class="dark" style="display:flex;align-items:center;gap:20px;padding:14px 26px;width:{w}px">{icon}'
            f'<div><div class="lab" style="font-size:17px">NAMA &amp; ID AHLI</div><div style="font-weight:800;font-size:28px">{name}</div></div></div>')


def target(t, w):
    return (f'<div class="dark" style="display:flex;align-items:center;gap:20px;padding:14px 26px;width:{w}px">'
            '<div style="width:56px;height:56px;border-radius:50%;border:2px solid #E8B84A;display:flex;align-items:center;justify-content:center;font-size:28px">🎯</div>'
            f'<div><div class="lab" style="font-size:17px">SASARAN</div><div style="font-weight:800;font-size:28px">{t}</div></div></div>')


# ---------- 4: Senior Consultant 35% ----------
def cara(n, sub, steps):
    st = ''.join(
        f'<div style="display:flex;align-items:center;gap:18px;padding:24px 0;border-top:1px solid rgba(232,184,74,.3)">'
        f'<div style="width:58px;height:58px;border-radius:14px;background:#C8161D;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1">'
        f'<div style="font-size:12px;font-weight:800;letter-spacing:1px">{mo}</div><div style="font-size:26px;font-weight:900">{d}</div></div>'
        f'<div style="flex:1;font-size:27px;font-weight:700">{date}</div>'
        f'<div style="text-align:right"><div style="font-size:34px;font-weight:900">{vp} VP</div><div class="gold" style="font-weight:800;font-size:20px">@{pc}%</div></div></div>'
        for d, mo, date, vp, pc in steps)
    return (f'<div class="dark" style="width:770px;padding:24px 34px 10px">'
            f'<div style="display:flex;align-items:baseline;gap:16px"><div style="font-weight:900;font-size:52px">CARA {n}</div>'
            f'<div class="gold" style="font-weight:800;font-size:22px;letter-spacing:2px">{sub}</div></div>'
            f'<div style="margin-top:14px">{st}</div>'
            '<div style="display:flex;height:16px;border-radius:8px;overflow:hidden;margin:6px 0 18px">'
            '<div style="width:20%;background:#C8161D"></div><div style="width:80%;background:linear-gradient(90deg,#FFD567,#E8AE2E)"></div></div></div>')


S[4] = page(
    '<div style="position:absolute;left:0;right:0;top:232px;display:flex;justify-content:center">' + member('JENNY (MY112233)', 1000) + '</div>'
    '<div style="position:absolute;left:58px;right:58px;top:350px;display:flex;justify-content:space-between;align-items:center">'
    + cara(1, 'DALAM BULAN YANG SAMA', [('5', 'OGOS', '5 HB OGOS', '100', '25'), ('31', 'OGOS', '31 HB OGOS', '400', '35')])
    + '<div style="width:110px;height:110px;border-radius:50%;background:radial-gradient(circle,#3a0a0a,#120404);border:3px solid #E8B84A;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:28px;color:#F5C242;box-shadow:0 0 30px rgba(245,194,66,.35)">ATAU</div>'
    + cara(2, 'MERENTASI DUA BULAN', [('3', 'OGOS', '3 HB OGOS', '100', '25'), ('10', 'SEPT', '10 HB SEPTEMBER', '400', '35')])
    + '</div>'
    '<div style="position:absolute;left:58px;right:58px;top:800px;height:200px;display:flex;gap:26px;align-items:stretch">'
    '<div class="dark" style="flex:1;display:flex;align-items:center;justify-content:center;gap:30px;padding:18px">'
    '<div style="font-size:34px;font-weight:800">100 VP</div><div class="gold" style="font-size:40px;font-weight:900">+</div>'
    '<div style="font-size:34px;font-weight:800">400 VP</div><div class="gold" style="font-size:40px;font-weight:900">=</div>'
    '<div><div class="lab" style="font-size:16px">JUMLAH TERKUMPUL</div><div class="gold" style="font-size:72px;font-weight:900;line-height:1">500 VP</div></div></div>'
    '<div style="flex:1;border-radius:24px;background:linear-gradient(180deg,#FFD567,#E8AE2E);color:#2a1300;display:flex;align-items:center;gap:22px;padding:18px 34px;box-shadow:0 18px 40px rgba(0,0,0,.5)">'
    '<div style="width:76px;height:76px;border-radius:50%;background:#2a1300;color:#F5C242;display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:900;flex:none">✓</div>'
    '<div><div style="font-size:24px;font-weight:800;letter-spacing:2px">LENGKAP 500 VP</div><div style="font-size:46px;font-weight:900;line-height:1.05">SENIOR CONSULTANT 35%</div></div></div></div>',
    'TRACKER SENIOR CONSULTANT <em>35%</em>', 'DISKAUN SEUMUR HIDUP', css='h1{font-size:62px;top:68px}')


# ---------- 7: Success Builder 42% ----------
def month(n, label, inner):
    return (f'<div class="dark" style="flex:1;position:relative;padding:44px 26px 24px;text-align:center">'
            f'<div style="position:absolute;left:50%;top:-30px;margin-left:-30px;width:60px;height:60px;border-radius:50%;background:linear-gradient(180deg,#FFD567,#E8AE2E);color:#2a1300;font-weight:900;font-size:30px;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px rgba(0,0,0,.5)">{n}</div>'
            f'<div class="lab" style="font-size:22px;color:#fff">{label}</div>'
            f'<div style="height:2px;background:linear-gradient(90deg,transparent,#E8B84A,transparent);margin:14px 0 16px"></div>{inner}</div>')


m1 = ('<div style="display:flex;justify-content:center;gap:12px;align-items:center;font-size:27px;font-weight:800">223.2 VP <span class="gold" style="font-size:20px">@25%</span>'
      '<span class="gold" style="font-size:30px">+</span>301.7 VP <span class="gold" style="font-size:20px">@35%</span></div>'
      '<div class="lab" style="margin-top:16px;font-size:17px;color:#ddd">JUMLAH BULAN 1</div>'
      '<div class="gold" style="font-size:72px;font-weight:900;line-height:1.05">524.9 VP</div>')
m2 = ('<div style="font-size:72px;font-weight:900;line-height:1.05;margin-top:8px">237.55 VP</div>'
      '<div class="gold" style="font-size:40px;font-weight:900;margin-top:8px">@35%</div>')
m3 = ('<div style="font-size:72px;font-weight:900;line-height:1.05;margin-top:8px">237.55 VP</div>'
      '<div class="gold" style="font-size:24px;font-weight:800;margin-top:10px">MELENGKAPKAN 1,000 VP · CAPAI 42%</div>')
bar = ('<div style="display:flex;height:30px;border-radius:15px;overflow:hidden;border:2px solid #E8B84A">'
       '<div style="width:52.49%;background:#C8161D"></div><div style="width:23.755%;background:#E36A1E;border-left:2px solid #1a0505"></div>'
       '<div style="width:23.755%;background:linear-gradient(90deg,#FFD567,#E8AE2E);border-left:2px solid #1a0505"></div></div>'
       '<div style="display:flex;font-size:18px;font-weight:700;margin-top:6px;color:#ddd"><div style="width:52.49%">Bulan 1 · 524.9</div>'
       '<div style="width:23.755%">Bulan 2 · 237.55</div><div style="width:23.755%">Bulan 3 · 237.55</div></div>')
S[7] = page(
    '<div style="position:absolute;left:58px;right:58px;top:232px;display:flex;gap:26px">' + member('JENNY (MY112233)', 880) + target('1,000 VP dalam 3 bulan berturut-turut', 924) + '</div>'
    '<div style="position:absolute;left:58px;right:58px;top:388px;display:flex;gap:26px">'
    + month(1, 'BULAN 1 · JULAI', m1) + month(2, 'BULAN 2 · OGOS', m2) + month(3, 'BULAN 3 · SEPTEMBER', m3) + '</div>'
    '<div class="dark" style="position:absolute;left:58px;right:58px;top:706px;padding:24px 34px;display:flex;gap:34px;align-items:center">'
    f'<div style="flex:1">{bar}</div>'
    '<div style="text-align:right;border-left:2px solid rgba(232,184,74,.45);padding-left:30px">'
    '<div style="font-size:30px;font-weight:800">524.9 + 237.55 + 237.55 =</div><div class="gold" style="font-size:60px;font-weight:900;line-height:1">1,000 VP</div></div>'
    '<div style="text-align:center;border-left:2px solid rgba(232,184,74,.45);padding-left:30px"><div class="lab" style="font-size:16px">BAKI SELEPAS BULAN 1</div>'
    '<div style="font-size:44px;font-weight:900">475.1 VP</div></div></div>'
    '<div style="position:absolute;left:58px;right:58px;top:880px;height:140px;border-radius:24px;background:linear-gradient(180deg,#FFD567,#E8AE2E);color:#2a1300;display:flex;align-items:center;justify-content:center;gap:26px;box-shadow:0 18px 40px rgba(0,0,0,.5)">'
    '<div style="font-size:60px">🏆</div><div style="font-size:30px;font-weight:800;letter-spacing:2px">LENGKAP</div>'
    '<div style="font-size:62px;font-weight:900">1,000 VP</div><div style="font-size:40px;font-weight:900">•</div>'
    '<div style="font-size:52px;font-weight:900">SUCCESS BUILDER 42%</div></div>',
    'TRACKER SUCCESS BUILDER 3 BULAN <em>42%</em>', 'DISKAUN KEKAL SEUMUR HIDUP', css='h1{font-size:56px;top:72px}')

# ---------- 8: Supervisor 50% ----------
MONTHS = [('JUN', '2026', 91.45), ('JUL', '2026', 91.45), ('OGOS', '2026', 322.80), ('SEPT', '2026', 594.10), ('OKT', '2026', None),
          ('NOV', '2026', None), ('DIS', '2026', 173.45), ('JAN', '2027', 127.30), ('FEB', '2027', 277.85), ('MAC', '2027', 96.70),
          ('APR', '2027', 132.25), ('MEI', '2027', None)]
mx = max(v for _, _, v in MONTHS if v)
total = round(sum(v for _, _, v in MONTHS if v), 2)
assert total == 1907.35, total
cols = ''.join(
    f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%">'
    + (f'<div style="font-size:22px;font-weight:800;margin-bottom:6px">{v:.2f}</div>'
       f'<div style="width:72%;height:{v / mx * 230:.0f}px;border-radius:10px 10px 0 0;background:linear-gradient(180deg,#FFD567,#C8161D)"></div>'
       if v else '<div style="font-size:26px;font-weight:800;color:#888;margin-bottom:6px">—</div><div style="width:72%;height:6px;border-radius:3px;background:rgba(255,255,255,.18)"></div>')
    + f'<div style="font-size:21px;font-weight:800;margin-top:10px">{m}</div><div style="font-size:15px;color:#bbb;font-weight:600">{y}</div></div>'
    for m, y, v in MONTHS)
pct = total / 4000
ring = (f'<div style="width:230px;height:230px;border-radius:50%;background:conic-gradient(#F5C242 0 {pct * 360:.1f}deg,rgba(255,255,255,.12) 0);'
        'display:flex;align-items:center;justify-content:center;flex:none">'
        '<div style="width:178px;height:178px;border-radius:50%;background:#1a0505;display:flex;flex-direction:column;align-items:center;justify-content:center">'
        f'<div class="gold" style="font-size:50px;font-weight:900;line-height:1">{pct * 100:.1f}%</div><div style="font-size:17px;font-weight:700;color:#ddd">ke 4,000 VP</div></div></div>')
stat = lambda ic, lab, val: (f'<div style="display:flex;align-items:center;gap:18px"><div style="width:58px;height:58px;border-radius:50%;border:2px solid #E8B84A;display:flex;align-items:center;justify-content:center;font-size:28px;flex:none">{ic}</div>'
                             f'<div><div class="lab" style="font-size:16px">{lab}</div><div style="font-size:44px;font-weight:900;line-height:1.05">{val}</div></div></div>')
S[8] = page(
    '<img src="img/best.jpg" style="position:absolute;right:150px;top:4px;height:190px;mix-blend-mode:screen;transform:rotate(8deg)" alt="Best choice">'
    '<div style="position:absolute;left:58px;right:58px;top:232px;display:flex;gap:26px">'
    + member('FADZILAH BINTI ABDULLAH / MY565123', 1100, logo='tp.jpg') + target('<span class="gold">4,000 VP</span> dalam 12 bulan', 704) + '</div>'
    '<div class="dark" style="position:absolute;left:58px;top:362px;width:1250px;height:500px;padding:24px 26px 18px;display:flex;flex-direction:column">'
    '<div class="lab">VP BULANAN · JUN 2026 – MEI 2027</div>'
    f'<div style="flex:1;display:flex;gap:6px;margin-top:10px">{cols}</div></div>'
    '<div class="dark" style="position:absolute;left:1334px;top:362px;width:528px;height:500px;padding:26px 30px;display:flex;flex-direction:column;align-items:center;justify-content:space-between">'
    + ring + '<div style="display:flex;flex-direction:column;gap:16px;align-self:stretch">'
    + stat('📈', 'STATUS SEMASA', '<span class="gold">42%</span>') + stat('📋', 'JUMLAH TERKUMPUL', '1,907.35 VP') + stat('💰', 'BAKI KE 50%', '2,092.65 VP') + '</div></div>'
    '<div style="position:absolute;left:58px;right:58px;top:888px;height:130px;border-radius:24px;background:linear-gradient(180deg,#FFD567,#E8AE2E);color:#2a1300;display:flex;align-items:center;justify-content:center;gap:24px;box-shadow:0 18px 40px rgba(0,0,0,.5)">'
    '<div style="font-size:60px">🏅</div><div style="font-size:50px;font-weight:900">KUMPUL 4,000 VP DALAM 12 BULAN UNTUK DISKAUN 50%</div></div>',
    'TRACKER SUPERVISOR <em>50%</em>', 'STRATEGI MAKAN DAN JUAL KEPADA KENALAN &amp; KELUARGA',
    css='.pill{font-size:22px;letter-spacing:2px}.lh{display:none}.lw{top:40px}')

for k, v in S.items():
    open(f'slide-{k}.html', 'w').write(v)
print(sorted(S))
