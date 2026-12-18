# Irfan Nopriansyah — Portfolio & Workspace

Landing page statis untuk GitHub Pages yang berfungsi sebagai portofolio, daftar karya, dan papan tugas otomatis.

## Fitur
- Hero dan profil singkat Irfan Nopriansyah.
- Daftar karya; Split Bill Calculator tetap tersedia sebagai proyek terpisah.
- Papan tugas yang dibangun otomatis dari file Markdown di `tasks/active/` dan `tasks/done/`.
- Filter status Aktif/Selesai, tampilan responsif, navigasi keyboard, dan dark theme.
- Tanpa backend; aplikasi merupakan halaman statis di dalam repository.

## Struktur penting
- `index.html` — landing page portofolio.
- `apps/split-bill/index.html` — aplikasi Split Bill Calculator.
- `apps/solar-system/index.html` — observatory Tata Surya 3D interaktif (termasuk Pluto).
- `scripts/generate_tasks.py` — membuat `data/tasks.json` dari folder `tasks/`.
- `tasks/` — sumber data board tugas.
- `.github/workflows/pages.yml` — deploy otomatis ke GitHub Pages.

## Menjalankan secara lokal

```bash
python3 scripts/generate_tasks.py
python3 -m http.server 8000
```

Buka `http://localhost:8000` di browser.

## Verifikasi

```bash
python3 -m py_compile scripts/generate_tasks.py
python3 scripts/generate_tasks.py
```

## GitHub Pages
Workflow Pages mem-generate board tugas lalu mem-deploy isi repository dari branch `main` setiap kali ada push.

URL publik: `https://irfannopriansyah.github.io/AI_Agent_Folder_Test/`
