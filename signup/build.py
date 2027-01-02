# Generates slides.html for the "Cara Sign Up Member Herbalife" carousel.
ICON={
'cart':'<path d="M3 4h2l2.4 11.2a1 1 0 0 0 1 .8h9.2a1 1 0 0 0 1-.8L21 8H6"/><circle cx="9" cy="20" r="1.4"/><circle cx="17" cy="20" r="1.4"/>',
'pct':'<path d="M19 5L5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.5-7 8-7s8 3 8 7"/>',
'shield':'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
'key':'<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3"/>',
'check':'<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>',
'bulb':'<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/>',
'card':'<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
'bank':'<path d="M3 10l9-6 9 6M5 10v8M9 10v8M15 10v8M19 10v8M3 21h18"/>',
'bolt':'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
'lock':'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
'id':'<rect x="2" y="5" width="20" height="14" rx="2"/><circle cx="8" cy="12" r="2.5"/><path d="M13 10h5M13 14h4"/>',
'truck':'<path d="M2 6h12v10H2zM14 10h4l3 3v3h-7"/><circle cx="6" cy="18" r="1.8"/><circle cx="17" cy="18" r="1.8"/>',
'list':'<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
'users':'<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.5 3-6 7-6s7 2.5 7 6"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14c3 0 5 2 5 5"/>',
'phone':'<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/>',
}
def ic(n): return f'<svg viewBox="0 0 24 24">{ICON[n]}</svg>'
TOTAL=8
def phone(url,body):
    return f'''<div class="phone"><div class="notch"></div><div class="screen">
<div class="sb"><span>10:08</span><span class="dots">●●● ▮</span></div>
<div class="url">🔒 {url}</div><div class="pc">{body}</div></div></div>'''
def field(label,val,ok=True,pw=False):
    v='••••••••••' if pw else val
    return f'<div class="fl">{label}</div><div class="fi"><span>{v}</span>{"<b>✓</b>" if ok else ""}</div>'
BR='<div class="hl">Herbalife</div>'
def slide(n,step,title,lead,left,ph,hand=None):
    badge=f'<div class="step">{step}</div>' if step else ''
    return f'''<section class="slide">
<div class="blob"></div>
<header><img src="img/logo.png" class="logo"><div class="pg">{n:02d} <i>/ {TOTAL:02d}</i></div></header>
<div class="body"><div class="left">{badge}<h1>{title}</h1><p class="lead">{lead}</p>{left}</div>
<div class="right">{ph}</div></div>
<footer><span>{ic("phone")} Perlukan bantuan? <b>Hubungi coach anda</b></span><span class="sw">{"Leret untuk langkah seterusnya →" if n<TOTAL else "Selamat berbelanja! ✓"}</span></footer>
</section>'''
def items(lst,num=False):
    out='<ul class="it">'
    for i,(a,b,c) in enumerate(lst,1):
        mark=f'<span class="n">{i}</span>' if num else f'<span class="i">{ic(a)}</span>'
        out+=f'<li>{mark}<div><b>{b}</b><small>{c}</small></div></li>'
    return out+'</ul>'
def tip(t,icon='bulb',title='Tip'):
    return f'<div class="tip"><span>{ic(icon)}</span><div><b>{title}</b>{t}</div></div>'

