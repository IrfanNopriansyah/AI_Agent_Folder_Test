# Split Bill Calculator

Kalkulator split bill statis berbahasa Indonesia dengan dukungan pajak, service charge, biaya individual, validasi, dan tampilan responsif.

## Fitur
- Menghitung total akhir setelah pajak dan service charge.
- Menampilkan rata-rata tagihan per orang.
- Mendukung input biaya masing-masing orang untuk pembagian tidak sama.
- Menampilkan selisih antara total bill dan total biaya individual.
- Tanpa dependency runtime; dapat langsung dipublikasikan dengan GitHub Pages.

## Menjalankan secara lokal

```bash
python3 -m http.server 8000
```

Buka `http://localhost:8000` di browser.

## GitHub Pages
Workflow `.github/workflows/pages.yml` mem-deploy isi repository dari branch `main` ke GitHub Pages setiap kali ada push.

## Verifikasi

```bash
python3 -m compileall -q .
```
