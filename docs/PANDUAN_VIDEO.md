# Catatan Poin Video Presentasi

Ini **catatan poin**, bukan naskah dibacakan. Bicara sendiri dengan bahasa sendiri, boleh melihat catatan ini sesekali. Urutan **wajib** mengikuti 11 bagian di bawah. Total durasi 12–18 menit.

## Sebelum rekam

- Judul video: `PROJEK PYTHON - galeh kya caka tiarsa - XI TKJ 1 - Stok Barang Toko`
- Upload ke YouTube **Tidak Publik (Unlisted)** atau Google Drive "Siapa saja yang memiliki link". Kumpulkan **tautan**, bukan file.
- Siapkan jendela: editor (`main.py`), terminal yang menjalankan `python main.py`, GitHub repository, `docs/ALUR_PROGRAM.md`, `AI_LOG.md`, dan halaman AI yang berisi prompt-mu.
- Zoom editor 150% atau lebih. Matikan notifikasi. Cek suara 10 detik.
- Wajah muncul di **pembukaan, challenge, penutup**. Demo/source code/debugging/challenge wajib rekam layar. Demo dan challenge **tidak boleh dipotong atau dipercepat**.

## Bagian 1 — Pembukaan (± 30 detik, wajah)

- Nama lengkap, absen 14, kelas XI TKJ 1.
- Judul: Aplikasi Stok dan Penjualan Toko.
- Satu kalimat fungsi: mencatat stok, penjualan, dan uang toko otomatis.

## Bagian 2 — Latar belakang dan tujuan (± 1 menit)

- Masalah: penjual kecil masih mencatat manual di buku, stok dan uang mudah salah hitung.
- Calon pengguna: pemilik warung/toko kecil, termasuk kamu sendiri.
- 3–5 fitur utama: stok barang, penjualan, satuan dus/pcs, peringatan stok & saldo kas, sesi jualan + laporan. Lihat `README.md`.

## Bagian 3 — Proses pembuatan (± 2 menit)

Ceritakan berurutan dan jujur (boleh tunjukkan riwayat commit GitHub):
- Ide datang dari kebutuhan mencatat stok warung; rencana awalnya sederhana.
- Hal pertama: menyiapkan file JSON + fungsi baca/tulis. Berikutnya: tampilan Flet, lalu jual, lalu kas, lalu sesi.
- Paling mudah: format rupiah & baca/tulis JSON. Paling sulit: konversi dus/pcs dan rekap sesi.
- Kendala terbesar dan caranya diatasi: **isi dengan pengalamanmu sendiri**.
- Yang berubah dari rencana awal: misalnya semula hanya stok, akhirnya ditambah satuan dan laporan.

## Bagian 4 — Alur program (± 1,5 menit, rekam layar)

- Buka `docs/flowchart.svg` (atau `docs/flowchart.html` / `docs/flowchart-preview.jpg`) di browser, tunjukkan flowchart-nya. Pseudocode dan penjelasan baris ada di `docs/ALUR_PROGRAM.md`.
- Jelaskan: mulai dari `ft.app(main)` → baca JSON → tampilkan daftar → perulangan menunggu aksi → validasi → ubah data & simpan → selesai saat jendela ditutup.
- Tunjukkan juga pseudocode dan sebutkan di baris mana if/else, `for`, dan fungsi dipakai (sudah ada di file itu).

## Bagian 5 — Demo jalankan program (± 2 menit, rekam layar, tidak dipotong)

- **Skenario normal:** jalankan `python main.py`, isi saldo awal, buka satu barang → Jual, lalu lihat stok berkurang dan kas bertambah. Buka **Hasil Penjualan**, tunjukkan tab laporan.
- **Skenario salah:** di form Jual, isi jumlah dengan huruf atau 0 → tunjukkan pesan galat "Jumlah harus berupa angka lebih dari 0."; coba juga jumlah melebihi stok → pesan "Stok tinggal ...".
- **Hasil akhir:** buka file `penjualan.json` / `kas.json` di editor, tunjukkan data tersimpan.
- Jelaskan apa yang terjadi sambil klik, jangan diam.

## Bagian 6 — Penjelasan source code (± 3 menit, rekam layar, editor zoom)

- Struktur umum: baris 1–5 import & konstanta, 34–172 fungsi data/perhitungan, 176–718 fungsi `main(page)` untuk tampilan dan aksi.
- Tiga potongan yang disarankan (jelaskan: apa, kenapa begitu, apa yang terjadi kalau diubah):
  1. `baca_json` / `tulis_json` (34–51) — kenapa ada `try/except` dan cadangan `.rusak`.
  2. `faktor` / `fmt_stok` (123–132) — kenapa stok disimpan di satuan terkecil dan ditampilkan jadi "dus + pcs".
  3. `hitung_sesi` (146–160) — kenapa memakai dictionary `per` untuk mencari terlaris.
  - Alternatif: `form()` (206–239) untuk menjelaskan input/output dan validasi.
- Sebutkan konsep Python beserta barisnya (daftar lengkap ada di `docs/ALUR_PROGRAM.md`). Pakai bahasamu sendiri, jangan hanya membaca baris per baris.

## Bagian 7 — Pemanfaatan AI (± 1,5 menit, rekam layar)

