# Fondasi AI Agent

Repository ini menyediakan struktur kerja awal untuk menjalankan dan mengelola tugas AI Agent di VPS. Isinya berupa folder kerja dan panduan; belum termasuk runtime atau integrasi ke model AI tertentu.

## Struktur

```text
agents/                 Konfigurasi dan catatan per agent
config/                 Konfigurasi non-rahasia
knowledge/
  procedures/           Prosedur kerja yang dapat dipakai ulang
  references/           Referensi dan dokumentasi
logs/                   Log lokal (tidak disimpan ke Git)
memory/                 Catatan kerja/persistensi agent
tasks/
  inbox/                Tugas baru yang belum dikerjakan
  active/               Tugas yang sedang dikerjakan
  done/                 Tugas yang sudah selesai
  templates/            Template tugas
AGENTS.md               Instruksi kerja untuk AI Agent
```

## Mulai di VPS

Pastikan Git tersedia dan gunakan akun VPS dengan hak akses minimum yang diperlukan:

```bash
git clone https://github.com/IrfanNopriansyah/AI_Agent_Folder_Test.git
cd AI_Agent_Folder_Test
```

Buat tugas dengan menyalin [`tasks/templates/task.md`](tasks/templates/task.md) ke `tasks/inbox/`, lalu isi tujuan dan kriteria penerimaannya. Agent dapat memindahkan tugas ke `tasks/active/` saat mulai dan ke `tasks/done/` setelah selesai.

## Catatan operasional

- Jangan simpan API key, password, token, private key, atau rahasia lain di repository. Gunakan environment variable atau secret manager di VPS.
- Tinjau perubahan agent sebelum menjalankan perintah yang mengubah sistem, menghapus data, atau mengakses layanan eksternal.
- `logs/` dikecualikan dari Git. Folder `memory/` dan task disimpan di repository, jadi jangan masukkan data pribadi atau rahasia.
- Perubahan di VPS dapat disinkronkan dengan `git pull`; commit hanya file yang memang ingin dibagikan dan disimpan dalam riwayat Git.
