# Pasang web timbang klien

1. **Buka Google Sheet baru.** Di komputer, buka sheets.new dan namakan fail, contohnya Timbang Klien.
2. **Buka Apps Script.** Dalam Sheet itu, klik Extensions, kemudian Apps Script.
3. **Tampal kod.** Padam semua yang ada dalam kotak kod, tampal kod web, kemudian tekan ikon simpan.
4. **Jalankan sediakan.** Pilih fungsi sediakan di bar atas dan klik Run. Google akan minta kebenaran untuk akaun coach. Kalau keluar amaran "Google hasn't verified this app", klik Advanced, kemudian Go to project. Amaran ini biasa untuk kod yang dipasang sendiri.
5. **Tetapkan tarikh dan kod group.** Balik ke Sheet, buka tab Tetapan. Ubah Tarikh Hari 1 dan Kod group. Jangan tukar tarikh selepas program bermula.
6. **Terbitkan web.** Dalam Apps Script, klik Deploy, New deployment, pilih jenis Web app. Execute as: Me. Who has access: Anyone. Klik Deploy dan salin link Web app.
7. **Cuba dahulu, kemudian kongsi.** Buka link di telefon dan daftar sebagai klien percubaan. Padam baris percubaan dalam tab Klien dan Rekod, kemudian hantar link dan kod group ke WhatsApp group.

## Tab dalam Sheet

- **Leaderboard:** Ranking terkini dengan berat sebenar, siapa belum timbang dan siapa perlu disemak. Untuk coach sahaja.
- **Rekod:** Semua berat. Perubahan lebih 5% ditanda SEMAK dan tidak masuk ranking sehingga coach tukar kepada OK atau TOLAK.
- **Klien:** Nama dan PIN. Kalau klien lupa PIN, lihat di sini.

## Nota

- Jangan kongsi Google Sheet dengan klien. Kongsi link web sahaja.
- Klien boleh isi lewat: berat pada Hari 5 hingga 9 dikira sebagai Hari 5, dan begitu seterusnya.
- Kitaran baru bermula sendiri selepas Hari 30. Berat Hari 30 menjadi berat mula bulan baru.
- Klien yang masuk lewat: timbangan pertama mereka menjadi berat mula.
