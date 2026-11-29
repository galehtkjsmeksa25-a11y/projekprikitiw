import json
import os
from datetime import datetime

import flet as ft

# Di Android, folder ini adalah penyimpanan permanen aplikasi.
# Di Windows/Linux/Mac, dipakai folder file ini (sama seperti versi lama).
FOLDER = os.getenv("FLET_APP_STORAGE_DATA") or os.path.dirname(os.path.abspath(__file__))
os.makedirs(FOLDER, exist_ok=True)

FILE = os.path.join(FOLDER, "stok.json")
FILE_JUAL = os.path.join(FOLDER, "penjualan.json")
FILE_KELUAR = os.path.join(FOLDER, "stok_keluar.json")
FILE_KAS = os.path.join(FOLDER, "kas.json")
FILE_SATUAN = os.path.join(FOLDER, "satuan.json")
FILE_SESI = os.path.join(FOLDER, "sesi.json")
BATAS_MENIPIS = 5

BIRU = "#2b4a6f"
MERAH = "#c0392b"
HIJAU = "#1e8449"

stok_toko = [
    ["Indomie Goreng", 3500, 120, 87],
    ["Minyak Goreng", 18000, 24, 19],
    ["Gula", 17000, 30, 30],
    ["Kopi", 1500, 80, 41],
    ["Tepung", 13000, 20, 17],
]


# ---------------------------------------------------------------- data
def baca_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except Exception:
        # file rusak: simpan sebagai cadangan supaya tidak tertimpa
        try:
            os.replace(path, path + ".rusak")
        except OSError:
            pass
        return default


def tulis_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)


def rp(x):
    return "Rp " + format(x, ",").replace(",", ".")


def rp_tanda(x):
    return ("+" if x >= 0 else "-") + rp(abs(x))


def sekarang():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def angka(teks):
    try:
        return int(str(teks).replace(".", "").replace(",", "").strip())
    except ValueError:
        return None


data = baca_json(FILE, None)
if not isinstance(data, list):
    data = [b[:] for b in stok_toko]

log = baca_json(FILE_JUAL, [])
log_keluar = baca_json(FILE_KELUAR, [])

satuan = baca_json(FILE_SATUAN, {})
if not isinstance(satuan, dict):
    satuan = {}

_k = baca_json(FILE_KAS, None)
if isinstance(_k, dict):
    kas = {"saldo": int(_k.get("saldo", 0)), "riwayat": _k.get("riwayat", [])}
else:
    kas = {"saldo": 0, "riwayat": []}

_s = baca_json(FILE_SESI, None)
if isinstance(_s, dict):
    sesi = {"aktif": _s.get("aktif"), "riwayat": _s.get("riwayat", [])}
else:
    sesi = {"aktif": None, "riwayat": []}


def tulis_stok():
    tulis_json(FILE, data)


def tulis_satuan():
    tulis_json(FILE_SATUAN, satuan)


def simpan_kas():
    tulis_json(FILE_KAS, kas)


def simpan_sesi():
    tulis_json(FILE_SESI, sesi)


# ---------------------------------------------------------------- satuan
def info_satuan(nama):
    return satuan.get(nama) or {"s": "pcs", "u": "", "i": 0}


def punya_dus(nama):
    s = info_satuan(nama)
    return bool(s["u"]) and s["i"] > 1


def faktor(nama, unit):
    return info_satuan(nama)["i"] if punya_dus(nama) and unit == info_satuan(nama)["u"] else 1


def fmt_stok(nama, x):
    s = info_satuan(nama)
    if punya_dus(nama) and x >= s["i"]:
        dus, sisa = divmod(x, s["i"])
        return "%d %s" % (dus, s["u"]) + (" %d %s" % (sisa, s["s"]) if sisa else "")
    return "%d %s" % (x, s["s"])


def daftar_stok_rendah():
    habis, dikit = [], []
    for n, h, m, t in data:
        s = m - t
        if s <= 0:
            habis.append(n)
        elif s <= BATAS_MENIPIS:
            dikit.append("%s (sisa %s)" % (n, fmt_stok(n, s)))
    return habis, dikit


