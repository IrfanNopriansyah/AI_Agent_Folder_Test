# Tugas: Kalkulator Split Bill

## Tujuan
Membuat kalkulator split bill yang dapat langsung digunakan melalui GitHub Pages.

## Konteks
- Repository: `IrfanNopriansyah/AI_Agent_Folder_Test`
- Aplikasi web statis, responsif, dan tanpa dependency runtime eksternal.
- Konten antarmuka berbahasa Indonesia.

## Batasan
- Seluruh file aplikasi berada di dalam repository ini.
- Tidak menyimpan atau menampilkan kredensial.
- Push dan perubahan branch dilakukan karena telah diminta pengguna.
- Tidak mengubah riwayat Git atau melakukan force push.

## Kriteria penerimaan
- [ ] Pengguna dapat memasukkan total bill, jumlah orang, pajak, dan service charge.
- [ ] Kalkulator menampilkan total akhir, bagian per orang, dan sisa pembayaran.
- [ ] Mendukung input biaya masing-masing orang agar pembagian tidak selalu sama.
- [ ] Validasi input, empty state, dan tampilan responsif tersedia.
- [ ] Aplikasi dapat dibuka langsung oleh GitHub Pages dari branch `main`.
- [ ] Perubahan telah di-commit dan dipush ke GitHub.
- [ ] GitHub Pages aktif dan URL publik terverifikasi.

## Risiko dan persetujuan
Push ke GitHub dan pengaktifan GitHub Pages telah diminta oleh pengguna.

## Status
Terhambat - aplikasi selesai dan terverifikasi secara lokal, tetapi push/publish membutuhkan autentikasi GitHub.

## Catatan hasil
- Dibuat `index.html`: kalkulator split bill responsif dengan total bill, pajak, service charge, jumlah orang, biaya individual, rata-rata per orang, dan pemeriksaan selisih.
- Ditambahkan `.nojekyll`, workflow GitHub Pages (`.github/workflows/pages.yml`), workflow CI (`.github/workflows/ci.yml`), dan dokumentasi README.
- Commit lokal: `a7257a1 feat: split bill calculator (static site + GitHub Pages workflow)`.
- Verifikasi browser lokal pada `http://localhost:8765`: total Rp100.000 + pajak 10% + service 5% menghasilkan total Rp115.000 dan rata-rata Rp38.333 untuk 3 orang; hasil tampil dengan benar.
- Push ke `origin/main` gagal karena server tidak memiliki kredensial GitHub HTTPS dan belum memiliki host key/SSH key yang dikonfigurasi: `fatal: could not read Username for 'https://github.com'`.
- Diperlukan Personal Access Token GitHub dengan izin `repo` dan izin Pages, atau SSH key yang terhubung ke akun, untuk melanjutkan push dan mengaktifkan GitHub Pages.
- URL publik yang diharapkan setelah publish: `https://irfannopriansyah.github.io/AI_Agent_Folder_Test/`.
