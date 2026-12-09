# 7 Perasa Herbalife Formula 1: poster in cream & brown (Playfair Display + Poppins).
# Outputs portrait.html (1080x1350), square.html (1080x1080), story.html (1080x1920).
BEST = [("4467", "Cookies N' Cream", "Coklat biskut berkrim"),
        ("4465", "Café Latte", "Kopi latte lembut"),
        ("4470", "Summer Berries", "Beri segar &amp; manis"),
        ("4468", "Smooth Chocolate", "Coklat pekat")]
OTHER = [("4466", "Vanilla Cream", "Klasik &amp; lembut"),
         ("4462", "Banana Cream", "Pisang berkrim"),
         ("1927", "Red Bean &amp; Coix Seed", "Kacang merah &amp; barli")]

def card(sku, name, desc, best):
    rib = '<div class="rib">★ BEST SELLER</div>' if best else ''
    return (f'<div class="card{" best" if best else ""}">{rib}<div class="ph"><img src="img/{sku}.png" alt="Formula 1 {name}"></div>'
            f'<div class="nm">{name}</div><div class="ds">{desc}</div></div>')

css = '''*{box-sizing:border-box;margin:0;padding:0}
:root{--cream:#FAF5EC;--cream2:#F1E7D6;--brown:#5B3A29;--brown2:#8B5E3C;--sand:#C9A27E;--ink:#3A2A20;--gold:#D9A441}
body{background:#ddd;font-family:'Poppins',sans-serif;color:var(--ink)}
.poster{position:relative;overflow:hidden;background:linear-gradient(165deg,#FCF8F1 0%,#F6ECDD 45%,#EBD7BC 100%);display:flex;flex-direction:column;align-items:center}
.poster::before{content:none}
.bg{position:absolute!important;inset:0;z-index:0!important;pointer-events:none}
.blob{position:absolute;border-radius:50%;filter:blur(60px)}
.b1{width:62%;aspect-ratio:1;background:#F2C9D3;opacity:.55;top:-12%;right:-18%}
.b2{width:55%;aspect-ratio:1;background:#D9B48C;opacity:.45;top:30%;left:-25%}
.b3{width:60%;aspect-ratio:1;background:#B98A63;opacity:.30;bottom:-14%;right:-20%}
.b4{width:40%;aspect-ratio:1;background:#FFF;opacity:.7;top:18%;left:30%}
.dots{position:absolute;width:26%;aspect-ratio:1;background-image:radial-gradient(var(--sand) 2.4px,transparent 2.6px);background-size:22px 22px;opacity:.55}
.d1{top:2.5%;left:3%}.d2{bottom:9%;right:3%;transform:rotate(12deg)}
.bg svg{position:absolute;left:0;width:100%}
.swirl{top:0;height:100%}
.wave{bottom:0;height:16%}
.poster>*{position:relative;z-index:1}
.tag{background:var(--brown);color:var(--cream);font-weight:600;border-radius:60px}
h1{font-family:'Playfair Display',serif;color:var(--brown);line-height:1.05;text-align:center}
h1 em{font-style:italic;color:var(--brown2)}
.sec{display:flex;align-items:center;width:100%;color:var(--brown);font-weight:600}
.sec::before,.sec::after{content:"";flex:1;height:2px;background:var(--sand);opacity:.6}
.row{display:grid;width:100%}
.card{background:#fff;box-shadow:0 10px 30px rgba(91,58,41,.10);display:flex;flex-direction:column;align-items:center;text-align:center;position:relative}
.card.best{border:4px solid var(--gold)}
.rib{position:absolute;left:50%;transform:translateX(-50%);background:var(--gold);color:#fff;font-weight:600;white-space:nowrap;border-radius:40px;letter-spacing:1px}
.ph{width:100%;display:flex;align-items:flex-end;justify-content:center}
.ph img{height:100%;object-fit:contain;filter:drop-shadow(0 8px 10px rgba(0,0,0,.15))}
.nm{font-weight:600;color:var(--brown);line-height:1.15;white-space:nowrap}
.ds{color:var(--brown2);line-height:1.3}
.cta{background:var(--brown);color:var(--cream);border-radius:60px;font-weight:500;text-align:center}
.cta b{color:var(--gold);font-weight:600}
.fine{color:var(--brown2);text-align:center}
'''
SIZES = {
 'portrait': (1080, 1350, '''
.poster{width:1080px;height:1350px;padding:54px 56px 40px}
.poster::before{width:760px;height:760px;top:-300px;right:-280px}
.tag{font-size:22px;letter-spacing:5px;padding:11px 28px}
h1{font-size:84px;margin-top:16px}
.sec{font-size:22px;letter-spacing:4px;gap:18px;margin:34px 0 30px}
.row.b{grid-template-columns:repeat(4,1fr);gap:16px}.row.o{grid-template-columns:repeat(3,1fr);gap:20px}
.card{border-radius:28px;padding:30px 12px 18px}.o .card{border-radius:22px;padding:16px 8px 14px}
.rib{top:-17px;font-size:16px;padding:5px 16px}
.b .ph{height:290px}.o .ph{height:255px}
.b .nm{font-size:19.5px;margin-top:12px}.o .nm{font-size:22px;margin-top:12px}
.b .ds{font-size:14px;margin-top:3px}.o .ds{font-size:16px;margin-top:3px}
.cta{font-size:24px;padding:18px 40px;margin-top:auto}
.fine{font-size:13px;margin-top:12px}'''),
 'square': (1080, 1080, '''
.poster{width:1080px;height:1080px;padding:40px 50px 28px}
.poster::before{width:620px;height:620px;top:-250px;right:-230px}
.tag{font-size:18px;letter-spacing:4px;padding:8px 24px}
h1{font-size:64px;margin-top:10px}
.sec{font-size:18px;letter-spacing:4px;gap:16px;margin:22px 0 24px}
.row.b{grid-template-columns:repeat(4,1fr);gap:14px}.row.o{grid-template-columns:repeat(3,1fr);gap:18px}
.card{border-radius:24px;padding:22px 10px 12px}.o .card{border-radius:20px;padding:12px 8px 10px}
.rib{top:-15px;font-size:14px;padding:4px 14px}
.b .ph{height:225px}.o .ph{height:190px}
.b .nm{font-size:18px;margin-top:10px}.o .nm{font-size:20px;margin-top:8px}
.b .ds{font-size:13px;margin-top:2px}.o .ds{font-size:14px;margin-top:2px}
.cta{font-size:20px;padding:14px 36px;margin-top:auto}
.fine{font-size:11px;margin-top:8px}'''),
 'story': (1080, 1920, '''
.poster{width:1080px;height:1920px;padding:150px 60px 150px}
.poster::before{width:900px;height:900px;top:-300px;right:-350px}
.tag{font-size:28px;letter-spacing:6px;padding:14px 34px}
h1{font-size:110px;margin-top:30px}
.sec{font-size:28px;letter-spacing:5px;gap:22px;margin:50px 0 40px}
.row.b{grid-template-columns:repeat(4,1fr);gap:18px}.row.o{grid-template-columns:repeat(3,1fr);gap:22px}
.card{border-radius:32px;padding:40px 12px 24px}.o .card{border-radius:26px;padding:22px 8px 18px}
.rib{top:-20px;font-size:19px;padding:6px 18px}
.b .ph{height:370px}.o .ph{height:330px}
.b .nm{font-size:22px;margin-top:16px}.o .nm{font-size:26px;margin-top:14px}
.b .ds{font-size:16px;margin-top:4px}.o .ds{font-size:19px;margin-top:4px}
.cta{font-size:30px;padding:24px 48px;margin-top:auto}
.fine{font-size:16px;margin-top:16px}'''),
}
BG = ('<div class="bg"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div><div class="blob b4"></div>'
      '<div class="dots d1"></div><div class="dots d2"></div>'
      '<svg class="swirl" viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M-5 22 C 25 10, 45 34, 105 14" stroke="#C9A27E" stroke-width=".35" fill="none" opacity=".7"/><path d="M-5 58 C 30 46, 60 72, 105 52" stroke="#C9A27E" stroke-width=".3" fill="none" opacity=".55"/></svg>'
      '<svg class="wave" viewBox="0 0 100 20" preserveAspectRatio="none"><path d="M0 8 C 25 0, 50 16, 100 4 L100 20 L0 20 Z" fill="#5B3A29" opacity=".12"/><path d="M0 13 C 30 6, 60 20, 100 10 L100 20 L0 20 Z" fill="#5B3A29" opacity=".14"/></svg></div>')
body = BG + ('<div class="tag">FORMULA 1 SHAKE</div><h1>7 Perasa <em>Herbalife</em></h1>'
        '<div class="sec">★ BEST SELLER ★</div><div class="row b">' + ''.join(card(*p, True) for p in BEST) + '</div>'
        '<div class="sec">PERASA LAIN</div><div class="row o">' + ''.join(card(*p, False) for p in OTHER) + '</div>'
        '<div class="cta">Nak cuba perasa mana? <b>Tanya dalam group</b> 💬</div>'
        '<div class="fine">Formula 1 Nutritious Mixed Soy Protein Drink</div>')
for name, (w, h, extra) in SIZES.items():
    open(f'{name}.html', 'w').write(f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>7 Perasa Herbalife ({name})</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,700&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<style>{css}{extra}</style></head><body><div class="poster">{body}</div></body></html>''')
