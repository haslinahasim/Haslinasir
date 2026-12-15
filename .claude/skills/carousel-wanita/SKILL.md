---
name: carousel-wanita
description: Buat carousel Instagram yang estetik & feminin (saiz tepat 1080x1350) tentang isu wanita — berat badan, hormon, emosi, self-care, kesihatan, keyakinan diri — dengan nama IG @coach_haslina.nasir di atas setiap slide dan slide akhir CTA "Join Program Kurus Cantik Sihat bersama Coach Haslina, DM/Komen CANTIK" atau "Join Program Coaching Online bersama Coach Haslina, DM CANTIK". Guna bila user minta "buat carousel", "carousel IG", "posting carousel", "slide IG", atau beri topik untuk post carousel.
---

# Carousel Wanita — Coach Haslina

Hasilkan carousel Instagram yang lembut, estetik dan feminin dalam Bahasa Melayu santai,
tentang masalah dan topik wanita. Setiap slide:

- **Saiz tepat 1080 × 1350 px** (IG portrait 4:5 — saiz paling besar di feed).
- **Nama IG di atas**: `@coach_haslina.nasir` + avatar huruf "H" + label "Coach Haslina".
- Nombor slide (01 / 07), titik progress dan "Swipe →" di bawah.
- **Slide terakhir sentiasa CTA** (ditambah automatik jika tiada).

## Langkah kerja

1. **Faham topik.** Jika user hanya beri topik ringkas, terus buat — jangan banyak tanya.
   Tanya hanya jika tak jelas CTA mana yang nak diguna (default: `kurus`).
   - Topik berat badan, diet, perut buncit, metabolisma, lepas bersalin → `"cta": "kurus"`
   - Topik mindset, emosi, disiplin, gaya hidup, coaching umum → `"cta": "coaching"`
2. **Tulis isi** (Bahasa Melayu santai, mesra, macam kakak nasihat adik — guna "awak"):
   - 6–8 slide jumlahnya (termasuk CTA). Max 10.
   - **Slide 1 (cover)** = hook kuat: nombor + masalah + rasa ingin tahu.
     Contoh: "5 Sebab Perut *Tak Kempis* Walaupun Dah Diet", "Tanda Hormon Awak *Tak Seimbang*".
   - **Slide tengah** = satu idea satu slide. Tajuk ≤ 6 patah perkataan, body ≤ 30 patah perkataan.
   - Slide kedua terakhir boleh jadi `list` (tips praktikal) atau `quote` (ayat menyentuh hati).
   - Bertimbang rasa & empati — jangan body-shaming, jangan janji keputusan perubatan/berat tertentu.
   - Guna `*perkataan*` untuk highlight italic berwarna (1 highlight setiap tajuk sudah cukup).
3. **Tema: SENTIASA guna `nude` (krim & coklat)** — ini warna tetap jenama Coach Haslina supaya feed IG seragam. Guna tema lain HANYA jika user minta secara khusus.
4. **Tulis fail JSON** (format di bawah) dalam scratchpad atau folder kerja, kemudian render:
   ```bash
   node .claude/skills/carousel-wanita/scripts/render.js <content.json> <output-dir>
   ```
   Output: `slide-01.png`, `slide-02.png`, … siap untuk upload ke IG mengikut susunan.
5. **Semak visual**: buka 1–2 slide (atau buat contact sheet) — pastikan teks tak terpotong
   dan tak terlalu padat. Jika padat, pendekkan teks (skrip juga auto-kecilkan font).
