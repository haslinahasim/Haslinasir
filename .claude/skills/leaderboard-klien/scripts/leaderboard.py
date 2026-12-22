#!/usr/bin/env python3
"""Rekod berat klien, kira ranking dan lukis poster leaderboard."""
import argparse
import difflib
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill

HARI = [1, 5, 10, 15, 20, 25, 30]
BARIS_TAJUK = 3
FONTS = Path(__file__).resolve().parent.parent / "assets" / "fonts"
KRIM, KAD, COKLAT, GELAP, EMAS, LEMBUT = (
    "#F7F0E6", "#FFFDF9", "#8B5E3C", "#3E2A1C", "#C99A4B", "#E9DCCB")


def henti(mesej):
    sys.exit(f"RALAT: {mesej}")


def kunci(nama):
    return " ".join(str(nama).split()).casefold()


def buka(fail):
    if not Path(fail).exists():
        henti(f"Fail {fail} tiada.")
    return load_workbook(fail)


def sheet_kitaran(wb, no=None):
    semua = [int(m[1]) for n in wb.sheetnames if (m := re.fullmatch(r"Kitaran (\d+)", n))]
    if not semua:
        henti("Tiada sheet 'Kitaran' dalam fail ini.")
    no = no or max(semua)
    if no not in semua:
        henti(f"Kitaran {no} tiada.")
    return wb[f"Kitaran {no}"], no


def cipta_sheet(wb, no, tarikh):
    ws = wb.create_sheet(f"Kitaran {no}")
    ws["A1"], ws["B1"] = "Tarikh Hari 1", tarikh
    ws["B1"].number_format = "dd/mm/yyyy"
    ws["A2"] = "Tarikh timbang"
    for i, h in enumerate(HARI):
        c = ws.cell(2, i + 2, tarikh + timedelta(days=h - 1))
        c.number_format = "dd/mm/yyyy"
    for i, t in enumerate(["Nama"] + [f"Hari {h}" for h in HARI], 1):
        c = ws.cell(BARIS_TAJUK, i, t)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=COKLAT[1:])
    ws.column_dimensions["A"].width = 30
    for k in "BCDEFGH":
        ws.column_dimensions[k].width = 13
    ws.freeze_panes = "B4"
    return ws


def nombor(v, di_mana):
    if v is None or str(v).strip() == "":
        return None
    try:
        n = float(re.sub(r"\s*kg$", "", str(v).strip(), flags=re.I).replace(",", "."))
    except ValueError:
        henti(f"{di_mana}: '{v}' bukan nombor.")
    if not 25 <= n <= 350:
        henti(f"{di_mana}: {n} kg di luar julat 25-350 kg. Semak semula.")
    return n


def baca(ws):
    """{kunci: (nama, baris, {hari: berat})}"""
    klien = {}
    for r in range(BARIS_TAJUK + 1, ws.max_row + 1):
        nama = ws.cell(r, 1).value
        if nama is None or not str(nama).strip():
            continue
        nama = " ".join(str(nama).split())
        if kunci(nama) in klien:
            henti(f"Nama '{nama}' ada dua kali dalam {ws.title}. Bezakan, contoh tambah nama bapa.")
        berat = {h: nombor(ws.cell(r, i + 2).value, f"{nama}, Hari {h}") for i, h in enumerate(HARI)}
        klien[kunci(nama)] = (nama, r, berat)
    return klien


def tarikh_mula(ws):
    v = ws["B1"].value
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    henti(f"Tarikh Hari 1 dalam {ws.title} (sel B1) tidak sah.")


def cmd_mula(a):
    if Path(a.fail).exists():
        henti(f"{a.fail} sudah ada. Guna 'kitaran-baru' untuk bulan seterusnya.")
    wb = Workbook()
    wb.remove(wb.active)
    cipta_sheet(wb, 1, a.tarikh)
    Path(a.fail).parent.mkdir(parents=True, exist_ok=True)
    wb.save(a.fail)
    print(f"Siap: {a.fail}, Kitaran 1 bermula {a.tarikh:%d/%m/%Y}")


