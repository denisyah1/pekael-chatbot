# Sprint Backlog — Sprint 6

> Sprint Goal: Menerapkan Pekael di internet melalui Railway sehingga dapat dicoba mahasiswa PTIK, menjalankan evaluasi akhir Ragas dengan dataset yang sudah divalidasi *Product Owner*, mengumpulkan UAT dari minimal 100 mahasiswa, lalu menganalisis hasil keduanya beserta keterbatasannya sebagai bahan laporan akhir.
> Status task: `To Do` · `In Progress` · `Done` · `Blocked`

## Task

| ID task | Item | Task | Status | Bukti (file / test / laporan) |
|---|---|---|---|---|
| S6-T01 | SUP-04 | Menetapkan Railway sebagai platform, memeriksa batas paket, dan menyusun estimasi biaya | Done | D-61, [log teknis](../../technical/sprint-06.md) |
| S6-T02 | SUP-05 | Menyiapkan berkas penerapan Railway | To Do | |
| S6-T03 | SUP-05 | Menerapkan Pekael di Railway dan smoke test fungsi utama | To Do | |
| S6-T04 | PBI-08 | Menambah dan melepas dokumen tambahan dari ruang admin (dibawa dari Sprint 5) | To Do | |
| S6-T05 | SUP-07 | Memeriksa enam pernyataan UAT Tabel 3.7 dan menyiapkan kuesioner (dibawa dari Sprint 5) | To Do | |
| S6-T06 | SUP-05 | Mengukur waktu jawab di website publik pada pagi, siang, dan malam (dibawa dari Sprint 5) | To Do | |
| S6-T07 | SUP-06 | Evaluasi akhir Ragas 38 pertanyaan dalam dua sesi dan pemeriksaan terpisah 6 pertanyaan arahan dan di luar PKL | To Do | |
| S6-T08 | SUP-07 | Penyebaran UAT minimal 100 responden | To Do | |
| S6-T09 | SUP-07 | Perhitungan skor UAT dan persentase penerimaan | To Do | |
| S6-T10 | SUP-06, SUP-07 | Analisis hasil Ragas dan UAT, kasus gagal, dan keterbatasan | To Do | |
| S6-T11 | Semua | Dokumentasi akhir | To Do | |

## Log Pengerjaan

Satu entri per sesi kerja, ditulis setelah sesi selesai.

### 2026-11-27

**Dikerjakan**
- *Sprint Planning* Sprint 6 disusun dengan penanda tangan *Product Owner* ([sprint_planning.md](sprint_planning.md)).
- Dataset evaluasi sudah divalidasi *Product Owner* pada *Sprint Review* Sprint 5. Untuk pertanyaan E4 (sistematika laporan), *Product Owner* menetapkan susunan Bab I sampai V dari dokumen knowledge base tambahan sebagai jawaban acuan, sehingga dataset menjadi versi v3 (D-60). Dataset v3 ini yang dipakai pada evaluasi akhir.
- Railway ditetapkan sebagai platform penerapan sesuai pilihan Developer (S6-T01, D-61). Batas dan tarif paket diperiksa dari dokumentasi resmi Railway, dan estimasi biaya disusun dari pemakaian memori Pekael yang diukur langsung (sekitar 256 MB setelah knowledge base dimuat) serta ukuran data (sekitar 8 MB). Rinciannya di [log teknis](../../technical/sprint-06.md).
- Rencana awal memakai paket Trial Railway dengan satu akun untuk seluruh masa UAT. Estimasi pemakaian satu minggu sekitar $1,6, di bawah kredit Trial $5.

**Hasil test**
- Pengujian otomatis: 351 lulus, 0 gagal (tidak ada perubahan kode).

**File dibuat/diubah**
- Dokumen: `sprint_planning.md`, `sprint_backlog.md`, `decision_log.md`, `product_backlog.md`, `README.md`, `technical/sprint-06.md`.

**Keputusan**
- D-61 platform penerapan Railway.

**Hambatan**
- Kuota Gemini versi gratis (500 permintaan per hari) dapat terlampaui bila banyak responden UAT bertanya pada hari yang sama.

**Berikutnya**
- Menyiapkan berkas penerapan Railway (S6-T02) dan memeriksa pernyataan UAT (S6-T05).
