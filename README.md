# Stok Barang Toko

**Judul projek:** Aplikasi Stok dan Penjualan Toko  
**Pembuat:** galeh kya caka tiarsa · Absen 14 · Kelas XI TKJ 1 · SMKN 1 Kediri  
**Mata pelajaran:** Pemrograman Python (pilihan) · Tahun pelajaran 2026/2027

## Deskripsi singkat

Aplikasi pencatat stok, penjualan, dan uang toko yang ditulis dengan Python dan Flet. Dibuat supaya penjual kecil bisa bekerja lebih praktis dan tidak lagi mencatat secara manual di buku. Bisa dijalankan di Android (APK), komputer (Windows, macOS, Linux), dan web dari satu kode yang sama.

## Fitur utama

1. **Stok barang** — tambah barang baru, stok masuk, dan stok keluar (rusak, kedaluwarsa, dipakai sendiri).
2. **Penjualan** — ketuk barang lalu jual; stok berkurang dan uang kas bertambah otomatis.
3. **Satuan per barang** — stok dalam pcs atau dus, isi per dus bisa berbeda tiap barang (misalnya 1 dus = 40 pcs). Tampilan stok otomatis seperti "2 dus 5 pcs".
4. **Peringatan stok dan uang** — notifikasi saat stok menipis (sisa 5 atau kurang) atau habis; saldo kas berkurang saat belanja stok dan ditolak jika uang tidak cukup.
5. **Mulai/Selesai Jualan dan laporan** — mencatat jam buka, kas awal, lalu rekap saat toko tutup; tab laporan Per Barang, Penjualan, Stok Keluar, Uang, dan Sesi.

Fitur tambahan: data disimpan di file JSON, dan jika file rusak aplikasi tidak crash serta file lama diganti nama `.rusak`.

## Cara menjalankan

```bash
git clone https://github.com/galehtkjsmeksa25-a11y/projekprikitiw.git
cd projekprikitiw
pip install "flet>=0.25"
python main.py
```

Kode ini memakai API Flet yang lebih baru (`ft.Icons`, `page.open()`, `page.close()`), jadi pasang Flet versi 0.25 atau lebih baru.

Versi web di browser:

```bash
flet run --web main.py
```

Membuat APK Android: perlu Flutter SDK dan Android SDK terpasang, lalu `flet build apk` (hasil di `build/apk`).  
Membuat `.exe` Windows: `pip install pyinstaller` lalu `pyinstaller --onefile --windowed main.py`.

Saat pertama kali dibuka, aplikasi meminta **uang dimiliki (saldo awal)**. Data tersimpan di folder yang sama dengan program, atau di `FLET_APP_STORAGE_DATA` saat di Android.

## Struktur repository

| File | Isi |
|---|---|
| `main.py` | Seluruh program: logika, validasi, dan tampilan Flet |
| `README.md` | Judul, deskripsi, fitur, cara menjalankan, pembuat |
| `AI_LOG.md` | Catatan jujur penggunaan AI selama pembuatan projek |
| `docs/ALUR_PROGRAM.md` | Flowchart (Mermaid) dan pseudocode beserta penjelasannya |
| `docs/flowchart.svg`, `docs/flowchart.html`, `docs/flowchart-preview.jpg` | Versi flowchart siap dibuka/ditunjukkan di video (tanpa perlu Mermaid) |
| `docs/PANDUAN_VIDEO.md` | Catatan poin untuk 11 bagian video presentasi |
| `docs/CEKLIST_PENGUMPULAN.md` | Daftar periksa sebelum mengumpulkan |
| `docs/utama.png`, `docs/laporan.png` | Screenshot tampilan program (akan ditambahkan) |

Fungsi penting di `main.py`: `baca_json`/`tulis_json` (baris 34–51), `rp`/`rp_tanda` (54–59), `angka` (66–70), `faktor`/`fmt_stok` (123–132), `daftar_stok_rendah` (135–143), `hitung_sesi` (146–160), `ubah_kas` (255–258), dan `main(page)` (176–718).

## File data yang dibuat saat program dipakai

| File | Isi |
|---|---|
| `stok.json` | Daftar barang: `[nama, harga_jual, masuk, terjual]` |
| `satuan.json` | Satuan tiap barang, misalnya `{"s": "pcs", "u": "dus", "i": 40}` |
| `kas.json` | Saldo uang dan riwayatnya |
| `penjualan.json` | Riwayat penjualan |
| `stok_keluar.json` | Riwayat stok keluar |
| `sesi.json` | Sesi Mulai dan Selesai Jualan |

Stok selalu disimpan dalam satuan terkecil, dan sisa dihitung `masuk - terjual`. File-file ini adalah data hasil pemakaian, bukan source code, jadi tidak disimpan di repository.

## Rencana pengembangan

- [ ] Laporan laba dari harga beli dan harga jual
- [ ] Ekspor ke Excel
- [ ] Scan barcode
- [ ] Sinkron data antar perangkat

## Lisensi

Belum ditentukan.
