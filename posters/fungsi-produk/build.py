# Fungsi setiap produk dalam Set Kurus Cantik Sihat (dari label / katalog Herbalife MY).
IMG = "../vip-35/img/"
P = [
 ("Formula 1", "f1-group.png", "18.5 g protein · 24 vitamin &amp; mineral*", "Hidangan seimbang, bantu kawal berat badan"),
 ("Formula 3", "pc-0242.png", "Protein soya &amp; whey", "Tambah protein, bantu bina &amp; kekalkan otot"),
 ("Teamix 100g", "pc-0106.png", "Ekstrak teh · 6 kcal sahaja", "Bantu tenaga &amp; segar sepanjang hari"),
 ("Herbal Aloe", "pc-0006.png", "Dibuat daripada aloe vera", "Bantu penghadaman"),
 ("Mixed Fibre", "pc-2864.png", "5 g serat larut &amp; tak larut", "Sokong bakteria baik usus &amp; penghadaman"),
 ("Collagen Plus", "pc-0056.png", "Kolagen ikan · vitamin C · CoQ10", "Sokong kulit sihat &amp; cantik"),
 ("ImmuLift", "pc-145K.png", "Beta-glucan · vitamin C, D &amp; zink", "Sokong sistem imun badan"),
 ("TurmeriX", "pc-218K.png", "336 mg ekstrak kunyit", "Secara tradisi untuk legakan sakit sendi"),
 ("Multivitamin", "pc-3115.png", "Vitamin &amp; mineral harian", "Lengkapkan nutrisi, sokong metabolisme tenaga"),
 ("Celactivo", "pc-0104.png", "Asid alfa lipoik · vitamin B1, B2, B6", "Antioksidan &amp; bantu metabolisme tenaga"),
 ("Omega 3", "pc-0065.png", "Minyak ikan · EPA &amp; DHA", "Bantu kekalkan badan sihat"),
 ("Niteworks", "pc-3150.png", "L-Arginine · taurin · vitamin C &amp; E", "Sokong badan sihat &amp; antioksidan"),
]
SZ = {"f1-group.png": "width:96%;height:auto;max-height:90%;max-width:96%", "pc-0242.png": "height:76%", "pc-2864.png": "height:76%", "pc-0056.png": "height:78%",
      "pc-3150.png": "height:72%", "pc-0006.png": "height:92%"}