S=[]
# 1 cover
S.append(f'''<section class="slide cover"><div class="blob"></div>
<header><img src="img/logo.png" class="logo"><div class="pg">01 <i>/ 08</i></div></header>
<div class="body"><div class="left">
<div class="kick">PANDUAN LANGKAH DEMI LANGKAH</div>
<h1 class="big">Cara Daftar &amp; Beli <em>Herbalife</em> Dengan ID Sendiri</h1>
<div class="disc"><b>25%</b><span>DISKAUN<br>untuk semua produk</span></div>
{items([('cart','Beli sendiri','Tak perlu tunggu orang belikan'),('clock','Bila-bila masa','Di mana sahaja, 24 jam'),('user','Akaun milik anda','Urus pesanan & semak sejarah pembelian'),('shield','Produk tulen','Terus dari Herbalife')])}
</div><div class="right">{phone('signup.myherbalife.com', BR+'<h4>Buat Akaun Herbalife</h4><p class="sm">Akses MyHerbalife, pesan produk dan banyak lagi.</p>'+field('Alamat E-mel*','nama@gmail.com')+field('Sahkan E-mel*','nama@gmail.com')+field('Kata Laluan*','',pw=True)+'<div class="btn">Teruskan</div>')}</div></div>
<footer><span>{ic("phone")} Perlukan bantuan? <b>Hubungi coach anda</b></span><span class="sw">Leret untuk mula →</span></footer></section>''')
# 2
S.append(slide(2,'LANGKAH 1','Daftar Akaun Dengan ID Sendiri','Imbas kod QR daripada coach anda untuk terus ke laman pendaftaran rasmi Herbalife.',
'<div class="qr"><div class="qrph"><span>LETAK<br>KOD QR<br>DI SINI</span></div><div><b>Imbas kod QR ini</b><small>Buka kamera telefon &amp; halakan ke kod.</small><span class="u">accounts.myherbalife.com</span></div></div>'+tip('Guna pelayar yang stabil seperti Safari, Chrome atau Firefox.'),
phone('accounts.myherbalife.com',BR+'<h4>Buat Akaun Herbalife</h4><p class="sm">Isi maklumat di bawah untuk bermula.</p>'+field('Alamat E-mel*','nama@gmail.com')+field('Sahkan E-mel*','nama@gmail.com')+field('Kata Laluan*','',pw=True)+'<div class="rules"><i>✓</i> Minimum 8 aksara<br><i>✓</i> Huruf besar, kecil &amp; nombor</div><div class="btn">Teruskan</div>')))
# 3
S.append(slide(3,'LANGKAH 2','Sahkan E-mel Anda','Herbalife akan hantar kod pengesahan 6 digit ke e-mel anda.',
items([('', 'Semak peti masuk e-mel','Cari e-mel daripada Herbalife'),('', 'Salin kod 6 digit','Verification pincode dalam e-mel'),('', 'Masukkan kod','Kembali ke laman pendaftaran & tekan Teruskan')],num=True)+tip('Tiada e-mel? Semak folder <b>Spam</b> atau <b>Promotions</b>.'),
phone('accounts.myherbalife.com',BR+'<h4>Sahkan E-mel Anda</h4><p class="sm">Kami telah hantar kod 6 digit ke e-mel anda.</p><div class="fl">Verification Pincode*</div><div class="otp"><i>1</i><i>2</i><i>3</i><i>4</i><i>5</i><i>6</i></div><div class="btn">Teruskan</div><p class="sm c">Tidak terima e-mel? <u>Hantar semula kod</u></p>')))
# 4
S.append(slide(4,'LANGKAH 3','Isi Maklumat Peribadi','Lengkapkan maklumat akaun anda dengan betul.',
items([('', 'Alamat e-mel','Guna e-mel yang aktif'),('', 'Kata laluan','Minimum 8 aksara: huruf besar, huruf kecil, nombor & simbol'),('', 'Sahkan kata laluan','Masukkan semula kata laluan yang sama')],num=True)+tip('Herbalife melindungi data peribadi anda dengan dasar privasi yang ketat.','lock','Maklumat anda selamat'),
phone('accounts.myherbalife.com',BR+'<h4>Buat Akaun Herbalife</h4>'+field('Alamat E-mel*','nama@gmail.com')+field('Sahkan Alamat E-mel*','nama@gmail.com')+field('Kata Laluan*','',pw=True)+field('Pengesahan Kata Laluan*','',pw=True)+'<div class="btn">Teruskan</div>')))
# 5
S.append(slide(5,'LANGKAH 4','Muat Naik Kad Pengenalan','Sahkan identiti anda dengan memuat naik salinan kad pengenalan yang jelas.',
tip('<ul class="dl"><li>Gambar jelas &amp; mudah dibaca</li><li>Semua maklumat kad kelihatan</li><li>Format gambar: <b>JPG / PNG</b></li></ul>','id','Panduan gambar')+'<div class="okno"><span class="ok">✓ Jelas &amp; penuh</span><span class="no">✕ Kabur / terpotong</span></div>',
phone('signup.myherbalife.com',BR+'<div class="warn">!</div><h4 class="c">Kami perlu mengesahkan identiti anda</h4><p class="sm c">Sila muat naik halaman depan Kad Pengenalan.</p><div class="upl"><span>📄 mykad_depan.jpg</span><b>✓</b></div><div class="btn">Tambah Fail</div><p class="sm c okt">✓ Muat naik telah berjaya</p>')))
# 6
S.append(slide(6,'LANGKAH 5','Terus Semak Keluar','Kit Pendaftaran Digital akan dimasukkan ke dalam troli secara automatik.',
items([('', 'Semak item dalam troli','Pastikan item & harga betul'),('', 'Tekan “Terus Semak Keluar”','Untuk ke langkah pembayaran'),('', 'Pilih kaedah penghantaran','Pickup, Self Collect atau Delivery')],num=True)+tip('Anda juga boleh terus tambah produk lain ke dalam troli!','cart','Boleh terus shopping'),
phone('myherbalife.com','<div class="hl sm2">MyHerbalife</div><h4>Troli Beli-belah (1 item)</h4><div class="cart"><div class="ci"><div class="th">KIT</div><div><b>Kit Pendaftaran Digital Pengedar</b><small>SKU H458 · Kuantiti 1</small></div></div><div class="row"><span>Jumlah Kecil</span><b>RM 64.80</b></div></div><div class="btn or">Terus Semak Keluar</div>')))
# 7
S.append(slide(7,'LANGKAH 6','Pendaftaran Berjaya!','Tahniah! Anda kini Pengedar Bebas Herbalife dengan ID sendiri.',
items([('mail','E-mel pengesahan','Anda akan terima e-mel dengan maklumat akaun'),('id','ID Pengedar','Simpan ID anda untuk setiap pembelian'),('users','Selamat datang','Ke keluarga Herbalife!')])+tip('Simpan ID Pengedar dan e-mel pengesahan anda di tempat yang selamat.','lock','Penting'),
phone('signup.myherbalife.com','<div class="succ"><div class="ck">✓</div><h4>Tahniah kerana telah mengambil langkah pertama!</h4><p>Anda kini Pengedar Bebas Herbalife.</p><div class="idb"><small>ID Pengedar anda</small><b>MY•••••••</b></div><p class="sm">E-mel pengesahan akan dihantar sebentar lagi.</p></div>')))
# 8
S.append(slide(8,'LANGKAH 7','Pilih Kaedah Pembayaran','Buat pesanan dan pilih cara bayaran yang paling mudah untuk anda.',
items([('card','Kad Kredit / Debit','Visa / Mastercard'),('bank','Perbankan Atas Talian','Maybank2U, CIMB Clicks, Public Bank dll'),('bolt','FPX','Pembayaran selamat & mudah')])+tip('Transaksi anda selamat. Lepas pembayaran, pesanan akan terus diproses.','shield','Selamat &amp; pantas'),
phone('myherbalife.com','<div class="hl sm2">MyHerbalife</div><h4>Bayar dan Keluar</h4><div class="fl">Cara Pembayaran</div><div class="rad"><i></i>Kad Kredit</div><div class="rad on"><i></i>Perbankan Atas Talian</div><div class="sel">Maybank2U ▾</div><div class="fpx">FPX</div><div class="btn">Teruskan ke Pembayaran →</div>')))

CSS=open('style.css').read()
open('slides.html','w').write(f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800;900&family=Playfair+Display:ital,wght@0,700;0,800;1,700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{"".join(S)}</body></html>''')
