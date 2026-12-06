# Sprint Backlog — Sprint 6

> Sprint Goal: Menerapkan Pekael di internet melalui Railway sehingga dapat dicoba mahasiswa PTIK, menjalankan evaluasi akhir Ragas dengan dataset yang sudah divalidasi *Product Owner*, mengumpulkan UAT dari minimal 100 mahasiswa, lalu menganalisis hasil keduanya beserta keterbatasannya sebagai bahan laporan akhir.
> Status task: `To Do` · `In Progress` · `Done` · `Blocked`

## Task

| ID task | Item | Task | Status | Bukti (file / test / laporan) |
|---|---|---|---|---|
| S6-T01 | SUP-04 | Menetapkan Railway sebagai platform, memeriksa batas paket, dan menyusun estimasi biaya | Done | D-61, [log teknis](../../technical/sprint-06.md) |
| S6-T02 | SUP-05 | Menyiapkan berkas penerapan Railway | Done | D-62, [panduan penerapan](../../technical/deployment_railway.md) |
| S6-T03 | SUP-05 | Menerapkan Pekael di Railway dan smoke test fungsi utama | Done | Pekael berjalan di Railway |
| S6-T04 | PBI-08 | Menambah dan melepas dokumen tambahan dari ruang admin (dibawa dari Sprint 5) | To Do | |
| S6-T05 | SUP-07 | Memeriksa enam pernyataan UAT Tabel 3.7 dan menyiapkan kuesioner (dibawa dari Sprint 5) | Done | [kuesioner_uat.md](kuesioner_uat.md), D-63 |
| S6-T06 | SUP-05 | Mengukur waktu jawab di website publik pada pagi, siang, dan malam (dibawa dari Sprint 5) | To Do | |
| S6-T07 | SUP-06 | Evaluasi akhir Ragas 38 pertanyaan dalam dua sesi dan pemeriksaan terpisah 6 pertanyaan arahan dan di luar PKL | Done | EXP-012 ditetapkan sebagai evaluasi akhir (D-64), EXP-011 |
| S6-T08 | SUP-07 | Penyebaran UAT minimal 100 responden | Done | Google Form UAT |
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

### 2026-11-28

**Dikerjakan**
- Berkas penerapan Railway disiapkan (S6-T02): lingkungan Python 3.11 dengan Tesseract, perintah menjalankan website pada port dari Railway, pemeriksaan kesehatan website, dan daftar berkas yang tidak boleh ikut ke server.
- Knowledge base dan dokumen sumber tidak ada di repository, sehingga dibuat cara memindahkannya ke server tanpa membangun ulang (D-62): versi yang sudah dibekukan dikemas menjadi satu paket bertanda tangan di laptop, lalu dipasang dari ruang admin. Server hanya memasang paket yang tanda tangannya cocok dengan kunci rahasia, sehingga isi knowledge base di website sama persis dengan yang dievaluasi.
- Skrip pembuat daftar pengaturan Railway disiapkan. Skrip hanya menyalin pengaturan yang dibutuhkan website dan tidak menyalin kunci evaluasi maupun NIM dan NIP. Nilai tidak pernah ditampilkan di layar.
- Uji lokal: seluruh paket Python tersedia untuk Linux, website berjalan dengan perintah yang sama seperti di Railway, dan simulasi server kosong berhasil memasang paket knowledge base.
- Ditemukan folder paket knowledge base belum dikecualikan dari Git, padahal isinya teks knowledge base. Folder tersebut ditambahkan ke daftar pengecualian sebelum ada yang tersimpan.
- Panduan penerapan langkah demi langkah ditulis ([deployment_railway.md](../../technical/deployment_railway.md)).
- Pada percobaan penerapan pertama, ruang admin di Railway menyatakan login admin nonaktif karena akun admin tidak terbaca dari pengaturan Railway. Website kini mencatat nama pengaturan penting yang belum terisi (tanpa nilainya) saat dijalankan, sehingga penyebabnya terlihat di catatan penerapan.

**Hasil test**
- Pengujian otomatis: 358 lulus, 0 gagal (bertambah 7 test untuk paket knowledge base, daftar pengaturan Railway, dan pengaturan yang belum terisi).
- Uji lokal website: pemeriksaan kesehatan `ok`, halaman admin terbuka.

**File dibuat/diubah**
- Penerapan: `Dockerfile`, `.dockerignore`, `railway.toml`, `.gitignore`.
- Kode: `services/kb_bundle.py` (baru), pengaturan, ruang admin.
- Skrip: `export_kb_bundle.py`, `railway_variables.py` (baru), `check_secrets.py`.
- Test: `test_kb_bundle.py` (baru).
- Dokumen: `sprint_backlog.md`, `decision_log.md`, `README.md`, `technical/sprint-06.md`, `technical/deployment_railway.md`.

**Keputusan**
- D-62 paket knowledge base bertanda tangan untuk server.

**Hambatan**
- Docker Desktop tidak berjalan di laptop, sehingga image pertama kali dibangun di Railway.

**Berikutnya**
- Developer membuat proyek Railway dan menerapkan Pekael, lalu smoke test di website (S6-T03).

### 2026-11-29

**Dikerjakan**
- Kuesioner UAT disusun (S6-T05, [kuesioner_uat.md](kuesioner_uat.md)) dari enam pernyataan yang diberikan Developer. Keenam pernyataan sama persis dengan tabel instrumen proposal, tanpa tambahan atau perubahan butir: tiga pengujian kinerja dan tiga pengujian kepuasan pengguna, dengan skala Likert 5 poin.
- Kuesioner dilengkapi teks pembuka untuk responden, pertanyaan penyaring (mahasiswa aktif PTIK, angkatan, dan sudah mencoba Pekael) yang tidak dihitung dalam skor, kolom kritik dan saran yang tidak wajib, panduan pembuatan di Google Form, dan cara menghitung persentase penerimaan sesuai rumus proposal.
- Kuesioner tidak meminta nama, NIM, atau alamat email. Satu orang dibatasi satu kali pengisian melalui pengaturan Google Form.
- Diusulkan aturan pembulatan dua angka di belakang koma dengan batas atas kategori inklusif, untuk dikonfirmasi dosen pembimbing (D-63).

**Hasil test**
- Pengujian otomatis: 358 lulus, 0 gagal (tidak ada perubahan kode aplikasi).

**File dibuat/diubah**
- Dokumen: `kuesioner_uat.md` (baru), `sprint_backlog.md`, `decision_log.md`.
- Skrip: `export_docs.py` (judul lampiran kuesioner).

**Keputusan**
- D-63 susunan kuesioner UAT dan aturan pembulatan.

**Hambatan**
- Jumlah butir per kategori (tiga) berbeda dengan narasi proposal (lima sampai tujuh) dan perlu dikonfirmasi dosen pembimbing sebelum formulir disebar.

**Berikutnya**
- Membuat Google Form, lalu menyebarkannya setelah Pekael di Railway lolos smoke test (S6-T03, S6-T08).