cards = "\n".join(f'''<div class="card"><div class="ph"><img src="{IMG}{i}" alt="{n}" style="{SZ.get(i, 'height:86%')}"></div>
<div class="b"><div class="no">{k+1:02d}</div><h3>{n}</h3><div class="ing">{a}</div><div class="fn">{f}</div></div></div>''' for k, (n, i, a, f) in enumerate(P))
css = '''*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:'Liberation Sans',Arial,sans-serif;color:#fff}
.poster{position:relative;overflow:hidden;background:radial-gradient(ellipse at 0% 0%,#6b0f14 0%,#2a0608 38%,#0b0b0c 70%);display:flex;flex-direction:column}
.poster>*{flex:none}
.head{display:flex;justify-content:space-between;align-items:center}
.team{color:#E8B84A;font-weight:700;letter-spacing:7px;text-align:center}
h1{text-align:center;font-weight:900;letter-spacing:-1px;line-height:1;white-space:nowrap;-webkit-text-stroke:1.5px currentColor}h1 span{color:#F2C14E}
.sub{text-align:center}.sub b{display:inline-block;background:#F2C14E;color:#1a0a0a;font-weight:900;border-radius:40px;letter-spacing:2px;-webkit-text-stroke:.6px #1a0a0a}
.grid{display:grid;flex:1!important}
.card{background:#1b1b1d;border:1px solid #2c2c2e;border-radius:16px;overflow:hidden;display:flex}
.ph{position:relative;flex:none;background:radial-gradient(ellipse at 50% 40%,#fbfbfb 0%,#e4e4e4 75%,#d6d6d6 100%)}
.ph img{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);max-width:92%;object-fit:contain}
.b{position:relative;flex:1;display:flex;flex-direction:column;justify-content:center;min-width:0}
.no{position:absolute;font-weight:900;color:#3a3a3e}
.b h3{font-weight:700;-webkit-text-stroke:1px #fff;line-height:1.05}
.ing{display:inline-block;align-self:flex-start;background:#F2C14E;color:#1a0a0a;font-weight:700;border-radius:6px;line-height:1.25}
.fn{font-weight:700;color:#e6e6e8;line-height:1.3}
.fine{color:#8a8a8e;text-align:center}'''
port = '''.port{width:1080px;height:1350px;padding:32px 40px 18px}
.port .head .w{height:56px}.port .head .hl{height:28px}.port .team{font-size:17px}
.port h1{font-size:64px;margin-top:12px}.port .sub{margin-top:12px}.port .sub b{font-size:22px;padding:4px 24px}
.port .grid{grid-template-columns:1fr 1fr;grid-template-rows:repeat(6,1fr);gap:12px;margin-top:20px}
.port .ph{width:150px}.port .b{padding:10px 16px}.port .no{right:12px;top:8px;font-size:22px}
.port .b h3{font-size:25px}.port .ing{font-size:14px;padding:3px 8px;margin-top:7px}.port .fn{font-size:17px;margin-top:7px}
.port .fine{font-size:12px;margin-top:10px}'''
land = '''.land{width:1920px;height:1080px;padding:28px 56px 18px}
.land .head .w{height:62px}.land .head .hl{height:32px}.land .team{font-size:19px}
.land h1{font-size:66px;margin-top:4px}.land .sub{margin-top:10px}.land .sub b{font-size:22px;padding:4px 24px}
.land .grid{grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(4,1fr);gap:14px;margin-top:18px}
.land .ph{width:170px}.land .b{padding:10px 18px}.land .no{right:14px;top:8px;font-size:24px}
.land .b h3{font-size:27px}.land .ing{font-size:15px;padding:3px 9px;margin-top:8px}.land .fn{font-size:18px;margin-top:8px}
.land .fine{font-size:12px;margin-top:10px}'''
sq = '''.sq{width:1080px;height:1080px;padding:26px 34px 14px}
.sq .head .w{height:48px}.sq .head .hl{height:24px}.sq .team{font-size:15px}
.sq h1{font-size:54px;margin-top:6px}.sq .sub{margin-top:8px}.sq .sub b{font-size:18px;padding:3px 20px}
.sq .grid{grid-template-columns:1fr 1fr;grid-template-rows:repeat(6,1fr);gap:9px;margin-top:14px}
.sq .ph{width:118px}.sq .b{padding:6px 12px}.sq .no{right:10px;top:5px;font-size:18px}
.sq .b h3{font-size:21px}.sq .ing{font-size:12px;padding:2px 7px;margin-top:5px}.sq .fn{font-size:14px;margin-top:5px}
.sq .fine{font-size:10px;margin-top:7px}'''
logo_w = f'<img class="w" src="{IMG}logo-wdt.png" alt="WDT">'; logo_h = f'<img class="hl" src="{IMG}logo-herbalife.png" alt="Herbalife">'
fine = '<div class="fine">*Bila dibancuh dengan 240 ml susu rendah lemak. Fungsi ikut label &amp; maklumat produk Herbalife Malaysia. Produk ini bukan untuk mendiagnosis, merawat atau menyembuhkan penyakit.</div>'
def page(cls, w_title, extra):
    return f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>Fungsi Produk · Set Kurus Cantik Sihat ({w_title})</title>
<style>{css}\n{extra}</style></head><body><div class="poster {cls}"><div class="head">{logo_w}<div class="team">TEAM POWERFIT MALAYSIA</div>{logo_h}</div>
<h1>FUNGSI <span>SETIAP</span> PRODUK</h1><div class="sub"><b>SET KURUS CANTIK SIHAT</b></div>
<div class="grid">{cards}</div>{fine}</div></body></html>'''
open("portrait.html", "w").write(page("port", "potret", port))
open("landscape.html", "w").write(page("land", "landskap", land))
open("square.html", "w").write(page("sq", "square", sq))
