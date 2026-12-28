---
name: suara-coach-haslina
description: Masukkan suara klon Coach Haslina (ElevenLabs) ke dalam reel/video TikTok & IG — skrip BM santai, satu klip suara setiap slide, video diselaraskan ikut suara, dan muzik latar bebas lesen. Guna bila coach minta "masukkan suara saya", "audio saya", "voiceover", "suara 11 Lab / ElevenLabs", atau nak tambah muzik latar pada video.
---

# Suara Coach Haslina (ElevenLabs)

Balas coach dalam Bahasa Melayu santai, pendek dan terus.

## 1. Suara & sambungan
- Suara: klon **"Coach Haslina"**, voice_id `GZzlFKmn9zR2G12FObHP` (akaun ElevenLabs coach, pelan Starter). Jangan guna klon "has".
- Cara A — API (paling tepat): host `api.elevenlabs.io`, header `xi-api-key`. Kunci API disimpan sebagai *network secret* environment; hantar header dummy (`xi-api-key: dummy`), proxy gantikan. Kalau environment belum ada kunci, minta dengan `request_credential` (host api.elevenlabs.io, header xi-api-key). JANGAN minta coach tampal kunci dalam chat.
- Cara B — connector ElevenLabs MCP (kalau ada): `creative_generate_speech` dengan voice_id di atas.
- Semak dulu suara wujud: `GET /v1/voices` (cari nama "Coach Haslina").

## 2. Setting yang coach dah luluskan
- **Model: `eleven_turbo_v2_5` dengan `language_code: "ms"`.** Model multilingual_v2 sebut hujung "a" macam bukan Melayu Malaysia — coach tolak.
- Bahagian awal: stability 0.42–0.45, similarity 0.8, style 0.25–0.3.
- Bahagian akhir / CTA (lebih excited): stability 0.35–0.38, style 0.4–0.45.
- Kalau satu ayat bunyi ditarik panjang: stability 0.55, style 0.15, jana 3 kali, ambil yang paling pendek.

## 3. Tulis skrip (PENTING)
- Gaya **santai bersembang**, bukan bahasa baku: haa, okay, tau, kan, je, so, lepas tu, last-last, last sekali.
- Ejaan biasa (kenapa, apa, saya). JANGAN tukar hujung "a" jadi "e" (pehe/kenape) — coach tolak.
- **Jangan letak perkataan berakhir "a" sebelum koma, titik, "?" atau "…"** — suara tarik panjang ("keduaa", "peeha"). Contoh:
  - ✗ "Kedua, …" / "Dua, …" → ✓ "Yang kedua ni, …" / "Lepas tu, …" / "Lagi satu, …" / "Last sekali, …"
  - ✗ "…program saya?" → ✓ "Nak join program saya tak?"
  - ✗ "…lebih lama." → ✓ "…lebih lama tau."
- Jangan habiskan ayat dengan perkataan pendek + "!" (cth "minum air!" jadi "airrrr"). Sambung: "…minum air hari-hari."
- Kamus sebutan (tulis dalam teks AUDIO sahaja; teks slide kekal ejaan biasa):
  - peha → `pehha`
  - Fibre → `Faiber`
- CTA standard: "Nak join program saya tak? DM je atau komen CANTIK. Nanti saya bantu okay!"
- Satu ayat pendek untuk setiap slide (3–6 saat).

## 4. Langkah kerja
1. Siapkan slide PNG 1080×1920 (`slide-00.png`, `slide-01.png`, …) atau klip video.
2. Tulis `audio/lines.json` — senarai ayat, satu untuk setiap slide.
3. Jana suara: `python3 scripts/jana_suara.py audio/lines.json audio/ --excited-from N` (N = indeks slide mula nada excited).
4. Semak sebutan: transkrip dengan faster-whisper (`small`, language `ms`). Whisper selalu tulis "peha" sebagai "paha" — itu normal. Cari perkataan pelik/bercantum dan jana semula ayat itu sahaja.
5. Gabung video ikut masa suara: `python3 scripts/video_ikut_suara.py <folder> <output.mp4>` (slide-NN.png + audio/vNN.mp3, fade 0.5s, masa slide = suara + 1.1s, slide akhir +1.5s, loudnorm -14 LUFS).
6. Muzik latar (pilihan): `bash scripts/tambah_muzik.sh in.mp4 muzik.mp3 out.mp4` — volume rendah, auto-perlahan bila coach bercakap, fade in/out.
7. Hantar video. Tanya coach kalau ada perkataan bunyi pelik — betulkan ayat itu sahaja.

## 5. Muzik latar bebas lesen (Mixkit)
- Lesen Mixkit: percuma untuk video media sosial, tanpa kredit.
- Muat turun terus: `https://assets.mixkit.co/music/<ID>/<ID>.mp3` (laman mixkit.co mungkin disekat; assets.mixkit.co boleh).
- Ceria/rancak (coach suka "fun sikit"): **127** (default), 31.
- Perlahan/tenang: 22, 443.
- Saya tak boleh dengar muzik — hantar preview 20 saat supaya coach pilih.

## 6. Peraturan lain
- Saiz 1080×1920. Teks/CTA mesti dalam zon selamat TikTok (jangan bawah ~1500px, jangan rapat kanan); jangan tutup muka/badan coach.
- Video yang ada screenshot mesej client: jangan push ke GitHub (letak dalam .gitignore).
- Kandungan TikTok: tiada janji "turun X kg", tiada skip makan/diet melampau, tiada body-shaming.