def hitung_sesi(mulai, selesai=None):
    def dalam(w):
        return w >= mulai and (selesai is None or w <= selesai)

    jual_ = [x for x in log if dalam(x["waktu"])]
    beli = -sum(x["jumlah"] for x in kas["riwayat"]
                if dalam(x["waktu"]) and x["ket"].startswith("Beli stok"))
    per = {}
    for x in jual_:
        per[x["barang"]] = per.get(x["barang"], 0) + x["jumlah"]
    terlaris = max(per.items(), key=lambda kv: kv[1]) if per else None
    return {"transaksi": len(jual_), "item": sum(x["jumlah"] for x in jual_),
            "omzet": sum(x["total"] for x in jual_), "pembelian": beli,
            "keluar": sum(x["jumlah"] for x in log_keluar if dalam(x["waktu"])),
            "terlaris": terlaris}


def lama_sesi(mulai, selesai):
    d = datetime.strptime(selesai, "%Y-%m-%d %H:%M:%S") - datetime.strptime(mulai, "%Y-%m-%d %H:%M:%S")
    menit = int(d.total_seconds() // 60)
    return "%d jam %d menit" % (menit // 60, menit % 60) if menit >= 60 else "%d menit" % menit


def validasi_satuan(kecil, besar, banyak):
    if besar and (banyak < 2 or besar.lower() == kecil.lower()):
        return "Satuan besar harus berbeda dari satuan terkecil dan isinya minimal 2."
    return None


# ---------------------------------------------------------------- tampilan
def main(page: ft.Page):
    page.title = "Stok Barang Toko"
    page.bgcolor = "#e8e8e8"
    page.padding = 0
    page.theme_mode = ft.ThemeMode.LIGHT

    # ---------- dialog bantu ----------
    def pesan(judul, teks, lanjut=None):
        def ok(e):
            page.close(dlg)
            if lanjut:
                lanjut()

        dlg = ft.AlertDialog(
            modal=True, title=ft.Text(judul),
            content=ft.Container(ft.Column([ft.Text(teks)], tight=True, scroll=ft.ScrollMode.AUTO), width=320),
            actions=[ft.TextButton("OK", on_click=ok)])
        page.open(dlg)

    def konfirmasi(judul, teks, ya, label="Ya"):
        def lanjut(e):
            page.close(dlg)
            ya()

        dlg = ft.AlertDialog(
            modal=True, title=ft.Text(judul), content=ft.Text(teks),
            actions=[ft.TextButton("Batal", on_click=lambda e: page.close(dlg)),
                     ft.ElevatedButton(label, on_click=lanjut)])
        page.open(dlg)

    def form(judul, kolom, tombol, ok, info="", batal=None):
        # kolom = [(label, nilai_awal, pilihan_atau_None, angka?)]
        # ok(list_isian) mengembalikan teks galat (dialog tetap terbuka) atau None (berhasil)
        kotak = []
        for label, awal, pilihan, *sisa in kolom:
            if pilihan:
                w = ft.Dropdown(label=label, value=awal, width=300,
                                options=[ft.dropdown.Option(p) for p in pilihan])
            else:
                w = ft.TextField(
                    label=label, value=awal, width=300,
                    keyboard_type=ft.KeyboardType.NUMBER if (sisa and sisa[0]) else ft.KeyboardType.TEXT)
            kotak.append(w)
        galat = ft.Text("", color=MERAH, size=12, width=300)

        def kirim(e):
            g = ok([(w.value or "") for w in kotak])
            if g:
                galat.value = g
                galat.update()
            else:
                page.close(dlg)

        def tidak(e):
            page.close(dlg)
            if batal:
                batal()

        isi_dlg = ([ft.Text(info, size=13, width=300)] if info else []) + kotak + [galat]
        dlg = ft.AlertDialog(
            modal=True, title=ft.Text(judul),
            content=ft.Container(ft.Column(isi_dlg, tight=True, scroll=ft.ScrollMode.AUTO), width=320),
            actions=[ft.TextButton("Batal", on_click=tidak), ft.ElevatedButton(tombol, on_click=kirim)])
        page.open(dlg)

    # ---------- komponen utama ----------
    info_atas = ft.Text("", color="white", size=12)
    lbl_kas = ft.Text("", color="#1e5631", size=16, weight=ft.FontWeight.BOLD)
    lbl_sesi = ft.Text("", size=13, weight=ft.FontWeight.BOLD)
    lbl_notif = ft.Text("", color="white", size=13, weight=ft.FontWeight.BOLD)
    notif = ft.Container(content=lbl_notif, padding=8, border_radius=6, visible=False,
                         on_click=lambda e: tampil_peringatan())
    cari = ft.TextField(hint_text="Cari barang...", dense=True, expand=True, prefix_icon=ft.Icons.SEARCH,
                        on_change=lambda e: isi())
    lbl_hasil = ft.Text("", size=12, color="#555555")
    daftar = ft.ListView(expand=True, spacing=6)
    btn_sesi = ft.ElevatedButton("Mulai Jualan", on_click=lambda e: tombol_sesi())

    # ---------- kas ----------
    def ubah_kas(jumlah, ket):
        kas["saldo"] += jumlah
        kas["riwayat"].append({"waktu": sekarang(), "ket": ket, "jumlah": jumlah, "saldo": kas["saldo"]})
        simpan_kas()

    def tambah_kas():
        def ok(v):
            n = angka(v[0])
            if not n or n < 1:
                return "Isi jumlah uang (angka lebih dari 0)."
            ubah_kas(n, "Tambah uang")
            isi()

        form("Tambah uang", [("Jumlah uang (Rp)", "", None, True)], "Tambah", ok)

    def atur_kas():
        def ok(v):
            s = angka(v[0])
            if s is None or s < 0:
                return "Isi saldo dengan angka."
            if s != kas["saldo"]:
                ubah_kas(s - kas["saldo"], "Atur saldo")
            isi()

        form("Atur saldo", [("Uang dimiliki sekarang (Rp)", str(kas["saldo"]), None, True)], "Simpan", ok)

    # ---------- peringatan stok ----------
    def peringatan_stok(i):
        b = data[i]
        s = b[2] - b[3]
        if s <= 0:
            pesan("Stok HABIS", "%s sudah HABIS!" % b[0])
        elif s <= BATAS_MENIPIS:
            pesan("Stok menipis", "%s hampir habis, sisa %s." % (b[0], fmt_stok(b[0], s)))

    def tampil_peringatan():
        habis, dikit = daftar_stok_rendah()
        if not habis and not dikit:
            pesan("Stok", "Semua stok masih aman.")
            return
        teks = []
        if habis:
            teks.append("HABIS:\n- " + "\n- ".join(habis))
        if dikit:
            teks.append("HAMPIR HABIS:\n- " + "\n- ".join(dikit))
        pesan("Peringatan stok", "\n\n".join(teks))

    def cek_awal():
        habis, dikit = daftar_stok_rendah()
        if habis or dikit:
            tampil_peringatan()

    # ---------- penjualan ----------
    def catat_jual(i, n, ket):
        nama, harga = data[i][0], data[i][1]
        log.append({"waktu": sekarang(), "barang": nama, "jumlah": n, "harga": harga, "total": n * harga})
        tulis_json(FILE_JUAL, log)
        ubah_kas(n * harga, "Jual %s %s" % (nama, ket))

    def form_jual(i):
        nama = data[i][0]
        stok = data[i][2] - data[i][3]
        dus = punya_dus(nama)
        kolom = [("Jumlah terjual", "1", None, True)]
        if dus:
            s = info_satuan(nama)
            kolom.append(("Satuan", s["s"], [s["s"], s["u"]]))

        def ok(v):
            q = angka(v[0])
            if not q or q < 1:
                return "Jumlah harus berupa angka lebih dari 0."
            unit = v[1] if dus else None
            n = q * (faktor(nama, unit) if dus else 1)
            if n > stok:
                return "Stok tinggal %s." % fmt_stok(nama, stok)
            data[i][3] += n
            tulis_stok()
            catat_jual(i, n, "x%d %s" % (q, unit) if dus else "x%d" % n)
            isi()
            peringatan_stok(i)

        form("Jual", kolom, "Jual", ok, info="%s - sisa %s" % (nama, fmt_stok(nama, stok)))

    def jual(i):
        if not sesi["aktif"]:
            def mulai_lalu_jual():
                mulai_sesi()
                form_jual(i)

            konfirmasi("Belum mulai jualan", "Jualan belum dimulai. Mulai jualan sekarang?", mulai_lalu_jual)
            return
        form_jual(i)

    # ---------- stok masuk ----------
    def stok_masuk(i):
        nama = data[i][0]
        s = info_satuan(nama)
        dus = punya_dus(nama)
        kolom = [("Jumlah yang datang", "1", None, True)]
        if dus:
            kolom.append(("Satuan", s["u"], [s["u"], s["s"]]))
            kolom.append(("Harga beli per satuan di atas (Rp)", "", None, True))
        else:
            kolom.append(("Harga beli per %s (Rp)" % s["s"], "", None, True))

        def ok(v):
            q, harga = angka(v[0]), angka(v[-1])
            if not q or q < 1 or harga is None:
                return "Jumlah dan harga beli harus berupa angka."
            total = q * harga
            if total > kas["saldo"]:
                return "Uang tidak cukup. Uang dimiliki %s, butuh %s." % (rp(kas["saldo"]), rp(total))
            unit = v[1] if dus else s["s"]
            data[i][2] += q * (faktor(nama, unit) if dus else 1)
            tulis_stok()
            if dus:
                ubah_kas(-total, "Beli stok %s x%d %s @ %s" % (nama, q, unit, rp(harga)))
            else:
                ubah_kas(-total, "Beli stok %s x%d @ %s" % (nama, q, rp(harga)))
            isi()

        form("Stok masuk", kolom, "Tambah", ok, info=nama)

    # ---------- stok keluar ----------
    def stok_keluar(i):
        b = data[i]
        nama = b[0]
        sisa = b[2] - b[3]
        if sisa <= 0:
            pesan("Gagal", "Stok %s sudah habis." % nama)
            return
        dus = punya_dus(nama)
        kolom = [("Jumlah yang keluar", "1", None, True)]
        if dus:
            s = info_satuan(nama)
            kolom.append(("Satuan", s["s"], [s["s"], s["u"]]))
        kolom.append(("Alasan (rusak, kadaluarsa, dipakai sendiri, dll)", "Rusak", None))

        def ok(v):
            q = angka(v[0])
            if not q or q < 1:
                return "Jumlah harus berupa angka lebih dari 0."
            n = q * (faktor(nama, v[1]) if dus else 1)
            if n > sisa:
                return "Stok tinggal %s." % fmt_stok(nama, sisa)
            b[2] -= n  # sisa berkurang, tapi tidak dihitung sebagai penjualan
            log_keluar.append({"waktu": sekarang(), "barang": nama, "jumlah": n,
                               "alasan": v[-1].strip() or "-"})
            tulis_stok()
            tulis_json(FILE_KELUAR, log_keluar)
            isi()
            peringatan_stok(i)

        form("Stok keluar", kolom, "Keluarkan", ok, info="%s - sisa %s" % (nama, fmt_stok(nama, sisa)))

    # ---------- barang baru ----------
    def barang_baru():
        kolom = [("Nama barang", "", None),
                 ("Harga jual (Rp)", "", None, True),
                 ("Stok awal", "0", None, True),
                 ("Harga beli per satuan terkecil (Rp)", "", None, True),
                 ("Satuan terkecil (pcs, botol, kg, dll)", "pcs", None),
                 ("Satuan besar, kosongkan jika tidak ada (dus, karung)", "", None),
                 ("Isi per satuan besar", "", None, True)]

        def ok(v):
            nama = v[0].strip()
            if not nama:
                return "Nama barang harus diisi."
            harga, stok = angka(v[1]), angka(v[2])
            if harga is None or harga < 0 or stok is None or stok < 0:
                return "Harga jual dan stok awal harus berupa angka."
            kecil, besar, banyak = v[4].strip() or "pcs", v[5].strip(), angka(v[6]) or 0
            g = validasi_satuan(kecil, besar, banyak)
            if g:
                return g
            if stok > 0:
                hb = angka(v[3])
                if hb is None or hb < 0:
                    return "Isi harga beli, karena stok awal memakai uang."
                if stok * hb > kas["saldo"]:
                    return "Uang tidak cukup. Uang dimiliki %s, butuh %s." % (rp(kas["saldo"]), rp(stok * hb))
            data.append([nama, harga, stok, 0])
            tulis_stok()
            if stok > 0:
                ubah_kas(-stok * hb, "Beli stok awal %s x%d @ %s" % (nama, stok, rp(hb)))
            satuan[nama] = {"s": kecil, "u": besar, "i": banyak if besar else 0}
            tulis_satuan()
            isi()

        form("Barang baru", kolom, "Simpan", ok)

    # ---------- atur satuan ----------
    def atur_satuan(i):
        nama = data[i][0]
        s = info_satuan(nama)

        def ok(v):
            kecil, besar, banyak = v[0].strip() or "pcs", v[1].strip(), angka(v[2]) or 0
            g = validasi_satuan(kecil, besar, banyak)
            if g:
                return g
            satuan[nama] = {"s": kecil, "u": besar, "i": banyak if besar else 0}
            tulis_satuan()
            isi()

        form("Atur satuan", [("Satuan terkecil (pcs, botol, kg, dll)", s["s"], None),
                             ("Satuan besar, kosongkan jika tidak ada (dus, karung)", s["u"], None),
                             ("Isi per satuan besar", str(s["i"]) if s["i"] else "", None, True)],
             "Simpan", ok, info=nama)

    # ---------- hapus ----------
    def hapus(i):
        nama = data[i][0]

        def ya():
            data.pop(i)
            tulis_stok()
            if nama in satuan:
                del satuan[nama]
                tulis_satuan()
            isi()

        konfirmasi("Hapus", "Hapus %s?" % nama, ya, label="Hapus")

    # ---------- sesi jualan ----------
    def mulai_sesi():
        sesi["aktif"] = {"mulai": sekarang(), "kas_awal": kas["saldo"]}
        simpan_sesi()
        isi()

    def mulai_jualan():
        if sesi["aktif"]:
            pesan("Jualan", "Jualan sudah dimulai sejak %s." % sesi["aktif"]["mulai"])
            return
        konfirmasi("Mulai jualan", "Mulai jualan sekarang?\nUang awal: %s" % rp(kas["saldo"]), mulai_sesi)

    def selesai_jualan():
        a = sesi["aktif"]

        def ya():
            akhir = sekarang()
            r = hitung_sesi(a["mulai"], akhir)
            r.update({"mulai": a["mulai"], "selesai": akhir, "kas_awal": a["kas_awal"], "kas_akhir": kas["saldo"]})
            sesi["riwayat"].append(r)
            sesi["aktif"] = None
            simpan_sesi()
            isi()
            teks = ("Jualan: %s s/d %s (%s)\n\nTransaksi: %d\nItem terjual: %d\nOmzet: %s\nPembelian stok: %s\n"
                    "Item keluar: %d\n\nUang awal: %s\nUang akhir: %s\nSelisih: %s"
                    % (a["mulai"][11:16], akhir[11:16], lama_sesi(a["mulai"], akhir), r["transaksi"], r["item"],
                       rp(r["omzet"]), rp(r["pembelian"]), r["keluar"], rp(r["kas_awal"]), rp(r["kas_akhir"]),
                       rp_tanda(r["kas_akhir"] - r["kas_awal"])))
            if r["terlaris"]:
                teks += "\n\nTerlaris: %s (%s)" % (r["terlaris"][0], fmt_stok(r["terlaris"][0], r["terlaris"][1]))
            habis, dikit = daftar_stok_rendah()
            if habis or dikit:
                teks += "\n\nPerlu restok: %s" % ", ".join(habis + dikit)
            pesan("Rekap jualan", teks)

        konfirmasi("Selesai jualan", "Akhiri jualan sekarang dan tutup rekap?", ya)

    def tombol_sesi():
        if sesi["aktif"]:
            selesai_jualan()
        else:
            mulai_jualan()

    # ---------- menu per barang ----------
    def menu_barang(i):
        def aksi(fn):
            def h(e):
                page.close(sheet)
                fn(i)
            return h

        def item(ikon, teks, fn):
            return ft.ListTile(leading=ft.Icon(ikon), title=ft.Text(teks), on_click=aksi(fn))

        sheet = ft.BottomSheet(ft.Container(padding=10, content=ft.Column([
            ft.Text(data[i][0], size=16, weight=ft.FontWeight.BOLD),
            item(ft.Icons.SELL, "Jual", jual),
            item(ft.Icons.MOVE_TO_INBOX, "Stok Masuk", stok_masuk),
            item(ft.Icons.REMOVE_CIRCLE_OUTLINE, "Stok Keluar", stok_keluar),
            item(ft.Icons.STRAIGHTEN, "Atur Satuan", atur_satuan),
            item(ft.Icons.DELETE_OUTLINE, "Hapus", hapus),
        ], tight=True)))
        page.open(sheet)

    # ---------- isi ulang tampilan ----------
    def isi():
        kata = (cari.value or "").strip().lower()
        daftar.controls.clear()
        habis_n = 0
        for i, (n, h, m, t) in enumerate(data):
            s = m - t
            warna, ket = "white", "ada"
            if s <= 0:
                warna, ket = "#f6c9c9", "HABIS"
                habis_n += 1
            elif s <= BATAS_MENIPIS:
                warna, ket = "#fbeab8", "hampir habis"
            if kata and kata not in n.lower():
                continue
            judul = n
            if punya_dus(n):
                u = info_satuan(n)
                judul = "%s  (1 %s = %d %s)" % (n, u["u"], u["i"], u["s"])
            daftar.controls.append(ft.Container(
                bgcolor=warna, border_radius=8, padding=10, ink=True,
                on_click=lambda e, i=i: menu_barang(i),
                content=ft.Row([
                    ft.Column([ft.Text(judul, size=15, weight=ft.FontWeight.BOLD),
                               ft.Text("%s/satuan  |  masuk %d  |  terjual %d" % (rp(h), m, t),
                                       size=12, color="#555555")], expand=True, spacing=2),
                    ft.Column([ft.Text(fmt_stok(n, s), weight=ft.FontWeight.BOLD),
                               ft.Text(ket, size=12)],
                              horizontal_alignment=ft.CrossAxisAlignment.END, spacing=2),
                ])))
        lbl_hasil.value = ("%d barang ditemukan" % len(daftar.controls)) if kata else ""
        uang = sum(b[1] * b[3] for b in data)
        info_atas.value = "%d barang | %d habis | terjual %s" % (len(data), habis_n, rp(uang))
        lbl_kas.value = "Uang dimiliki: " + rp(kas["saldo"])

        habis, dikit = daftar_stok_rendah()
        bagian = []
        if habis:
            bagian.append("%d barang HABIS" % len(habis))
        if dikit:
            bagian.append("%d barang hampir habis" % len(dikit))
        notif.visible = bool(bagian)
        if bagian:
            lbl_notif.value = "PERHATIAN: " + ", ".join(bagian) + "  (ketuk untuk detail)"
            notif.bgcolor = MERAH if habis else "#d68910"

        if sesi["aktif"]:
            lbl_sesi.value = "BUKA sejak " + sesi["aktif"]["mulai"][11:16]
            lbl_sesi.color = "#1e5631"
            btn_sesi.text, btn_sesi.bgcolor, btn_sesi.color = "Selesai Jualan", MERAH, "white"
        else:
            lbl_sesi.value = "TUTUP"
            lbl_sesi.color = MERAH
            btn_sesi.text, btn_sesi.bgcolor, btn_sesi.color = "Mulai Jualan", HIJAU, "white"
        page.update()

    # ---------- laporan ----------
    def buka_laporan():
        periode = ft.Dropdown(value="Hari ini", width=160, label="Periode",
                              options=[ft.dropdown.Option("Hari ini"), ft.dropdown.Option("Semua")],
                              on_change=lambda e: refresh())
        ringkas = ft.Text("", size=13, weight=ft.FontWeight.BOLD)
        judul_tab = ["Per Barang", "Penjualan", "Stok Keluar", "Uang", "Sesi"]
        lv = [ft.ListView(expand=True, spacing=0) for _ in judul_tab]
        tabs = ft.Tabs(selected_index=0, scrollable=True, expand=True,
                       tabs=[ft.Tab(text=t, content=lv[k]) for k, t in enumerate(judul_tab)])

        def baris(judul, sub, kanan, warna=None):
            return ft.ListTile(dense=True, title=ft.Text(judul), subtitle=ft.Text(sub, size=12),
                               trailing=ft.Text(kanan, weight=ft.FontWeight.BOLD, color=warna))

        def refresh():
            hari = datetime.now().strftime("%Y-%m-%d")
            semua = periode.value == "Semua"
            rows = [x for x in log if semua or x["waktu"].startswith(hari)]
            keluar = [x for x in log_keluar if semua or x["waktu"].startswith(hari)]
            uang = [x for x in kas["riwayat"] if semua or x["waktu"].startswith(hari)]
            ses = [x for x in sesi["riwayat"] if semua or x["mulai"].startswith(hari)]

            per = {}
            for x in rows:
                p = per.setdefault(x["barang"], [0, 0])
                p[0] += x["jumlah"]
                p[1] += x["total"]
            isi_tab = [
                [baris(n, "Terjual " + fmt_stok(n, j), rp(u))
                 for n, (j, u) in sorted(per.items(), key=lambda kv: -kv[1][1])],
                [baris("%s x%d" % (x["barang"], x["jumlah"]), "%s | %s" % (x["waktu"], rp(x["harga"])),
                       rp(x["total"])) for x in reversed(rows)],
                [baris("%s - %s" % (x["barang"], fmt_stok(x["barang"], x["jumlah"])),
                       "%s | %s" % (x["waktu"], x["alasan"]), "") for x in reversed(keluar)],
                [baris(x["ket"], "%s | saldo %s" % (x["waktu"], rp(x["saldo"])), rp_tanda(x["jumlah"]),
                       HIJAU if x["jumlah"] >= 0 else MERAH) for x in reversed(uang)],
                [baris("%s - %s" % (x["mulai"][:16], x["selesai"][:16]),
                       "%d transaksi | uang %s > %s" % (x["transaksi"], rp(x["kas_awal"]), rp(x["kas_akhir"])),
                       rp(x["omzet"])) for x in reversed(ses)],
            ]
            for k in range(len(lv)):
                lv[k].controls = isi_tab[k] or [ft.Container(ft.Text("Belum ada data", color="#777777"),
                                                              padding=16)]
            ringkas.value = "%d transaksi | %d item terjual | Omzet %s | %d item keluar" % (
                len(rows), sum(x["jumlah"] for x in rows), rp(sum(x["total"] for x in rows)),
                sum(x["jumlah"] for x in keluar))
            page.update()

        view = ft.View(
            "/laporan",
            appbar=ft.AppBar(title=ft.Text("Hasil Penjualan"), bgcolor=BIRU, color="white",
                             leading=ft.IconButton(ft.Icons.ARROW_BACK, icon_color="white",
                                                   on_click=lambda e: kembali())),
            controls=[ft.SafeArea(ft.Container(ft.Column([periode, ringkas, tabs], expand=True),
                                               padding=10, expand=True), expand=True)],
            bgcolor="#e8e8e8", padding=0)
        page.views.append(view)
        page.update()
        refresh()

    def kembali():
        if len(page.views) > 1:
            page.views.pop()
            page.update()

    page.on_view_pop = lambda e: kembali()

    # ---------- susun layar utama ----------
    page.appbar = ft.AppBar(title=ft.Text("STOK BARANG TOKO", weight=ft.FontWeight.BOLD),
                            bgcolor=BIRU, color="white", center_title=False,
                            actions=[ft.Container(info_atas, padding=ft.padding.only(right=12))])

    kas_panel = ft.Container(bgcolor="#dfe8f1", border_radius=8, padding=10, content=ft.Column([
        ft.Row([lbl_kas, lbl_sesi], wrap=True, spacing=16, run_spacing=2),
        ft.Row([ft.OutlinedButton("Tambah Uang", on_click=lambda e: tambah_kas()),
                ft.OutlinedButton("Atur Saldo", on_click=lambda e: atur_kas())], wrap=True, spacing=8),
    ], spacing=6))

    bawah = ft.Row([
        ft.ElevatedButton("Barang Baru", icon=ft.Icons.ADD, on_click=lambda e: barang_baru()),
        btn_sesi,
        ft.ElevatedButton("Hasil Penjualan", icon=ft.Icons.BAR_CHART, bgcolor=BIRU, color="white",
                          on_click=lambda e: buka_laporan()),
    ], wrap=True, spacing=8, run_spacing=6)

    page.add(ft.SafeArea(ft.Container(padding=10, expand=True, content=ft.Column([
        kas_panel,
        notif,
        ft.Row([cari, lbl_hasil]),
        ft.Text("Ketuk barang untuk Jual, Stok Masuk, Stok Keluar, Satuan, atau Hapus.",
                size=11, color="#666666"),
        daftar,
        bawah,
    ], expand=True, spacing=8)), expand=True))

    isi()

    # tanya saldo awal (sekali, kalau belum pernah) lalu cek stok
    if not os.path.exists(FILE_KAS):
        def ok(v):
            s = angka(v[0])
            if s is None or s < 0:
                return "Isi dengan angka."
            kas["saldo"] = s
            kas["riwayat"].append({"waktu": sekarang(), "ket": "Saldo awal", "jumlah": s, "saldo": s})
            simpan_kas()
            isi()
            cek_awal()

        form("Uang dimiliki", [("Uang yang kamu miliki saat ini (Rp)", "", None, True)], "Simpan", ok,
             batal=cek_awal)
    else:
        cek_awal()


if __name__ == "__main__":
    ft.app(main)