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
