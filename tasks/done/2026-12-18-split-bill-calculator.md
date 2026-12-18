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
- [x] Pengguna dapat memasukkan total bill, jumlah orang, pajak, dan service charge.
- [x] Kalkulator menampilkan total akhir, bagian per orang, dan sisa pembayaran.
- [x] Mendukung input biaya masing-masing orang agar pembagian tidak selalu sama.
- [x] Validasi input, empty state, dan tampilan responsif tersedia.
- [x] Aplikasi dapat dibuka langsung oleh GitHub Pages dari branch `main`.
- [x] Perubahan telah di-commit dan dipush ke GitHub.
- [x] GitHub Pages aktif dan URL publik terverifikasi.

## Risiko dan persetujuan
Push ke GitHub dan pengaktifan GitHub Pages telah diminta oleh pengguna.

## Status
Selesai. Aplikasi sekarang berada di `apps/split-bill/index.html`; GitHub Pages aktif dan URL publik telah terverifikasi.

## Catatan hasil
- GitHub Pages kemudian berhasil aktif; URL publik `https://irfannopriansyah.github.io/AI_Agent_Folder_Test/` telah terverifikasi.
- Dibuat `index.html`: kalkulator split bill responsif dengan total bill, pajak, service charge, jumlah orang, biaya individual, rata-rata per orang, dan pemeriksaan selisih.
- Ditambahkan `.nojekyll`, workflow GitHub Pages (`.github/workflows/pages.yml`), workflow CI (`.github/workflows/ci.yml`), dan dokumentasi README.
- Commit lokal: `a7257a1 feat: split bill calculator (static site + GitHub Pages workflow)`, `27601ad docs: record split bill verification and publish blocker`.
- Verifikasi browser lokal pada `http://localhost:8765`: total Rp100.000 + pajak 10% + service 5% menghasilkan total Rp115.000 dan rata-rata Rp38.333 untuk 3 orang; hasil tampil dengan benar.
- Push ke `origin/main` sukses (branch up-to-date).
- CI workflow lulus (success).
- GitHub Pages kini aktif dan deployment publik berhasil.
