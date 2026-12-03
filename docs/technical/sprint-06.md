# Log Teknis Sprint 6

> Ringkasan berbahasa sederhana: [`docs/scrum/sprint-06/`](../scrum/sprint-06/sprint_backlog.md)

## Sesi 1 — 27 November 2026

**Dataset evaluasi v3 (D-60)**
- `scripts/build_ground_truth.py`: `VERSION = "v3"`, E4 bersumber dokumen tambahan hlm. 6–7 dan Pedoman hlm. 22. Lembar validasi Sprint 5 (v2) hanya ditulis ulang dengan `--sheet`, sehingga tidak berubah.

**Hosting Railway (S6-T01, D-61)**

Sumber: https://docs.railway.com/pricing/plans dan https://docs.railway.com/reference/volumes.

| Paket | Biaya | Kredit pemakaian | Batas per layanan |
|---|---|---|---|
| Free | $0 per bulan | $1 per bulan, layanan dapat tidur saat tidak dipakai | 0,5 GB RAM, 1 vCPU, volume 0,5 GB |
| Trial | — | Hibah satu kali $5 | 1 GB RAM, 2 vCPU, volume 0,5 GB, 3 volume per proyek |
| Hobby | $5 per bulan | Termasuk pemakaian $5 per bulan | 48 GB RAM, 48 vCPU, volume 5 GB |

Tarif pemakaian: RAM $10 per GB per bulan, CPU $20 per vCPU per bulan, volume $0,15 per GB per bulan, keluaran jaringan $0,05 per GB, build tidak dikenai biaya. Catatan volume: satu volume per layanan, replika tidak dapat dipakai bersama volume, ada jeda singkat saat redeploy layanan bervolume.

**Pengukuran lokal**
- Proses Python setelah `create_manager_from_config`, `vector_store.load()`, satu embedding, dan impor PyMuPDF serta pytesseract: RSS 256 MB (psutil). Server Streamlit dan sesi pengguna menambah memori, diasumsikan total 0,5 GB rata-rata.
- `du -sh`: `data/index` 389 KB, `data/source` 7,2 MB, `data/corrections` 55 KB.

**Estimasi biaya (asumsi: layanan menyala terus, 0,5 GB RAM, 0,1 vCPU rata-rata, volume 0,01 GB)**

| Komponen | Per bulan | Per 7 hari |
|---|---|---|
| RAM 0,5 GB × $10 | $5,00 | $1,17 |
| CPU 0,1 vCPU × $20 | $2,00 | $0,47 |
| Volume 0,01 GB × $0,15 | < $0,01 | < $0,01 |
| Keluaran jaringan (perkiraan < 1 GB) | < $0,05 | < $0,05 |
| **Total** | **sekitar $7** | **sekitar $1,6** |

- Trial ($5 satu kali): cukup untuk sekitar tiga minggu menyala terus, termasuk masa UAT satu minggu.
- Free ($1 per bulan, RAM 0,5 GB): kredit hanya cukup untuk beberapa hari menyala terus, dan batas RAM 0,5 GB mendekati kebutuhan Pekael, sehingga tidak dipakai untuk UAT.
- Bila kredit Trial habis: paket Hobby $5 per bulan, pemakaian di atas $5 ditagih tambahan (estimasi sekitar $2 per bulan). Memerlukan persetujuan Developer.
- Biaya Gemini dan Groq tetap $0 (versi gratis). Kuota Gemini `gemini-3.5-flash-lite`: 15 permintaan per menit dan 500 per hari, ditambah satu permintaan pemanasan setiap server dijalankan.

**Uji**
- `pytest` → **351 lulus, 0 gagal**.

## Sesi 2 — 28 November 2026

**Berkas penerapan (S6-T02, D-62)**: rincian dan langkah di [deployment_railway.md](deployment_railway.md).
- `Dockerfile`, `.dockerignore`, `railway.toml` (baru). Volume dipasang di `/app/data`, sehingga path relatif `data/index` dan lainnya tidak perlu diubah.
- `src/pekael/services/kb_bundle.py`: `create_bundle`, `read_bundle` (isi zip harus tepat `index.faiss`, `index.pkl`, `manifest.json`, `SIGNATURE`, ukuran maksimal 50 MB per file, `build_id` sesuai pola, tanda tangan HMAC-SHA256 dibandingkan dengan `hmac.compare_digest` sebelum apa pun ditulis), `install_bundle` (folder sementara berawalan `.building-` lalu rename).
- `config/settings.py`: `kb_bundle_key` (secret, ikut disamarkan di log). `scripts/check_secrets.py`: `KB_BUNDLE_KEY=` bernilai ditolak.
- `ui/admin_page.py`: `render_restore()` di tab Riwayat versi, memasang paket lalu `activate_version()` dan mengosongkan simpanan jawaban.
- `scripts/export_kb_bundle.py` → `data/bundles/kb-20261124T053813125686-565a9929.zip` (188 KB). `scripts/railway_variables.py` → `.env.railway` (23 variabel, `TESSERACT_CMD` kosong, `APP_ENV=production`), `KB_BUNDLE_KEY` dibuat dengan `secrets.token_urlsafe(32)`.
- `.gitignore`: `data/bundles/` ditambahkan setelah `git status` menunjukkan folder itu belum dikecualikan.
- `pytest` → **357 lulus, 0 gagal** (`test_kb_bundle.py`: pemindahan versi ke server kosong, paket diubah atau kunci lain ditolak tanpa menulis apa pun, isi zip tidak terduga ditolak, bukan zip atau tanpa kunci ditolak, daftar variabel Railway tanpa Groq, NIM, dan path Windows).
- Penerapan pertama: `/admin` menampilkan "Login admin nonaktif karena ADMIN_USERNAME dan ADMIN_PASSWORD belum diatur". `.env.railway` lokal berisi kedua nama dengan nilai terisi, sehingga variabel belum diterapkan pada layanan Railway (perubahan variabel tertahan sebagai *staged changes* sampai di-deploy, atau ditempel di tempat lain). `AppConfigurator.read_config()` kini mencatat `Settings not set (check the hosting variables and redeploy): <nama>` untuk `GEMINI_API_KEY`, `ADMIN_USERNAME`, `ADMIN_PASSWORD`, `KB_BUNDLE_KEY` yang kosong. `pytest` → 358 lulus.
