---
name: leaderboard-klien
description: Rekod berat klien Coach Haslina pada Hari 1, 5, 10, 15, 20, 25 dan 30, kira result turun berat, dan hasilkan poster leaderboard Top 10 serta ranking semua klien, kemudian mula kitaran bulan baru. Guna bila coach tulis "leaderboard", "result klien", "update berat klien", "ranking klien", "top 10 klien", "siapa paling banyak turun", "result hari 5", "kitaran baru", atau bila coach tampal senarai nama dan berat klien, walaupun dia tidak sebut nama skill ini.
---

# Leaderboard Klien

Satu fail Excel menyimpan berat semua klien. Skrip mengira dan melukis poster, jadi jangan kira ranking sendiri.
Balas coach dalam Bahasa Melayu yang ringkas.

`S` = folder skill ini. Perlu Python dengan `openpyxl` dan `pillow` (`pip install openpyxl pillow` jika tiada).

## Kitaran 30 hari

Timbang pada Hari 1 (berat asas), 5, 10, 15, 20, 25, 30. Leaderboard keluar pada setiap hari timbang selepas Hari 1.
Selepas Hari 30, mulakan kitaran baru: berat Hari 30 menjadi Hari 1 baru.

## Langkah

1. **Dapatkan fail Excel.** Sesi cloud tidak menyimpan fail, jadi minta coach muat naik `data-klien.xlsx` yang terakhir. Kalau ini kali pertama, tanya tarikh Hari 1 dan bina fail baru:
   ```bash
   python3 $S/scripts/leaderboard.py mula data-klien/data-klien.xlsx --tarikh 2027-01-01
   ```
2. **Masukkan berat.** Tulis senarai coach ke fail teks, satu klien sebaris (`Siti Aminah 72.4`), kemudian:
   ```bash
   python3 $S/scripts/leaderboard.py rekod data-klien/data-klien.xlsx --hari 5 --senarai berat.txt
   ```
   Hari 1 mendaftar nama baru secara automatik. Pada hari lain, nama yang tidak dikenali ditolak kerana biasanya ia salah eja. Semak dengan coach; guna `--tambah` hanya jika memang klien baru. Kalau berat dalam gambar kabur, tanya. Jangan teka.
3. **Hasilkan result.**
   ```bash
   python3 $S/scripts/leaderboard.py result data-klien/data-klien.xlsx --hari 5 --output data-klien/hari-5
   ```
   Output: `top10.png`, `semua-1.png` (dan seterusnya), serta sheet `Result K1-H5` dalam Excel.
4. **Semak.** Baca amaran skrip dan lihat setiap poster sebelum hantar. Berat yang berubah lebih 5% antara dua timbangan mungkin salah taip: sahkan dengan coach dahulu. Kalau betul, cadangkan coach hubungi klien itu secara peribadi, dan jangan raikan sebagai pencapaian.
5. **Hantar** poster dan Excel terkini. Ingatkan coach simpan Excel itu untuk timbangan seterusnya. Beritahu siapa belum timbang (hanya kepada coach) dan tarikh timbang seterusnya. Sertakan ucapan pendek untuk WhatsApp group: tahniah Top 3, semangat untuk yang lain, CTA "tanya dalam group".
6. **Selepas Hari 30:**
   ```bash
   python3 $S/scripts/leaderboard.py kitaran-baru data-klien/data-klien.xlsx --tarikh 2027-01-31
   ```

## Cara ranking

- Ikut **% turun daripada berat Hari 1**, supaya adil untuk klien ringan dan berat. Coach boleh minta ikut kg: tambah `--ikut kg`.
- Klien dengan nilai yang sama berkongsi tempat, jadi Top 10 boleh melebihi 10 nama jika seri di tempat ke-10.
- Hanya klien yang ada berat Hari 1 dan hari itu masuk ranking. Jangan guna berat lama atau anggaran untuk mengisi yang kosong.
- Klien yang belum turun disenaraikan di bawah "Teruskan usaha" tanpa nombor, supaya tiada siapa dimalukan.

## Privasi

Berat badan ialah data peribadi, dan repo ini public.

- Poster papar % turun sahaja (atau kg sahaja dengan `--ikut kg`). Jangan papar kedua-duanya kerana berat sebenar boleh dikira balik. Excel untuk coach sahaja.
- Simpan semua data dan poster dalam `data-klien/` (sudah di-gitignore). Jangan commit atau terbitkan ke link awam.
- Untuk posting di media sosial, guna `--nama-pendek` (contoh "Siti A.") dan ingatkan coach dapatkan izin klien.

## Gaya

Poster 1080x1920, tema krim dan coklat, tanpa handle melainkan coach minta (`--handle "@..."`). Kekalkan nota "Keputusan setiap individu berbeza".
