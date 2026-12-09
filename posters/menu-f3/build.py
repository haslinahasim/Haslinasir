# Menu F3 dalam masakan: cream & brown poster, portrait 1080x1350 and story 1080x1920.
MEALS = [("🌅", "SARAPAN", [("🥣", "Oat / bubur oat", "Kacau selepas masak"),
                           ("🥞", "Pancake / lempeng", "Campur dalam adunan"),
                           ("🍳", "Telur hancur", "Kacau sebelum masak")]),
         ("☀️", "TENGAH HARI", [("🍲", "Sup ayam / sayur / tomyam", "Kacau selepas tutup api"),
                               ("🍛", "Kuah kari / masak lemak", "Masuk di hujung masakan"),
                               ("🍝", "Sos pasta / sos cendawan", "Kacau bila sos hampir siap")]),
         ("🍓", "SNEK", [("🥛", "Yogurt + buah", "Terus kacau"),
                        ("🍌", "Smoothie pisang / mangga", "Blend sekali"),
                        ("🥄", "Overnight oats / puding chia", "Campur sebelum simpan")]),
         ("🌙", "MALAM", [("🍄", "Sup cendawan / labu", "Kacau selepas tutup api"),
                         ("🍚", "Bubur nasi", "Kacau selepas masak"),
                         ("☕", "Susu suam / koko", "Kacau rata sebelum minum")])]
def meal(ic, t, items):
    rows = ''.join(f'<div class="it"><span class="e">{e}</span><div><b>{n}</b><small>{h}</small></div></div>' for e, n, h in items)
    return f'<div class="meal"><div class="mt">{ic} {t}</div>{rows}</div>'
css = '''*{box-sizing:border-box;margin:0;padding:0}
:root{--cream:#FAF5EC;--cream2:#F1E7D6;--brown:#5B3A29;--brown2:#8B5E3C;--sand:#C9A27E;--ink:#3A2A20;--gold:#D9A441}
body{background:#ddd;font-family:'Poppins',sans-serif;color:var(--ink)}
.poster{position:relative;overflow:hidden;background:linear-gradient(165deg,#FCF8F1 0%,#F6ECDD 55%,#EEDCC4 100%);display:flex;flex-direction:column}
.poster::before{content:"";position:absolute;border-radius:50%;background:var(--cream2);z-index:0}
.poster>*{position:relative;z-index:1}
.top{display:flex;align-items:center;justify-content:space-between}
.tag{display:inline-block;background:var(--brown);color:var(--cream);font-weight:600;border-radius:60px}
h1{font-family:'Playfair Display',serif;color:var(--brown);line-height:1.05}
h1 em{font-style:italic;color:var(--brown2)}
.sub{color:var(--brown2)}.sub b{color:var(--brown)}
.tin{flex:none}.tin img{display:block;height:100%;filter:drop-shadow(0 12px 18px rgba(0,0,0,.18))}
.grid{display:grid;grid-template-columns:1fr 1fr;flex:1}
.meal{display:flex;flex-direction:column;background:#fff;box-shadow:0 10px 30px rgba(91,58,41,.08);border-top:8px solid var(--sand)}
.mt{font-weight:700;color:var(--brown);letter-spacing:3px}
.it{display:flex;align-items:center;flex:1;max-height:140px}.it .e{flex:none;text-align:center}
.it b{display:block;font-weight:600;color:var(--ink);line-height:1.2}.it small{display:block;color:var(--brown2)}
.tips{background:var(--brown);color:var(--cream);display:grid;grid-template-columns:1fr 1fr}
.tips div b{color:var(--gold);display:block}
.fine{color:var(--brown2);text-align:center}'''
SIZES = {'portrait': (1080, 1350, '''
.poster{width:1080px;height:1350px;padding:50px 56px 30px}.poster::before{width:700px;height:700px;top:-280px;right:-250px}
.tag{font-size:20px;letter-spacing:5px;padding:10px 26px}h1{font-size:68px;margin-top:14px}.sub{font-size:22px;margin-top:10px;line-height:1.4}
.tin{height:250px}.grid{gap:18px;margin-top:22px}.meal{border-radius:26px;padding:20px 22px 14px}.mt{font-size:21px;margin-bottom:6px}
.it{gap:14px;padding:8px 0}.it .e{font-size:40px;width:50px}.it b{font-size:22px}.it small{font-size:16.5px}
.tips{border-radius:26px;padding:20px 28px;gap:24px;margin-top:20px;font-size:16.5px;line-height:1.4}.tips div b{font-size:19px;margin-bottom:2px}
.fine{font-size:13px;margin-top:16px}'''),
 'story': (1080, 1920, '''
.poster{width:1080px;height:1920px;padding:140px 60px 140px}.poster::before{width:900px;height:900px;top:-300px;right:-350px}
.tag{font-size:26px;letter-spacing:6px;padding:13px 32px}h1{font-size:80px;margin-top:22px;white-space:nowrap}.sub{font-size:28px;margin-top:14px;line-height:1.4}
.tin{height:290px}.grid{gap:22px;margin-top:40px}.meal{border-radius:30px;padding:28px 26px 20px}.mt{font-size:26px;margin-bottom:8px}
.it{gap:16px;padding:12px 0}.it .e{font-size:48px;width:60px}.it b{font-size:27px}.it small{font-size:20px}
.tips{border-radius:30px;padding:30px 34px;gap:30px;margin-top:30px;font-size:21px;line-height:1.45}.tips div b{font-size:24px;margin-bottom:4px}
.fine{font-size:17px;margin-top:22px}''')}
body = ('<div class="top"><div><div class="tag">FORMULA 3 · SOY &amp; WHEY</div><h1>Masak dengan <em>F3</em></h1>'
        '<div class="sub">Tambah <b>1 sudu besar (6g) = 5g protein</b><br>dalam masakan harian. Rasa tak berubah 😋</div></div>'
        '<div class="tin"><img src="f3.png" alt="Formula 3"></div></div>'
        '<div class="grid">' + ''.join(meal(*m) for m in MEALS) + '</div>'
        '<div class="tips"><div><b>💧 Bancuh dulu</b>Campur F3 dengan sedikit air / susu jadi pes, baru masukkan. Tak berketul.</div>'
        '<div><b>🔥 Jangan rebus lama</b>Masukkan di hujung, lepas tutup api. Hadkan 2–4 sudu sehari.</div></div>'
        '<div class="fine">Formula 3 Blended Soy &amp; Whey Protein Powder · tanpa perisa, tanpa gula · mengandungi susu &amp; soya</div>')
for n, (w, h, extra) in SIZES.items():
    open(f'{n}.html', 'w').write(f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>Masak dengan F3 ({n})</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,700&family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{css}{extra}</style></head><body><div class="poster">{body}</div></body></html>''')
