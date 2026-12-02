# Alur Program — Stok Barang Toko

Dipakai untuk **Bagian 4 (Alur Program)** video. Flowchart ini dibuat sesuai kode `main.py` yang ada di repository, bukan karangan terpisah. Boleh dibuka langsung di GitHub (GitHub merender Mermaid), atau dibuka/difoto dari editor teks.

## Flowchart

Kalau diagram Mermaid di bawah tidak merender di editor kamu (misalnya VS Code tanpa extension Mermaid), buka saja file **`docs/flowchart.svg`** — itu gambar siap pakai dan bisa langsung ditunjukkan di video.

```mermaid
flowchart TD
    A["Mulai: jalankan main.py"] --> B["Import json, os, datetime, flet; tentukan FOLDER"]
    B --> C["Baca file JSON: stok, satuan, kas, sesi, dan log"]
    C --> D{"File JSON rusak?"}
    D -- Ya --> E["Simpan cadangan .rusak; pakai data awal"]
    D -- Tidak --> F["Data siap dipakai"]
    E --> G["Tampilkan antarmuka lewat fungsi isi()"]
    F --> G
    G --> H{"kas.json belum ada?"}
    H -- Ya --> I["Form Uang dimiliki; simpan saldo awal"]
    H -- Tidak --> J["cek_awal: cek stok habis atau menipis"]
    I --> K["PERULANGAN: tunggu aksi pengguna"]
    J --> K
    K --> L{"Aksi apa?"}
    L -->|Ketuk barang| M["Menu: Jual / Stok Masuk / Stok Keluar / Atur Satuan / Hapus"]
    L -->|Mulai / Selesai Jualan| N["Catat sesi lalu hitung rekap"]
    L -->|Hasil Penjualan| O["Tampilkan laporan 5 tab"]
    L -->|Ketik di kolom cari| P["Filter daftar lalu isi() ulang"]
    M --> Q{"Validasi input lolos?"}
    Q -- Tidak --> R["Tampilkan pesan galat; form tetap terbuka"]
    Q -- Ya --> S["Ubah data, tulis JSON, isi() ulang"]
    R --> K
    S --> K
    N --> K
    O --> K
    P --> K
    K -->|Tutup aplikasi| T["Selesai: semua perubahan tersimpan di JSON"]
```

## Pseudocode

```
MULAI
    FOLDER = FLET_APP_STORAGE_DATA atau folder tempat main.py
    buat FOLDER jika belum ada
    baca stok.json, satuan.json, kas.json, sesi.json, penjualan.json
    JIKA ada file rusak: ganti nama jadi .rusak, pakai data awal
    siapkan fungsi-fungsi (baca_json, tulis_json, rp, angka,
        faktor, fmt_stok, daftar_stok_rendah, hitung_sesi, ...)

    FUNGSI main(page):
        atur judul, warna, tema
        buat komponen: daftar barang, panel kas, notifikasi, tombol sesi
        isi()                       // gambar daftar barang ke layar
        JIKA kas.json belum ada:
            minta saldo awal, simpan ke kas.json
        cek_awal()                  // peringatan stok habis/menipis

        SELAMA aplikasi terbuka:
            JIKA pengguna mengetuk barang:
                tampilkan menu aksi
                JIKA "Jual":
                    JIKA sesi belum aktif: tanya mulai sesi dulu
                    minta jumlah (dan satuan jika barang pakai dus)
                    JIKA bukan angka atau < 1: tampilkan galat
                    JIKA jumlah > sisa stok: tampilkan galat
                    JIKA tidak: kurangi stok, catat penjualan, tambah kas
                JIKA "Stok Masuk":
                    cek jumlah dan harga, cek saldo cukup
                    JIKA cukup: tambah stok, kurangi kas
                JIKA "Stok Keluar":
                    cek sisa stok, kurangi stok, catat alasan
                JIKA "Atur Satuan" / "Hapus": ubah data lalu isi() ulang
            JIKA pengguna menekan Mulai/Selesai Jualan:
                catat waktu awal/akhir, hitung rekap, simpan riwayat
            JIKA pengguna membuka Hasil Penjualan:
                tampilkan 5 tab laporan, filter Hari ini / Semua
            JIKA pengguna menutup aplikasi: KELUAR dari perulangan
        SIMPAN data terakhir ke file JSON
SELESAI
```

## Penjelasan singkat untuk disampaikan di video

- **Mulai dari mana:** `if __name__ == "__main__": ft.app(main)` di baris 717–718. Flet memanggil fungsi `main(page)`, lalu program menyiapkan tampilan dan membaca data.
- **Percabangan (if/else):** contoh di `validasi_satuan()` baris 169–172, pengecekan sesi di `jual()` baris 339–347, dan pengecekan saldo di `stok_masuk()` baris 366–368.
- **Perulangan:** `for` di `daftar_stok_rendah()` baris 137–143 dan saat menggambar daftar baris 550–574; perulangan utama dijalankan Flet karena aplikasi terus menunggu klik/perubahan input.
- **Berakhir:** tidak ada tombol "Keluar" khusus; program selesai saat jendela ditutup, dengan semua perubahan sudah ditulis ke file JSON lewat `tulis_json()` (baris 49–51).
- **Konsep Python yang dipakai:** variabel & tipe data (baris 18, 24–30, 86), input/output lewat `TextField`/`Text` (baris 206–239), percabangan (baris 169–172, 339–347, 366–368), perulangan (baris 137–143, 550–574), fungsi (baris 34–51, 123–132, 146–160, 176), list & dictionary (baris 24–30, 86, 153–160), file JSON (baris 34–51), dan library `json`, `os`, `datetime`, `flet` (baris 1–5).
