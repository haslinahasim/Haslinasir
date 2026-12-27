VP={'f1-group.png': '143.70', 'pc-0242.png': '35.90', 'pc-0106.png': '34.95', 'pc-0006.png': '49.90', 'pc-0077.png': '32.95', 'pc-0065.png': '51.50', 'pc-3150.png': '48.75', 'pc-2864.png': '22.95', 'pc-0056.png': '43.55', 'pc-145K.png': '19.00', 'pc-3115.png': '19.95', 'pc-0104.png': '20.50'}
P=[("6X","Formula 1","Nutritional Shake","144.16","864.96","f1-group.png"),
("2X","Formula 3","Soy &amp; Whey Protein","120.89","241.78","pc-0242.png"),
("1X","Teamix 100g","Lemon &amp; Hibiscus","208.82","208.82","pc-0106.png"),
("2X","Herbal Aloe","Concentrate","155.12","310.24","pc-0006.png"),
("1X","TC Formula","Tablet","184.89","184.89","pc-0077.png"),
("2X","Omega 3","Fish Oil","142.22","284.44","pc-0065.png"),
("1X","Niteworks","Powder Mix","286.66","286.66","pc-3150.png"),
("1X","Mixed Fibre","with Inulin","138.02","138.02","pc-2864.png"),
("1X","Collagen Plus","Powder","252.95","252.95","pc-0056.png"),
("2X","ImmuLift","Elderberry Drink","56.19","112.38","pc-145K.png"),
("1X","Multivitamin","&amp; Minerals","98.45","98.45","pc-3115.png"),
("1X","Celactivo","Kapsul","113.06","113.06","pc-0104.png")]
SZ={'pc-0056.png':'height:60%','pc-145K.png':'height:84%','pc-3115.png':'height:80%','pc-0104.png':'height:80%','f1-group.png':'max-width:92%;max-height:80%','pc-0242.png':'height:58%','pc-2864.png':'height:58%','pc-3150.png':'height:64%','pc-0006.png':'height:90%'}
cards="\n".join(f'<div class="card"><div class="ph"><img src="../vip-35/img/{i}" alt="{n}" style="{SZ.get(i,'height:80%')}"></div><div class="q">{q}</div><div class="vp">{VP[i]} VP</div><div class="b"><h3>{n}</h3><div class="s">{s}</div><hr><div class="u">RM{u} / unit</div><div class="t">RM{t}</div></div></div>' for q,n,s,u,t,i in P)
pk='''<div class="pk"><h4>PAKEJ TURBO 4X · AUTO REJOIN PROGRAM 4 BULAN</h4><div class="tg">Untuk target turun 7–15 kg</div><ul>
<li>Dapat 35% seumur hidup di Herbalife</li><li>Tak perlu membeli tiap bulan</li><li>Boleh buat Turbo 4X cycle untuk fokus target 5–15 kg</li><li>Reshape badan dengan Total Nutrition</li></ul></div>'''
price='''<div class="price"><div class="r0"><span>JUMLAH VP</span><b>523.60 VP</b></div><div class="r1"><span>HARGA RETAIL</span><s>RM4,547.81</s></div><div class="r2"><span>Harga VIP 35%</span><b>RM3,096.65</b></div>
<div class="jimat">JIMAT RM1,451.16</div><div class="su">+ Sign up aktivasi member <b>RM64.80</b> (jika belum sign up)</div></div>'''
free='<div class="free">FREE dalam group 4 bulan &amp; all access semua program di TPFM</div>'
fine='<div class="fine">Harga ikut senarai Herbalife 19 Mei 2026</div>'
css='''*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:'Liberation Sans',Arial,sans-serif;color:#fff}
.poster{position:relative;overflow:hidden;background:radial-gradient(ellipse at 0% 0%,#6b0f14 0%,#2a0608 38%,#0b0b0c 70%);display:flex;flex-direction:column}
.team{color:#E8B84A;font-weight:700;letter-spacing:7px;text-align:center}
h1{text-align:center;font-weight:900;letter-spacing:-1px;line-height:1;white-space:nowrap}h1 span{color:#F2C14E}
.grid{display:grid;grid-template-columns:repeat(4,1fr)}
.card{background:#1b1b1d;border-radius:16px;overflow:hidden;position:relative;border:1px solid #2c2c2e;display:flex;flex-direction:column}
.ph{background:radial-gradient(ellipse at 50% 40%,#fbfbfb 0%,#e4e4e4 75%,#d6d6d6 100%);display:flex;align-items:center;justify-content:center;padding:14px 10px 10px}
.ph{position:relative}.ph img{max-width:95%;object-fit:contain;display:block;position:absolute;left:50%;top:57%;transform:translate(-50%,-50%)}
.q{position:absolute;left:12px;top:12px;background:#C8161D;color:#fff;font-weight:700;padding:3px 11px;border-radius:7px}
.b{padding:12px 18px 14px}.b h3{font-weight:700;-webkit-text-stroke:.6px #fff}.b .s{color:#b9b9bd;margin-top:2px}
.b hr{border:0;border-top:1px solid #38383b;margin:10px 0 8px}.b .u{font-weight:700}.b .t{font-weight:900;color:#F2C14E;margin-top:2px}
.pk{background:#fff;color:#1b1b1d;border-radius:16px}.pk h4{font-weight:900;line-height:1.15}
.pk .tg{display:inline-block;background:#F2C14E;font-weight:700;padding:4px 12px;border-radius:7px;margin-top:10px}
.pk ul{list-style:none;margin-top:6px}.pk li{font-weight:700;line-height:1.3;padding-left:32px;position:relative;margin-top:9px}
.pk li::before{content:"✓";position:absolute;left:0;top:1px;width:22px;height:22px;border-radius:50%;background:#C8161D;color:#fff;font-size:14px;display:flex;align-items:center;justify-content:center}
.price{border:3px solid #F2C14E;border-radius:16px;background:#121213}
.price .r1,.price .r2{display:flex;justify-content:space-between;align-items:center;font-weight:700}
.price .r1{border-bottom:1px dashed #444}.price s{color:#fff;font-weight:700;text-decoration-color:#e0262d;text-decoration-thickness:4px}
.price .r2 b{color:#F2C14E;font-weight:900}
.jimat{background:#C8161D;text-align:center;font-weight:900;border-radius:8px}
.su{text-align:center}.su b{color:#F2C14E}
.free{background:linear-gradient(90deg,#f3b9a0,#f7c9b3);color:#3a1208;text-align:center;font-weight:700;border-radius:16px}
.fine{color:#8a8a8e}
.top img.w{display:block}

.vp{position:absolute;right:10px;top:12px;background:#F2C14E;color:#1a0a0a;font-weight:900;border-radius:7px;-webkit-text-stroke:.3px #1a0a0a}
.vpb{text-align:center}.vpb b{display:inline-block;background:#F2C14E;color:#1a0a0a;font-weight:900;border-radius:40px;letter-spacing:2px;-webkit-text-stroke:.6px #1a0a0a}
.price .r0{display:flex;justify-content:space-between;align-items:center;font-weight:700;background:#F2C14E;color:#1a0a0a;border-radius:8px}.price .r0 b{font-weight:900}
.land .vp{font-size:20px;padding:3px 11px}.port .vp{font-size:16px;padding:3px 9px;top:9px;right:9px}.sq .vp{font-size:14px;padding:2px 8px;top:8px;right:8px}
.land .vpb{margin-top:10px}.land .vpb b{font-size:26px;padding:5px 26px}.land h1{font-size:66px;margin-top:6px}.land .body{margin-top:14px}
.port .vpb{margin-top:10px}.port .vpb b{font-size:24px;padding:4px 24px}
.sq .vpb{margin-top:6px}.sq .vpb b{font-size:20px;padding:3px 20px}
.land .price .r0{font-size:20px;padding:8px 14px;margin-bottom:12px}.land .price .r0 b{font-size:30px}
.port .price .r0{font-size:16px;padding:6px 12px;margin-bottom:8px}.port .price .r0 b{font-size:24px}
.sq .price .r0{font-size:13px;padding:4px 10px;margin-bottom:5px}.sq .price .r0 b{font-size:19px}
.port .ph{height:118px!important}.port .ph img{max-height:108px!important}.sq .ph{height:84px!important}.port .b .s,.sq .b .s{display:none!important}.sq .b hr{margin:3px 0 2px!important}.port .b hr{margin:5px 0 4px!important}'''
land='''.land{width:1920px;height:1080px;padding:30px 56px 26px}
.land .head{display:grid;grid-template-columns:220px 1fr 220px;align-items:center}.land .head .hl{justify-self:end;height:34px}.land .head .w{height:66px}
.land .team{font-size:19px}.land h1{font-size:72px;margin-top:10px}
.land .body{display:grid;grid-template-columns:1fr 540px;gap:22px;margin-top:20px;flex:1}
.land .grid{gap:12px;grid-template-rows:repeat(3,1fr)}.land .ph{flex:1}.land .ph img{max-height:262px;max-width:100%}
.land .b h3{font-size:28px}.land .b .s{font-size:17px}.land .b .u{font-size:18px}.land .b .t{font-size:30px}.land .q{font-size:22px}
.land .side{display:flex;flex-direction:column;gap:22px}
.land .pk{padding:26px 28px}.land .pk h4{font-size:29px}.land .pk li{font-size:20px;margin-top:12px}.land .price{padding:24px 26px}.land .free{padding:24px;font-size:23px}
.land .pk{padding:22px 26px}.land .pk h4{font-size:27px}.land .pk .tg{font-size:19px}.land .pk li{font-size:19px}
.land .price{padding:20px 26px}.land .price .r1{font-size:20px;padding-bottom:12px}.land .price s{font-size:36px}
.land .price .r2{font-size:20px;padding:12px 0}.land .price .r2 b{font-size:58px}.land .jimat{font-size:28px;padding:12px}.land .su{font-size:17px;margin-top:12px}
.land .free{font-size:22px;padding:20px}.land .fine{font-size:13px;text-align:right;margin-top:auto}'''
port='''.port{width:1080px;height:1350px;padding:32px 40px 22px}
.port .head{display:flex;justify-content:space-between;align-items:center}.port .head .w{height:56px}.port .head .hl{height:28px}
.port .team{font-size:17px}.port h1{font-size:66px;margin-top:12px}
.port .grid{gap:12px;margin-top:20px}.port .ph{height:238px}.port .ph img{max-height:218px;max-width:100%}
.port .b{padding:10px 14px 12px}.port .b h3{font-size:23px}.port .b .s{font-size:14px}.port .b .u{font-size:15px}.port .b .t{font-size:23px}.port .q{font-size:19px;left:9px;top:9px}
.port .row{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:14px}
.port .pk{padding:18px 22px}.port .pk h4{font-size:22px}.port .pk .tg{font-size:16px}.port .pk li{font-size:16px}
.port .price{padding:18px 20px;display:flex;flex-direction:column;justify-content:center}.port .price .r1{font-size:16px;padding-bottom:10px}.port .price s{font-size:28px}
.port .price .r2{font-size:16px;padding:10px 0;flex-direction:column;align-items:flex-start}.port .price .r2 b{font-size:50px}.port .jimat{font-size:24px;padding:10px}.port .su{font-size:14px;margin-top:10px}
.port .free{font-size:20px;padding:14px;margin-top:14px}.port .fine{font-size:12px;text-align:center;margin-top:auto}'''
sq='''.sq{width:1080px;height:1080px;padding:28px 36px 18px}
.sq .head{display:flex;justify-content:space-between;align-items:center}.sq .head .w{height:50px}.sq .head .hl{height:26px}
.sq .team{font-size:15px}.sq h1{font-size:58px;margin-top:8px}
.sq .grid{gap:10px;margin-top:16px}.sq .ph{height:186px;padding:0}
.sq .b{padding:8px 12px 10px}.sq .b h3{font-size:25px}.sq .b .s{font-size:13px}.sq .b hr{margin:7px 0 6px}.sq .b .u{font-size:14px}.sq .b .t{font-size:23px}.sq .q{font-size:16px;left:8px;top:8px;padding:2px 9px}
.sq .row{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}
.sq .pk{padding:14px 18px}.sq .pk h4{font-size:18px}.sq .pk .tg{font-size:14px;margin-top:7px}.sq .pk li{font-size:14px;margin-top:6px;padding-left:28px}.sq .pk li::before{width:19px;height:19px;font-size:12px}
.sq .price{padding:12px 18px;display:flex;flex-direction:column;justify-content:center}.sq .price .r1{font-size:14px;padding-bottom:6px}.sq .price s{font-size:24px}
.sq .price .r2{font-size:14px;padding:6px 0}.sq .price .r2 b{font-size:40px}.sq .jimat{font-size:20px;padding:7px}.sq .su{font-size:12px;margin-top:7px}
.sq .free{font-size:17px;padding:11px;margin-top:12px}.sq .fine{font-size:11px;text-align:center;margin-top:auto}'''
def page(title,extra,body):
  return f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>{css}\n{extra}</style></head><body>{body}</body></html>'''
logo_w='<img class="w" src="../vip-35/img/logo-wdt.png" alt="WDT">'; logo_h='<img class="hl" src="../vip-35/img/logo-herbalife.png" alt="Herbalife">'
h1='<h1>VIP PROGRAM <span>35%</span> LIFETIME</h1><div class="vpb"><b>PAKEJ 500 VP</b></div>'
L=f'''<div class="poster land"><div class="head">{logo_w}<div><div class="team">TEAM POWERFIT MALAYSIA · TOTAL NUTRITION</div>{h1}</div>{logo_h}</div>
<div class="body"><div class="grid">{cards}</div><div class="side">{pk}{price}{free}{fine}</div></div></div>'''
Pt=f'''<div class="poster port"><div class="head">{logo_w}<div class="team">TEAM POWERFIT MALAYSIA</div>{logo_h}</div>{h1}
<div class="grid">{cards}</div><div class="row">{pk}{price}</div>{free}{fine}</div>'''
open('landscape.html','w').write(page('VIP Program 35% Lifetime 500 VP (landskap)',land,L))
open('portrait.html','w').write(page('VIP Program 35% Lifetime 500 VP (potret)',port,Pt))
Sq=f'''<div class="poster sq"><div class="head">{logo_w}<div class="team">TEAM POWERFIT MALAYSIA</div>{logo_h}</div>{h1}
<div class="grid">{cards}</div><div class="row">{pk}{price}</div>{free}{fine}</div>'''
open('square.html','w').write(page('VIP Program 35% Lifetime 500 VP (square)',sq,Sq))