- Sebut AI/tool yang benar-benar kamu pakai dan keperluannya.
- Tampilkan minimal **1 prompt asli** dari `AI_LOG.md` di layar.
- Jelaskan bagian yang dibantu AI vs bagian yang kamu kerjakan sendiri (isi `AI_LOG.md` dulu sebelum rekam).
- Jelaskan apa yang kamu ubah/tolak dari jawaban AI dan bagaimana kamu mengeceknya (jalankan program / docs.python.org).
- Tutup dengan apa yang kamu pelajari. Jangan mengaku memahami kode yang tidak bisa kamu jelaskan.

## Bagian 8 — Debugging (± 1,5 menit, rekam layar)

Minimal **2 kasus nyata**. Untuk tiap kasus sebutkan: pesan error/perilaku salah → jenis error → penyebab → langkah mencari & memperbaiki → kode sebelum/sesudah.

Isi dengan yang benar-benar kamu alami. Calon yang sering muncul pada projek ini (pakai **hanya jika memang kamu alami**):
- `ModuleNotFoundError: No module named 'flet'` — lupa `pip install flet` / salah lingkungan Python. Perbaikan: install Flet lalu jalankan ulang.
- `AttributeError: 'Page' object has no attribute 'open'` — Flet versi lama dipakai dengan kode yang memanggil `page.open()`. Perbaikan: `pip install "flet>=0.25"`.
- Salah ketik nama variabel → `NameError`; lupa titik dua → `SyntaxError`; salah indentasi → `IndentationError`.
- Kesalahan logika: misalnya `stok_keluar` mengurangi `data[i][2]` (kolom `masuk`) sehingga angka "masuk" di laporan ikut berubah. Tunjukkan dengan `print()` atau dialog jika kamu menemukannya sendiri.

Kalau tidak ingat errornya, lihat lagi riwayat percobaan/catatanmu. Jangan mengarang: kejujuran lebih dihargai.

## Bagian 9 — Challenge keaslian: NO. 2 "Ubah Aturan Program" (Dasar, 2–3 menit, rekam layar + wajah)

Sebutkan dulu di depan kamera: **"Saya memilih challenge nomor 2, Ubah Aturan Program, tingkat Dasar."**

Aturan challenge: tanpa AI/orang lain, satu kali rekam tanpa potong, bicara sambil bekerja, pakai **data uji baru** (yang belum dipakai di demo), boleh buka dokumentasi resmi Python.

Langkah yang disiapkan:
1. Tunjukkan baris 18: `BATAS_MENIPIS = 5`. Jelaskan aturan yang diubah: ambang stok menipis.
2. Dengan kode masih **5**, tambahkan barang uji baru: nama **Biskuit Roma**, harga jual 10000, stok awal 8 pcs, harga beli 8000, satuan pcs. (Saldo awal diset 100000 saat pertama membuka aplikasi.) Tunjukkan bahwa dengan batas 5, barang ini **belum** masuk notifikasi hampir habis.
3. **Ucapkan prediksi sebelum menjalankan:** "Saya prediksi kalau batas saya ubah jadi 10, Biskuit Roma yang sisanya 8 pcs akan muncul di notifikasi sebagai hampir habis, dan hitungan barang hampir habis di header bertambah satu."
4. Ubah di editor menjadi `BATAS_MENIPIS = 10`, simpan, jalankan ulang `python main.py`.
5. Bandingkan hasil dengan prediksi. Jelaskan kenapa: `daftar_stok_rendah()` (baris 135–143) memakai `s <= BATAS_MENIPIS`. Kalau hasil berbeda, jelaskan kenapa dengan jujur.
6. Kembalikan nilai ke `5` supaya kode di repository sesuai dengan yang kamu jelaskan di Bagian 6. Tunjukkan hasil akhir.

Kalau kamu lebih nyaman dengan challenge Dasar lain (No. 1, 3, 4, atau 5), ganti bagian ini dan beri tahu aku supaya aku siapkan catatannya.

## Bagian 10 — Repository GitHub (± 1 menit, rekam layar)

- Tampilkan `https://github.com/galehtkjsmeksa25-a11y/projekprikitiw.git` dan nama akun GitHub-mu.
- Tunjukkan struktur folder, `README.md`, `AI_LOG.md`, dan isi `docs/`.
- Buka menu **Commits** — tunjukkan commit bertahap sejak 19 Okt 2026 sampai sekarang.
- Buka **Settings → Access → Collaborators** — tunjukkan akun `diyah.smkn1kediri@gmail.com` berstatus *Pending invitation* / collaborator. Screenshot halaman ini disimpan di `docs/kolaborator.png`.

## Bagian 11 — Refleksi dan penutup (± 1 menit, wajah)

- Apa yang paling kamu pelajari? (misalnya menyimpan data dengan JSON dan memvalidasi input)
- Kekurangan aplikasi sekarang? (misalnya belum ada laba, belum ekspor Excel, belum sinkron antar perangkat)
- Kalau ada waktu: tambah laporan laba/ekspor Excel/barcode.
- Kalau mengulang: mulai dari struktur data dulu sebelum tampilan.
- Tutup dengan salam dan terima kasih.