6. **Hantar kepada user**: semua PNG + **caption IG** siap copy-paste:
   - Hook 1 baris + 3–5 baris nilai ringkas + CTA ("DM / komen CANTIK…") + 8–12 hashtag
   - **Hashtag wajib (letak dahulu dalam setiap caption):**
     `#herbalifemalaysia #coachherbalifemalaysia #herbalifebangi #herbalifekajang #beliprodukherbalife`
   - Kemudian tambah 5–7 hashtag ikut topik (cth: #coachhaslina #kuruscantiksihat #wanitasihat
     #laptoplifestyle #bisnesonline #wanitaberkerjaya #peluangbisnes).
   - Jangan guna #surirumah / #surirumahberjaya — sasaran ialah wanita berkerjaya.
   - Post bisnes/income: guna disclaimer **"Income is not typical. Individual results may vary."** — pada slide CTA, pada setiap slide yang sebut income (tambah di `subtitle`/`note`), dan di hujung caption.
   - Sebut nama bisnes sebagai "bisnes Herbalife" (speech-to-text kadang tulis "server live").
   - Dalam Herbalife, "25% / 35% / 42% / 50%" ialah **tahap diskaun**, bukan income — tulis dengan jelas.

## Format JSON

```json
{
  "handle": "@coach_haslina.nasir",
  "theme": "nude",
  "cta": "kurus",
  "slides": [
    { "type": "cover", "kicker": "Khas untuk wanita", "title": "5 Sebab Berat *Susah Turun*", "subtitle": "No. 3 ramai tak perasan…" },
    { "type": "point", "number": 1, "title": "Kurang *tidur*", "body": "Penerangan ringkas…" },
    { "type": "list", "kicker": "Mula hari ini", "title": "Langkah *kecil*", "items": ["Tip 1", "Tip 2", "Tip 3"] },
    { "type": "quote", "text": "Badan awak bukan *musuh*.", "by": "Coach Haslina" },
    { "type": "text", "kicker": "Ingat", "title": "Tajuk", "body": "Perenggan bebas", "center": true },
    { "type": "cta" }
  ]
}
```

| Medan | Nota |
|---|---|
| `handle` | Default `@coach_haslina.nasir` (boleh abaikan). |
| `label` | Teks kecil bawah handle. Default "Coach Haslina". |
| `avatar` | Huruf dalam bulatan avatar. Default "H". |
| `theme` | `blush`, `mauve`, `nude`, `lavender`, `peach`, `sage`, `plum`. |
| `cta` | `kurus` atau `coaching` — teks slide akhir. |
| `cover.image` | Gambar latar penuh untuk cover (path relatif kepada fail JSON). Jika user hantar gambar, salin ke folder JSON dan guna di sini. |
| `cover.imagePosition` | CSS background-position, default `50% 25%` (naikkan/turunkan % kedua supaya muka tak terlindung teks). |
| `cover.compact` | `true` = tajuk lebih kecil & fade lebih rendah, supaya lebih banyak gambar nampak (sesuai untuk gambar pencapaian/testimoni). |
| `cover.textBottom` / `fadeStart` | Naikkan teks (px dari bawah) & mula fade (% dari atas) — cth. tutup paras dada: `textBottom: 215, fadeStart: 44`. |
| `cover.titleSize` / `subSize` | Saiz font tajuk / subtajuk (px) untuk teks lebih besar. |
| `list.numbered` | `false` untuk tanda ✓ ganti nombor. |
| `cta` slide | Boleh override: `variant`, `lead`, `script`, `title`, `sub`, `button` (HTML, guna `<b>`), `note`. |

### Gambar user (penting untuk warna)

- **Sentiasa** tukar gambar ke sRGB dulu: `python3 .claude/skills/carousel-wanita/scripts/to_srgb.py in.jpg out.jpg`.
  Gambar iPhone guna profil Display P3. Jika dipotong/dikaburkan dengan PIL tanpa langkah ini,
  profil hilang dan warna kulit/baju jadi pucat & berubah. Bila save selepas edit, kekalkan `icc_profile`.
- Pastikan **muka berada di atas ~45% slide** (atau guna `compact: true`) supaya lapisan fade krim
  tidak menutup muka. Semak dengan membandingkan warna muka di slide vs gambar asal.
- Kaburkan wajah orang lain jika diminta, dan label penghantaran/alamat/nombor telefon secara automatik.

Format teks: `*italic berwarna*`, `**tebal**`, `\n` untuk baris baru.

### CTA preset

| `cta` | Slide akhir |
|---|---|
| `kurus` | *Jom sertai* — **Program Kurus Cantik Sihat** bersama Coach Haslina — butang **DM / Komen CANTIK** |
| `coaching` | *Jom sertai* — **Program Coaching Online** bersama Coach Haslina — butang **DM CANTIK** |

### Tema

| Tema | Mood | Sesuai untuk |
|---|---|---|
| `blush` | Pink lembut | Hanya jika diminta |
| `mauve` | Ungu-pink dusty | Hormon, haid, emosi |
| `nude` | Krim & coklat (**DEFAULT / tetap**) | Semua post Coach Haslina |
| `lavender` | Lavender | Stres, tidur, kesihatan mental |
| `peach` | Peach ceria | Motivasi, kejayaan klien, energy |
| `sage` | Hijau sage | Pemakanan, natural, detox |
| `plum` | Plum gelap mewah | Topik serius, quote kuat, kontras |

Untuk siri post yang konsisten, kekalkan tema sama sepanjang siri.

## Contoh

`examples/contoh-hormon.json` — "5 Sebab Berat Badan Susah Turun Lepas Umur 30".

## Keperluan teknikal

- Node + Playwright (Chromium) — sudah tersedia dalam persekitaran Claude Code.
  Jika tiada: `npm i -g playwright && npx playwright install chromium`.
- Font (Playfair Display, Poppins, Great Vibes) disimpan dalam `assets/fonts/` — tak perlu internet.
