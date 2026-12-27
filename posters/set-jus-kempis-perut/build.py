VP={'f1-group.png': '23.95', 'pc-0242.png': '17.95', 'pc-0106.png': '34.95', 'pc-0006.png': '24.95', 'pc-2864.png': '22.95', 'pc-0056.png': '43.55', 'pc-145K.png': '9.50', 'pc-218K.png': '22.30', 'pc-3115.png': '19.95', 'pc-0104.png': '20.50', 'pc-0065.png': '25.75', 'pc-3150.png': '48.75'}
P=[('1X', 'Herbal Aloe', 'Sokong penghadaman yang selesa', 'Retail RM228.15', '25%: <b>RM175.98</b>', 'pc-0006.png'),
('1X', 'Teamix 100g', 'Bantu tenaga &amp; segar sepanjang hari', 'Retail RM307.14', '25%: <b>RM236.91</b>', 'pc-0106.png'),
('1X', 'Mixed Fibre', 'Tambah serat, sokong usus sihat', 'Retail RM203.00', '25%: <b>RM156.58</b>', 'pc-2864.png'),
('1X', 'Collagen Plus', 'Sokong kulit sihat &amp; cantik', 'Retail RM372.04', '25%: <b>RM286.97</b>', 'pc-0056.png'),
('1X', 'ImmuLift', 'Sokong sistem imun badan', 'Retail RM82.64', '25%: <b>RM63.74</b>', 'pc-145K.png'),
('1X', 'Niteworks', 'Sokong badan sihat &amp; antioksidan', 'Retail RM421.62', '25%: <b>RM325.22</b>', 'pc-3150.png')]
SZ={'pc-0006.png':'height:96%','pc-0106.png':'height:60%','pc-2864.png':'height:74%','pc-0056.png':'height:78%','pc-145K.png':'height:92%','pc-3150.png':'height:62%'}
cards="\n".join(f'<div class="card"><div class="ph"><img src="../vip-35/img/{i}" alt="{n}" style="{SZ.get(i,'height:80%')}"></div><div class="q">{q}</div><div class="vpc1">{VP[i]} VP</div><div class="b"><h3>{n}</h3><div class="s">{s}</div><hr><div class="u">{u}</div><div class="t">{t}</div></div></div>' for q,n,s,u,t,i in P)
pk='''<div class="pk"><h4>SET JUS KEMPIS PERUT · 6 PRODUK</h4><div class="tg">Jus harian, perut rasa selesa</div><ul>
<li>Aloe &amp; Fibre sokong penghadaman yang selesa</li><li>Teamix bantu tenaga &amp; rasa segar</li><li>Collagen untuk kulit cantik</li><li>ImmuLift &amp; Niteworks sokong badan sihat</li></ul></div>'''
price='''<div class="price"><div class="r1"><span>HARGA RETAIL</span><s>RM1,614.59</s></div><div class="r2"><span>Harga 25%</span><b>RM1,245.40</b></div>
<div class="jimat">JIMAT RM369.19</div><div class="su">+ Aktivasi akaun member <b>RM64.80</b> <span style="white-space:nowrap">*jika belum sign up</span></div></div>'''
free=''
fine='<div class="vpline">Jumlah VP: <b>184.65 VP</b> · 6 produk · 1 unit setiap satu</div><div class="fine tn">MINUM SETIAP HARI<small>VP ikut senarai Herbalife 19 Mei 2026</small></div>'
css='''*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:'Liberation Sans',Arial,sans-serif;color:#fff}
.poster{position:relative;overflow:hidden;background:radial-gradient(ellipse at 0% 0%,#6b0f14 0%,#2a0608 38%,#0b0b0c 70%);display:flex;flex-direction:column}
.team{color:#E8B84A;font-weight:700;letter-spacing:7px;text-align:center}
h1{text-align:center;font-weight:900;letter-spacing:-1px;line-height:1;white-space:nowrap}h1 span{color:#F2C14E}
.grid{display:grid;grid-template-columns:repeat(3,1fr)}
.card{background:#1b1b1d;border-radius:16px;overflow:hidden;position:relative;border:1px solid #2c2c2e;display:flex;flex-direction:column}
.ph{background:radial-gradient(ellipse at 50% 40%,#fbfbfb 0%,#e4e4e4 75%,#d6d6d6 100%);display:flex;align-items:center;justify-content:center;padding:14px 10px 10px}
.ph{position:relative}.ph img{max-width:95%;object-fit:contain;display:block;position:absolute;left:50%;top:57%;transform:translate(-50%,-50%)}
.q{position:absolute;left:12px;top:12px;background:#C8161D;color:#fff;font-weight:700;padding:3px 11px;border-radius:7px}
.b{padding:12px 18px 14px}.b h3{font-weight:700;-webkit-text-stroke:1.2px #fff}.b .s{font-weight:700}.pk h4,.pk li,.tg,.free,.price{-webkit-text-stroke:.3px currentColor}h1{-webkit-text-stroke:1.5px currentColor}.b .s{color:#b9b9bd;margin-top:2px}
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
.fine.tn{color:#F2C14E;font-weight:700;text-align:center;letter-spacing:2px;-webkit-text-stroke:1px #F2C14E}
.land .fine.tn{font-size:44px;text-align:center}.port .fine.tn{font-size:38px;margin:auto 0}.sq .fine.tn{font-size:30px;-webkit-text-stroke:1px #F2C14E;margin-top:8px}
.fine.tn small{display:block;font-size:13px;color:#8a8a8e;font-weight:400;letter-spacing:0;-webkit-text-stroke:0;margin-top:4px}.sq .fine.tn small{font-size:11px;margin-top:0}'''
land='''.land{width:1920px;height:1080px;padding:30px 56px 26px}
.land .head{display:grid;grid-template-columns:220px 1fr 220px;align-items:center}.land .head .hl{justify-self:end;height:34px}.land .head .w{height:66px}
.land .team{font-size:19px}.land h1{font-size:72px;margin-top:10px}
.land .body{display:grid;grid-template-columns:1fr 540px;gap:22px;margin-top:20px;flex:1}
.land .grid{gap:16px;grid-template-rows:1fr 1fr}.land .ph{flex:1}.land .ph img{max-height:262px;max-width:100%}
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
css+='''
.grid{grid-template-rows:repeat(2,1fr)!important}
.vpc{background:linear-gradient(160deg,#F2C14E,#d99a2b);border:0;align-items:center;justify-content:center}
.vpi{text-align:center;color:#1a0a0a}.vpi span{display:block;font-weight:700;letter-spacing:4px}.vpi b{display:block;font-weight:700;line-height:1;-webkit-text-stroke:2px #1a0a0a}.vpi i{display:block;font-style:normal;font-weight:700}.vpi em{display:block;font-style:normal;font-weight:700;margin-top:6px}
.land .grid{gap:12px}.land .ph img{max-height:none}.land .b{padding:8px 16px 10px}.land .b h3{font-size:23px}.land .b .s{font-size:14px}.land .b hr{margin:6px 0 5px}.land .b .u{font-size:15px}.land .b .t{font-size:23px}.land .q{font-size:18px;left:9px;top:9px}
.land .vpi span{font-size:20px}.land .vpi b{font-size:84px}.land .vpi i{font-size:34px}.land .vpi em{font-size:16px}
.port .grid{gap:10px;margin-top:16px}.port .ph{height:150px}.port .b{padding:7px 12px 9px}.port .b h3{font-size:20px}.port .b .s{font-size:12px}.port .b hr{margin:5px 0 4px}.port .b .u{font-size:13px}.port .b .t{font-size:19px}.port .q{font-size:15px;padding:2px 8px}
.port .vpi span{font-size:16px}.port .vpi b{font-size:66px}.port .vpi i{font-size:28px}.port .vpi em{font-size:13px}
.sq .grid{gap:7px;margin-top:10px}.sq .ph{height:112px}.sq .b{padding:5px 10px 7px}.sq .b h3{font-size:18px}.sq .b .s{font-size:11px}.sq .b hr{margin:4px 0 3px}.sq .b .u{font-size:11px}.sq .b .t{font-size:16px}.sq .q{font-size:13px;padding:1px 7px;left:6px;top:6px}
.sq .vpi span{font-size:13px}.sq .vpi b{font-size:52px}.sq .vpi i{font-size:22px}.sq .vpi em{font-size:11px}
.sq h1{font-size:52px}.sq .row{margin-top:10px}.sq .free{margin-top:10px;padding:9px}

.port .ph{height:89px!important}.sq .ph{height:82px!important}.sq .b .s{display:none}
.land .vpi b{font-size:64px!important}.port .vpi b{font-size:54px!important}.sq .vpi b{font-size:44px!important}
.vpb{text-align:center}.vpb b{display:inline-block;background:#F2C14E;color:#1a0a0a;font-weight:900;border-radius:40px;letter-spacing:2px;-webkit-text-stroke:.6px #1a0a0a}
.vpi strong{display:inline-block;background:#1a0a0a;color:#F2C14E;font-weight:900;border-radius:20px;margin-top:6px}
.land .vpb{margin-top:10px}.land .vpb b{font-size:26px;padding:5px 26px}.land .vpi strong{font-size:15px;padding:4px 12px}
.port .vpb{margin-top:10px}.port .vpb b{font-size:24px;padding:4px 24px}.port .vpi strong{font-size:12px;padding:3px 10px}
.sq .vpb{margin-top:6px}.sq .vpb b{font-size:20px;padding:3px 20px}.sq .vpi strong{font-size:10px;padding:2px 8px;margin-top:4px}
.land h1{font-size:66px;margin-top:6px}.land .body{margin-top:14px}
.vpc1{position:absolute;background:#F2C14E;color:#1a0a0a;font-weight:900;border-radius:7px;-webkit-text-stroke:.3px #1a0a0a}
.land .vpc1{font-size:12px;padding:2px 7px;right:9px;top:9px;border-radius:5px}.port .vpc1{font-size:11px;padding:2px 6px;right:7px;top:7px;border-radius:5px}.sq .vpc1{font-size:10px;padding:1px 5px;right:6px;top:6px;border-radius:4px}

.price .r0{display:flex;justify-content:space-between;align-items:center;font-weight:700;background:#F2C14E;color:#1a0a0a;border-radius:8px}.price .r0 b{font-weight:900}
.land .price .r0{font-size:20px;padding:8px 14px;margin-bottom:12px}.land .price .r0 b{font-size:30px}
.port .price .r0{font-size:16px;padding:6px 12px;margin-bottom:8px}.port .price .r0 b{font-size:24px}
.sq .price .r0{font-size:13px;padding:4px 10px;margin-bottom:5px}.sq .price .r0 b{font-size:19px}
.land .vpi b{font-size:110px!important}.port .vpi b{font-size:80px!important}.sq .vpi b{font-size:64px!important}
.land .vpi strong{font-size:22px;padding:5px 16px}.port .vpi strong{font-size:16px;padding:4px 12px}.sq .vpi strong{font-size:13px;padding:3px 10px}
.land .side{gap:14px!important}.land .fine.tn{font-size:32px!important}.land .price{padding:16px 24px!important}.land .pk{padding:18px 24px!important}
.ph img{top:51%!important}
.land .b .s,.port .b .s{display:none}
.port .fine.tn{font-size:0!important;-webkit-text-stroke:0!important;margin:6px 0 0!important}.port .fine.tn small{font-size:11px}
.port .ph{height:204px!important}.land .ph{min-height:0}
.sq .ph{height:166px!important}.sq h1{font-size:48px!important;margin-top:4px!important}.sq .vpb{margin-top:4px!important}.sq .vpb b{font-size:17px!important;padding:2px 16px!important}
.sq .b{padding:4px 10px 5px!important}.sq .b hr{margin:3px 0 2px!important}.sq .grid{margin-top:8px!important}
.sq .pk{padding:10px 16px!important}.sq .pk li{margin-top:4px!important}.sq .price{padding:9px 16px!important}.sq .row{margin-top:8px!important}.sq .free{margin-top:8px!important;padding:8px!important}
.b hr,.b .u,.b .t{display:none!important}
.land .b .s,.port .b .s,.sq .b .s{display:block!important}
.land .b{padding:12px 16px 14px!important}.land .b h3{font-size:27px!important}.land .b .s{font-size:17px!important;margin-top:4px}
.port .b{padding:10px 12px 12px!important}.port .b h3{font-size:22px!important}.port .b .s{font-size:14px!important;margin-top:3px}
.sq .b{padding:7px 10px 9px!important}.sq .b h3{font-size:19px!important}.sq .b .s{font-size:12px!important;margin-top:2px}
.vbox{display:flex!important;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:linear-gradient(160deg,#F2C14E,#d99a2b)!important;border:0!important;color:#1a0a0a}
.vbox span{font-weight:700;letter-spacing:5px}.vbox b{font-weight:900;line-height:1;-webkit-text-stroke:2px #1a0a0a}.vbox i{font-style:normal;font-weight:900}.vbox em{font-style:normal;font-weight:700;margin-top:6px}
.land .vbox span{font-size:16px}.land .vbox b{font-size:54px;-webkit-text-stroke:1px #1a0a0a}.land .vbox i{font-size:22px}.land .vbox em{font-size:15px}
.port .vbox span{font-size:14px}.port .vbox b{font-size:44px;-webkit-text-stroke:1px #1a0a0a}.port .vbox i{font-size:18px}.port .vbox em{font-size:13px}
.sq .vbox span{font-size:11px}.sq .vbox b{font-size:34px;-webkit-text-stroke:1px #1a0a0a}.sq .vbox i{font-size:14px}.sq .vbox em{font-size:10px}
.vpline{text-align:center;color:#e6e6e8;font-weight:700}.vpline b{color:#F2C14E}
.land .vpline{font-size:17px;margin-top:4px}.port .vpline{font-size:15px;margin-top:10px}.sq .vpline{font-size:13px;margin-top:7px}
.b .s{color:#d7d7da!important;line-height:1.25;font-weight:700;min-height:2.5em}
.port .row,.sq .row{grid-template-columns:1fr!important}
.port .pk ul,.sq .pk ul{display:grid;grid-template-columns:1fr 1fr;column-gap:22px}
.port .pk,.sq .pk{display:grid;grid-template-columns:auto 1fr;column-gap:24px;align-items:center}.port .pk h4,.sq .pk h4{grid-column:1/-1}
.port .pk .tg,.sq .pk .tg{align-self:start}
.port .row,.sq .row{grid-template-columns:1.1fr 1fr!important}.port .pk,.sq .pk,.port .pk ul,.sq .pk ul{display:block!important}
.port .ph{height:168px!important}.sq .ph{height:140px!important}.sq .b .s{display:none}.sq .pk .tg{display:none}.sq .pk li{font-size:13px!important}
.land .ph{height:auto!important;flex:1}.port .ph{height:236px!important}.sq .ph{height:214px!important}.land .vpc1,.port .vpc1,.sq .vpc1{font-size:17px!important;padding:3px 9px!important}.land .q,.port .q,.sq .q{font-size:20px!important}.sq .b .s{display:block!important}.land .ph img,.port .ph img,.sq .ph img{max-height:92%}
.price s{text-decoration:none!important}.b h3{font-size:30px!important}
.b hr,.b .u,.b .t{display:block!important}.b .u{color:#e6e6e8}.b .t b{font-weight:900}.land .b .u,.port .b .u{font-size:19px!important}.land .b .t,.port .b .t{font-size:30px!important}.sq .b .u{font-size:15px!important}.sq .b .t{font-size:23px!important}.sq .b .s{display:none!important}.b .s{font-size:18px!important}'''
def page(title,extra,body):
  return f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>{css}\n{extra}</style></head><body>{body}</body></html>'''
logo_w='<img class="w" src="../vip-35/img/logo-wdt.png" alt="WDT">'; logo_h='<img class="hl" src="../vip-35/img/logo-herbalife.png" alt="Herbalife">'
h1='<h1>SET JUS <span>KEMPIS</span> PERUT</h1>'
L=f'''<div class="poster land"><div class="head">{logo_w}<div><div class="team">TEAM POWERFIT MALAYSIA</div>{h1}</div>{logo_h}</div>
<div class="body"><div class="grid">{cards}</div><div class="side">{pk}{price}{free}{fine}</div></div></div>'''
Pt=f'''<div class="poster port"><div class="head">{logo_w}<div class="team">TEAM POWERFIT MALAYSIA</div>{logo_h}</div>{h1}
<div class="grid">{cards}</div><div class="row">{pk}{price}</div>{free}{fine}</div>'''
open('landscape.html','w').write(page('Set Jus Kempis Perut (landskap)',land,L))
open('portrait.html','w').write(page('Set Jus Kempis Perut (potret)',port,Pt))
Sq=f'''<div class="poster sq"><div class="head">{logo_w}<div class="team">TEAM POWERFIT MALAYSIA</div>{logo_h}</div>{h1}
<div class="grid">{cards}</div><div class="row">{pk}{price}</div>{free}{fine}</div>'''
open('square.html','w').write(page('Set Jus Kempis Perut (square)',sq,Sq))