def cmd_rekod(a):
    wb = buka(a.fail)
    ws, no = sheet_kitaran(wb, a.kitaran)
    klien = baca(ws)
    masuk = {}
    for i, baris in enumerate(Path(a.senarai).read_text(encoding="utf-8-sig").splitlines(), 1):
        if not baris.strip():
            continue
        m = re.fullmatch(r"\s*(?:\d+[.)]\s+)?(.+?)[\s:=,;\t-]+(\d+(?:[.,]\d+)?)\s*(?:kg)?\s*", baris, re.I)
        if not m:
            henti(f"Baris {i} tidak difahami: '{baris}'. Format: Nama 72.4")
        nama = " ".join(m[1].split())
        if kunci(nama) in masuk:
            henti(f"'{nama}' ada dua kali dalam senarai.")
        masuk[kunci(nama)] = (nama, nombor(m[2], nama))
    if not masuk:
        henti("Senarai kosong.")
    asing = [n for k, (n, _) in masuk.items() if k not in klien]
    if asing and a.hari != 1 and not a.tambah:
        semua = {k: v[0] for k, v in klien.items()}
        for n in asing:
            dekat = difflib.get_close_matches(kunci(n), semua, 1, 0.6)
            print(f"Nama tidak dikenali: {n}" + (f" (maksudnya {semua[dekat[0]]}?)" if dekat else ""))
        henti("Tiada apa disimpan. Betulkan nama, atau guna --tambah untuk klien baru.")
    akhir = max([v[1] for v in klien.values()], default=BARIS_TAJUK)
    lajur = HARI.index(a.hari) + 2
    for k, (nama, kg) in masuk.items():
        if k in klien:
            r, lama = klien[k][1], klien[k][2][a.hari]
            if lama is not None and lama != kg:
                print(f"Diganti: {klien[k][0]} Hari {a.hari}, {lama:g} jadi {kg:g} kg")
        else:
            akhir += 1
            r = akhir
            ws.cell(r, 1, nama)
        ws.cell(r, lajur, kg).number_format = "0.0"
    wb.save(a.fail)
    print(f"Disimpan: {len(masuk)} klien, Kitaran {no} Hari {a.hari}")


def kira(klien, hari, ikut):
    """Pulangkan (ranking, teruskan usaha, belum timbang, tiada Hari 1, amaran)."""
    rank, usaha, belum, asas, amaran = [], [], [], [], []
    lepas = HARI[HARI.index(hari) - 1]
    for nama, _, b in klien.values():
        if b[1] is None:
            asas.append(nama)
            continue
        if b[hari] is None:
            belum.append(nama)
            continue
        kg = round(b[1] - b[hari], 2)
        d = {"nama": nama, "mula": b[1], "kini": b[hari], "kg": kg,
             "pct": round(kg / b[1] * 100, 2),
             "baru": None if b[lepas] is None else round(b[lepas] - b[hari], 2)}
        sebelum = [h for h in HARI if h < hari and b[h] is not None][-1]
        ubah = (b[sebelum] - b[hari]) / b[sebelum] * 100
        if abs(ubah) > 5:
            amaran.append(f"{nama}: {b[sebelum]:g} kg (Hari {sebelum}) ke {b[hari]:g} kg (Hari {hari}), "
                          f"{'turun' if ubah > 0 else 'naik'} {abs(ubah):.1f}%")
        (rank if kg > 0 else usaha).append(d)
    # Dua titik perpuluhan, sama seperti di poster: seri hanya jika nilai yang dipapar sama.
    nilai = lambda d: d[ikut]
    rank.sort(key=lambda d: (-nilai(d), kunci(d["nama"])))
    for i, d in enumerate(rank):
        d["no"] = rank[i - 1]["no"] if i and nilai(rank[i - 1]) == nilai(d) else i + 1
    usaha.sort(key=lambda d: kunci(d["nama"]))
    return rank, usaha, belum, asas, amaran


def pendek(nama):
    b = nama.split()
    return nama if len(b) == 1 else f"{b[0]} {b[1][0].upper()}."


