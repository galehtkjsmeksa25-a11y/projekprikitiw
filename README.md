# projekprikitiw
# Stok Barang Toko

Aplikasi pencatat stok, penjualan, dan uang toko yang ditulis dengan Python dan Flet. Dibuat supaya penjual kecil bisa bekerja lebih praktis dan tidak lagi mencatat secara manual di buku.

Bisa dijalankan di Android (APK), komputer (Windows, macOS, Linux), dan web dari satu kode yang sama.

## Fitur

- **Stok barang**: tambah barang baru, stok masuk, dan stok keluar (rusak, kedaluwarsa, dipakai sendiri).
- **Penjualan**: ketuk barang lalu jual, stok berkurang dan uang kas bertambah otomatis.
- **Satuan per barang**: stok dalam pcs atau dus, dan isi per dus bisa berbeda tiap barang (misalnya 1 dus = 40 pcs). Tampilan stok otomatis seperti "2 dus 5 pcs".
- **Peringatan stok**: notifikasi saat stok menipis (sisa 5 atau kurang) atau habis.
- **Uang yang dimiliki**: saldo kas berkurang saat belanja stok. Jika uang tidak cukup, stok tidak bisa ditambah.
- **Mulai dan Selesai Jualan**: mencatat jam buka dan kas awal, lalu menampilkan rekap saat toko tutup.
- **Laporan**: tab Per Barang, Penjualan, Stok Keluar, Uang, dan Sesi.
- **Data aman**: disimpan di file JSON. Jika file rusak, aplikasi tidak crash dan file lama diberi nama `.rusak`.

## Tangkapan layar

<!-- Tambahkan gambar di folder docs/ lalu hapus tanda komentar -->
<!-- ![Halaman utama](docs/utama.png) -->
<!-- ![Laporan](docs/laporan.png) -->

## Teknologi

- Python 3.10 atau lebih baru
- [Flet](https://flet.dev) untuk tampilan lintas platform
- Modul bawaan Python: `json`, `os`, `datetime`
- Penyimpanan berupa file JSON

## Menjalankan dari kode

```bash
git clone https://github.com/<username>/<nama-repo>.git
cd <nama-repo>
pip install flet
python main.py
```

Untuk membuka versi web di browser:

```bash
flet run --web main.py
```

## Membuat APK Android

Mengikuti panduan Flet, perlu Flutter SDK dan Android SDK terpasang. Lalu jalankan:

```bash
flet build apk
```

Hasilnya ada di folder `build/apk`. Lihat [dokumentasi Flet](https://flet.dev/docs/publish) untuk persyaratan terbaru.

## Membuat file .exe (Windows)

```bash
pip install flet pyinstaller
pyinstaller --onefile --windowed main.py
```

Data tetap disimpan di folder yang sama dengan file `.exe`, jadi pindahkan folder itu beserta file `.json` saat berganti komputer.

## File data

| File | Isi |
|---|---|
| `stok.json` | Daftar barang: `[nama, harga_jual, masuk, terjual]` |
| `satuan.json` | Satuan tiap barang, misalnya `{"s": "pcs", "u": "dus", "i": 40}` |
| `kas.json` | Saldo uang dan riwayatnya |
| `penjualan.json` | Riwayat penjualan |
| `stok_keluar.json` | Riwayat stok keluar |
| `sesi.json` | Sesi Mulai dan Selesai Jualan |

Stok selalu disimpan dalam satuan terkecil, dan sisa dihitung `masuk - terjual`. Di Android, lokasi simpan mengikuti `FLET_APP_STORAGE_DATA`.

## Struktur kode

- `baca_json`, `tulis_json`: baca dan tulis data
- `faktor`, `fmt_stok`: konversi dan tampilan dus/pcs
- `daftar_stok_rendah`: mencari barang yang hampir habis
- `ubah_kas`: mengubah saldo dan mencatat riwayat
- `hitung_sesi`: rekap antara Mulai dan Selesai Jualan
- `main(page)`: seluruh tampilan dan aksi

## Rencana pengembangan

- [ ] Laporan laba dari harga beli dan harga jual
- [ ] Ekspor ke Excel
- [ ] Scan barcode
- [ ] Sinkron data antar perangkat

## Lisensi

Tentukan lisensi sesuai kebutuhan, misalnya MIT. Tambahkan file `LICENSE` di repo.

## Penulis

[Nama kamu] · [Kelas / Sekolah]
