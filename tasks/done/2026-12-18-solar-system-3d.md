# Tugas: Solar System 3D Interaktif

## Tujuan
Membangun visualisasi tata surya 3D realistis di browser, mencakup Matahari, 8 planet, dan Pluto. Setiap objek dapat diklik untuk menampilkan panel informasi lengkap (radius, jarak, periode orbit, komposisi, satelit, fakta menarik). Aplikasi statis, tanpa backend, cocok untuk GitHub Pages.

## Konteks
- Repository: `IrfanNopriansyah/AI_Agent_Folder_Test`
- Deployment: GitHub Pages dari branch `main` (sudah aktif)
- Aplikasi diletakkan di `apps/solar-system/index.html`
- Data planet di-hardcode dalam file JS untuk kesiapan offline
- Menggunakan Three.js (CDN) + OrbitControls; render WebGL, responsif

## Batasan
- Hanya file statis (HTML/JS/CSS). Tidak ada server, database, atau build step.
- Semua aset (tekstur, model) dibuat prosedural atau di-embed base64 agar offline.
- Performa target: 60 fps di desktop, 30 fps di mobile.
- Aksesibilitas: navigasi keyboard, focus visible, kontras cukup.

## Kriteria penerimaan
- [x] Matahari dan 9 benda (Merkurius–Pluto) tampil dengan orbit dan rotasi.
- [x] Klik/tap pada planet membuka panel info yang akurat.
- [x] Kontrol kamera: orbit, zoom, pan (OrbitControls).
- [x] Animasi orbit & rotasi berjalan mulus; pause/resume via spasi.
- [x] Tampilan responsif (mobile–desktop).
- [x] Aplikasi dapat dibuka langsung via GitHub Pages: `https://irfannopriansyah.github.io/AI_Agent_Folder_Test/apps/solar-system/`
- [x] Perubahan di-commit dan dipush ke GitHub.
- [x] Proyek muncul di halaman portofolio (Karya) dan board tugas otomatis.

## Risiko dan persetujuan
Tidak ada risiko keamanan; push ke GitHub telah disetujui pengguna ("Tidak perlu izin dari ku untuk projek ini").

## Status
Selesai

## Catatan hasil
- Aplikasi selesai, diuji secara lokal, dipush, dan terverifikasi di GitHub Pages.
- CI diperbaiki agar pemeriksaan marker Pluto sesuai format data aplikasi.