class Poster:
    L, T = 1080, 1920

    def __init__(self, tajuk, sub, a):
        from PIL import Image, ImageDraw
        self.img = Image.new("RGB", (self.L, self.T), KRIM)
        self.d = ImageDraw.Draw(self.img)
        self.d.rectangle((0, 0, self.L, 24), fill=COKLAT)
        self.teks(540, 160, "LEADERBOARD", "Poppins-SemiBold", 32, COKLAT, "mm")
        self.teks(540, 245, tajuk, "PlayfairDisplay-Bold", 88, GELAP, "mm", 940)
        self.teks(540, 335, sub, "Poppins-Regular", 34, COKLAT, "mm", 940)
        if a.handle:
            self.teks(540, 1845, a.handle, "Poppins-SemiBold", 30, COKLAT, "mm", 940)
        self.teks(540, 1795, "Keputusan setiap individu berbeza", "Poppins-Regular", 26, COKLAT, "mm")

    def teks(self, x, y, s, font, saiz, warna, anchor="lm", lebar=None):
        from PIL import ImageFont
        f = lambda z: ImageFont.truetype(str(FONTS / f"{font}.ttf"), z)
        minimum = min(saiz, 26)
        while lebar and saiz > minimum and self.d.textlength(s, font=f(saiz)) > lebar:
            saiz -= 1
        if lebar and self.d.textlength(s, font=f(saiz)) > lebar:
            while s and self.d.textlength(s + "…", font=f(saiz)) > lebar:
                s = s[:-1]
            s = s.rstrip() + "…"
        self.d.text((x, y), s, font=f(saiz), fill=warna, anchor=anchor)

    def baris(self, y, tinggi, d, nama, ikut):
        top = d["no"] <= 3
        self.d.rounded_rectangle((70, y, 1010, y + tinggi - 12), 24,
                                 fill=COKLAT if d["no"] == 1 else KAD, outline=EMAS if top else LEMBUT, width=3)
        m = y + (tinggi - 12) / 2
        r = min(34, (tinggi - 24) / 2)
        self.d.ellipse((130 - r, m - r, 130 + r, m + r), fill=EMAS if top else LEMBUT)
        z = min(38, int(tinggi * .36))
        self.teks(130, m, str(d["no"]), "Poppins-SemiBold", min(z, 34), GELAP, "mm")
        putih = d["no"] == 1
        self.teks(190, m, nama, "Poppins-SemiBold", z, "#FFFFFF" if putih else GELAP, "lm", 490)
        kg = f"{d['kg']:.2f}"
        a, b = f"{d['pct']:.2f}%", (kg[:-1] if kg.endswith("0") else kg) + " kg"
        if ikut == "kg":
            a, b = b, a
        self.teks(845, m, a, "Poppins-SemiBold", z + 2, "#FFFFFF" if putih else COKLAT, "rm")
        self.teks(980, m, b, "Poppins-Regular", int(z * .78), LEMBUT if putih else COKLAT, "rm")

    def simpan(self, fail):
        self.img.save(fail)
        print(f"Poster: {fail}")


