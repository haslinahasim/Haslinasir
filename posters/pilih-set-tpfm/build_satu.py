# One poster per set (1080x1920): every product in the set with its own label-based benefits.
import os, importlib.util
spec = importlib.util.spec_from_file_location('b', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py'))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
# Benefit lines translated from herbalife-library.web.app data/products.json features
BEN = {
 'f1': ('Formula 1 Shake', ['221 kalori &amp; 18.5 g protein sehidangan*', '24 vitamin &amp; mineral, 4.5 g serat', 'Sesuai vegetarian &amp; bebas gluten']),
 'tea': ('Tea Mix', ['Hanya 6 kalori sehidangan', 'Bantu kekal cergas &amp; aktif', 'Antioksida daripada teh']),
 'aloe': ('Herbal Aloe', ['Diperbuat daripada aloe vera', 'Bantu penghadaman', 'Sokong kesihatan penghadaman']),
 'f3': ('Protein F3', ['Bantu bina &amp; kekalkan otot tanpa lemak', 'Protein soya: sumber asid amino lengkap', 'Protein whey mudah dihadam &amp; diserap']),
 'omega': ('Omega 3 Fish Oil', ['Mengandungi asid lemak Omega-3 EPA &amp; DHA', 'Bantu kekalkan badan sihat', 'Sebahagian diet seimbang &amp; pelbagai']),
 'fibre': ('Mixed Fibre', ['Sumber serat larut &amp; tidak larut', '5 g serat sehidangan (keperluan 20–30 g sehari)', 'Campur dengan air, shake, jus atau teh']),
}
CSS = b.CSS + '''
.card{flex:none}.tier{display:inline-block;white-space:nowrap;background:#E3C46A;color:#0F4A37;font-size:40px;letter-spacing:1px;font-weight:900;padding:4px 18px;border-radius:12px;margin-top:10px;line-height:1.1}.kg{display:block;width:max-content}.list{flex:1;display:flex;flex-direction:column;gap:14px;margin-top:20px;min-height:0}
.row{flex:1 1 0;overflow:hidden;background:#fff;border-radius:24px;box-shadow:0 10px 24px rgba(0,0,0,.3),0 0 0 3px rgba(227,196,106,.5);display:flex;align-items:center;gap:26px;padding:12px 28px 12px 16px;min-height:0}
.ph{flex:none;width:var(--w);height:100%;background:radial-gradient(ellipse at 50% 50%,#fff 0,#EEF2EC 100%);border-radius:18px;display:flex;align-items:center;justify-content:center;padding:4px}
.ph img{width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 10px 10px rgba(0,0,0,.2))}
.rt h3{font-weight:900;font-size:var(--h);color:#0F4A37;line-height:1}
.rt div{display:flex;gap:12px;font-weight:700;font-size:var(--t);line-height:1.2;margin-top:var(--g);color:#13261D}
.rt i{flex:none;width:1.25em;height:1.25em;border-radius:50%;background:#C9A24A;color:#fff;font-style:normal;font-weight:900;font-size:.8em;display:flex;align-items:center;justify-content:center}
.num{position:absolute}
'''
IMS = {'f1': '', 'aloe': '', 'tea': 'height:58%', 'omega': 'height:64%', 'f3': 'height:auto;width:74%', 'fibre': 'height:auto;width:74%'}
SZ = {2: ('300px', '52px', '34px', '16px'), 3: ('250px', '46px', '31px', '12px'), 5: ('210px', '38px', '26px', '6px'), 6: ('200px', '34px', '24px', '4px')}
def poster(fn, s):
    w, h, t, g = SZ[len(s['items'])]
    hd = b.card(b.ACC, s)
    hd = hd[:hd.index('<div class="prods">')] + '</div>'
    rows = ''.join(f'''<div class="row"><div class="ph"><img src="img/{k}.png" style="{IMS[k]}"></div><div class="rt"><h3>{BEN[k][0]}</h3>{''.join(f'<div><i>✓</i><span>{x}</span></div>' for x in BEN[k][1])}</div></div>''' for k in s['items'])
    body = f'''<div class="top"><div><div class="pill">PAKEJ TPFM</div><div class="h1">Pilih Set <em>Turun Berat</em><br>Anda</div></div>
<div class="su"><span>SIGN UP AKAUN</span><b>RM64.80</b></div></div>{hd}<div class="list" style="--w:{w};--h:{h};--t:{t};--g:{g}">{rows}</div>
<div class="foot">*Dibancuh dengan 240 ml susu rendah lemak. Ikut label produk.<br><b>Pilih set anda &amp; WhatsApp saya!</b></div>'''
    open(os.path.join(b.OUT, fn), 'w').write(f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8">{b.FONTS}<style>{CSS}</style></head><body><div class="poster">{body}</div></body></html>')
for i, s in enumerate(b.A + b.B, 1):
    poster(f'set-{i}.html', s)
print('ok4')