def lukis(rank, usaha, no, a, tarikh):
    out = Path(a.output)
    out.mkdir(parents=True, exist_ok=True)
    for lama in [out / "top10.png", *out.glob("semua-*.png")]:
        lama.unlink(missing_ok=True)
    papar = lambda d: pendek(d["nama"]) if a.nama_pendek else d["nama"]
    asas = "% turun" if a.ikut == "pct" else "kg turun"
    sub = f"Hari 1 hingga Hari {a.hari}  •  {tarikh:%d/%m/%Y}  •  ikut {asas}"
    top = [d for d in rank if d["no"] <= 10]
    if top:
        p = Poster(f"Top 10 Hari {a.hari}", sub, a)
        tinggi = min(134, 1340 // len(top))
        if tinggi >= 60:
            for i, d in enumerate(top):
                p.baris(400 + i * tinggi, tinggi, d, papar(d), a.ikut)
            p.simpan(out / "top10.png")
        else:
            print("AMARAN: terlalu ramai seri untuk satu poster Top 10. Guna poster 'semua'.")
    else:
        print("Tiada klien yang turun pada hari ini, jadi tiada poster Top 10.")
    item = [("r", d) for d in rank] + ([("t", None)] if usaha else []) + [("u", d) for d in usaha]
    muka, n = [], 18
    while item:
        potong = n
        if len(item) > n and item[n - 1][0] == "t":  # jangan tinggalkan tajuk seorang di hujung muka
            potong = n - 1
        muka.append(item[:potong])
        item = item[potong:]
    for i, isi in enumerate(muka, 1):
        p = Poster("Semua Klien", sub + (f"  •  {i}/{len(muka)}" if len(muka) > 1 else ""), a)
        for j, (jenis, d) in enumerate(isi):
            y = 400 + j * 74
            if jenis == "r":
                p.baris(y, 74, d, papar(d), a.ikut)
            elif jenis == "t":
                p.teks(540, y + 34, "Teruskan usaha!", "PlayfairDisplay-Bold", 40, COKLAT, "mm")
            else:
                p.d.rounded_rectangle((70, y, 1010, y + 62), 24, fill=KAD, outline=LEMBUT, width=3)
                p.teks(540, y + 31, papar(d), "Poppins-SemiBold", 26, GELAP, "mm", 860)
        p.simpan(out / f"semua-{i}.png")


def cmd_result(a):
    wb = buka(a.fail)
    ws, no = sheet_kitaran(wb, a.kitaran)
    klien = baca(ws)
    rank, usaha, belum, asas, amaran = kira(klien, a.hari, a.ikut)
    if not rank and not usaha:
        henti(f"Belum ada berat Hari {a.hari} untuk Kitaran {no}.")
    nama_sheet = f"Result K{no}-H{a.hari}"
    if nama_sheet in wb.sheetnames:
        del wb[nama_sheet]
    rs = wb.create_sheet(nama_sheet)
    lepas = HARI[HARI.index(a.hari) - 1]
    rs.append(["No", "Nama", "Hari 1 (kg)", f"Hari {a.hari} (kg)", "Turun (kg)", "Turun (%)",
               f"Turun sejak Hari {lepas} (kg)", "Status"])
    for d in rank + usaha:
        rs.append([d.get("no"), d["nama"], d["mula"], d["kini"], d["kg"], d["pct"], d["baru"],
                   "Turun" if d["kg"] > 0 else "Kekal" if d["kg"] == 0 else "Naik"])
    for n in belum:
        rs.append([None, n, klien[kunci(n)][2][1]] + [None] * 4 + ["Belum timbang"])
    for n in asas:
        rs.append([None, n] + [None] * 5 + ["Tiada berat Hari 1"])
    for c in rs[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=COKLAT[1:])
    for k, w in zip("ABCDEFGH", (6, 30, 13, 13, 12, 12, 26, 20)):
        rs.column_dimensions[k].width = w
    rs.freeze_panes = "A2"
    wb.save(a.fail)
    mula = tarikh_mula(ws)
    lukis(rank, usaha, no, a, mula + timedelta(days=a.hari - 1))
    print(f"\nKitaran {no} Hari {a.hari}: {len(klien)} klien, {len(rank)} turun, {len(usaha)} belum turun")
    for d in rank[:10]:
        print(f"{d['no']:>3}. {d['nama']}: {d['pct']:.2f}% ({d['kg']:.2f} kg)")
    for tajuk, isi in (("Belum timbang", belum), ("Tiada berat Hari 1", asas),
                       ("AMARAN, sahkan berat ini", amaran)):
        if isi:
            print(f"{tajuk} ({len(isi)}): " + "; ".join(isi))
    if a.hari < 30:
        h = HARI[HARI.index(a.hari) + 1]
        print(f"Timbang seterusnya: Hari {h}, {mula + timedelta(days=h - 1):%d/%m/%Y}")
    else:
        print("Kitaran tamat. Seterusnya: kitaran-baru")


def cmd_baru(a):
    wb = buka(a.fail)
    ws, no = sheet_kitaran(wb)
    klien = baca(ws)
    if not any(b[30] is not None for _, _, b in klien.values()):
        henti(f"Kitaran {no} belum ada berat Hari 30.")
    if a.tarikh <= tarikh_mula(ws):
        henti("Tarikh kitaran baru mesti selepas kitaran lama.")
    baru = cipta_sheet(wb, no + 1, a.tarikh)
    kosong = []
    for i, (nama, _, b) in enumerate(klien.values(), BARIS_TAJUK + 1):
        baru.cell(i, 1, nama)
        if b[30] is None:
            kosong.append(nama)
        else:
            baru.cell(i, 2, b[30]).number_format = "0.0"
    wb.save(a.fail)
    print(f"Kitaran {no + 1} bermula {a.tarikh:%d/%m/%Y} dengan {len(klien)} klien")
    if kosong:
        print("Perlu berat Hari 1 baru: " + "; ".join(kosong))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(required=True)

    def cmd(nama, fn):
        s = sub.add_parser(nama)
        s.add_argument("fail")
        s.set_defaults(fn=fn)
        return s

    for nama, fn in (("mula", cmd_mula), ("kitaran-baru", cmd_baru)):
        cmd(nama, fn).add_argument("--tarikh", type=date.fromisoformat, required=True, help="YYYY-MM-DD")
    s = cmd("rekod", cmd_rekod)
    s.add_argument("--hari", type=int, choices=HARI, required=True)
    s.add_argument("--senarai", required=True)
    s.add_argument("--tambah", action="store_true", help="benarkan nama baru selepas Hari 1")
    s.add_argument("--kitaran", type=int)
    s = cmd("result", cmd_result)
    s.add_argument("--hari", type=int, choices=HARI[1:], required=True)
    s.add_argument("--output", required=True)
    s.add_argument("--ikut", choices=["pct", "kg"], default="pct")
    s.add_argument("--nama-pendek", action="store_true")
    s.add_argument("--handle", default="")
    s.add_argument("--kitaran", type=int)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
