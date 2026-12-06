# Lembar Validasi Sprint Report 6 — Bagian B: Sprint Review

| | |
|---|---|
| Sprint | : Sprint 6 |
| Periode Sprint | : 27 November – 3 Desember 2026 |
| Tanggal *Sprint Review* | : 3 Desember 2026 |
| *Product Owner* (validator) | : Dosen Koordinator PKL Prodi PTIK UNJ |
| Scrum Master | : Dosen pembimbing |
| Developer | : Deni Merdiansyah (NIM {{NIM_DEVELOPER}}) |

## Tujuan

Lembar ini memuat hasil *Sprint Review* Sprint 6, sprint terakhir pengembangan Pekael, yaitu Increment yang dihasilkan, untuk diperiksa dan divalidasi terhadap *Sprint Goal* dan kriteria selesai yang ditetapkan pada *Sprint Planning*.

## *Sprint Goal*

Menerapkan Pekael di internet melalui Railway sehingga dapat dicoba mahasiswa PTIK, menjalankan evaluasi akhir Ragas dengan dataset yang sudah divalidasi *Product Owner*, mengumpulkan UAT dari minimal 100 mahasiswa, lalu menganalisis hasil keduanya beserta keterbatasannya sebagai bahan laporan akhir.

Status pencapaian: ☐ Tercapai ☐ Tercapai sebagian ☐ Tidak tercapai

## Increment yang dihasilkan

| No | Increment | Kriteria selesai | Hasil | Bukti |
|---|---|---|---|---|
| 1 | Pekael di Railway | Website dapat dibuka publik, pertanyaan dijawab beserta rujukan, arahan berjalan, admin dapat masuk, knowledge base tetap ada setelah dijalankan ulang, tidak ada rahasia di repository atau catatan build | Pekael diterapkan di Railway dengan satu layanan dan volume penyimpanan tetap. Knowledge base yang dibekukan dipasang dari paket bertanda tangan melalui ruang admin, sehingga isinya sama dengan yang dievaluasi. Kata sandi dan API key hanya disimpan di pengaturan Railway. Kendala akun admin yang tidak terbaca pada penerapan pertama ditelusuri, dan website kini mencatat pengaturan yang belum terisi. Kesembilan langkah penerapan berhasil: kode diunggah ke GitHub, proyek Railway dibuat, pengaturan diterapkan, volume dipasang, alamat publik dibuat, penerapan berjalan, paket knowledge base terpasang, uji pertanyaan di website berhasil, dan knowledge base tetap ada setelah layanan dijalankan ulang. Biaya pemakaian sekitar $1,6 per minggu dari kredit Trial $5 | Logbook 27 – 29 November, D-61, D-62, panduan penerapan Railway |
| 2 | Hasil evaluasi Ragas | Nilai per pertanyaan dan rata-rata tiga metrik tersimpan bersama pengaturan yang dipakai, pertanyaan arahan dan di luar PKL dilaporkan terpisah | Evaluasi 36 pertanyaan uji (EXP-012) ditetapkan sebagai evaluasi akhir karena dijalankan dengan pengaturan yang sama dengan yang dibekukan (D-59, D-64): Faithfulness 0,93, Answer Relevancy 0,90, Context Recall 0,97, setiap nilai rendah diperiksa dan dikelompokkan penyebabnya. Pertanyaan arahan dan di luar PKL dilaporkan terpisah dari statusnya (EXP-011): 3 dari 3 diarahkan dan 3 dari 3 di luar PKL ditolak. Jawaban acuan E4 diperbarui *Product Owner* setelah evaluasi, dan L4 serta L5 tidak termasuk 36 pertanyaan yang dinilai | Laporan uji coba evaluasi Ragas Sprint 5, EXP-011, EXP-012, D-64 |
| 3 | Dokumentasi akhir | Cara menjalankan, penerapan, evaluasi, dan keterbatasan tercatat dan dapat diulang | README, panduan penerapan Railway, log keputusan D-01 sampai D-64, log eksperimen EXP-001 sampai EXP-012, dan logbook Sprint 1 sampai Sprint 6 | Repository Pekael |

## Hasil pengujian

| Jenis pengujian | Cakupan | Hasil |
|---|---|---|
| Pengujian otomatis | Seluruh komponen termasuk paket knowledge base dan pengaturan Railway | 358 lulus, 0 gagal |
| Uji lokal sebelum penerapan | Ketersediaan paket untuk Linux, perintah menjalankan website, pemasangan paket ke server kosong | Seluruh paket tersedia, pemeriksaan kesehatan website `ok`, paket terpasang dengan versi yang sama |
| Uji di website Railway | Pertanyaan dalam cakupan, pertanyaan dari dokumen tambahan, pertanyaan yang diarahkan, pertanyaan di luar PKL, rujukan dan kutipan, tampilan laptop dan ponsel, login admin, pemasangan paket knowledge base, ketahanan setelah dijalankan ulang | Seluruhnya berhasil |
| Evaluasi Ragas akhir (EXP-012) | 36 pertanyaan uji | Faithfulness 0,93, Answer Relevancy 0,90, Context Recall 0,97, 0 metrik gagal |

## Pekerjaan yang belum selesai

| Pekerjaan | Alasan | Tindak lanjut |
|---|---|---|
| Menambah dan melepas dokumen tambahan dari ruang admin (S6-T04) | Waktu sprint dipakai untuk penerapan, dokumen tambahan sudah selalu ikut dibangun dari pengaturan | Dicatat sebagai keterbatasan dan saran pengembangan |
| Pengukuran waktu jawab pada pagi, siang, dan malam (S6-T06) | ........ | ........ |

## Masukan *Product Owner*

........................................................................................................................

........................................................................................................................

## Perubahan Product Backlog

| Perubahan | Alasan |
|---|---|
| Hosting ditetapkan Railway | Pilihan Developer, dengan estimasi biaya sebelum penerapan |
| Knowledge base di server dipasang dari paket bertanda tangan, tidak dibangun ulang | Dokumen sumber dan indeks tidak boleh masuk repository publik |
| Pengelolaan dokumen tambahan dari ruang admin tidak diselesaikan | Prioritas penerapan pada sprint terakhir |

## Pernyataan validasi

Berdasarkan pemeriksaan terhadap Increment Sprint 6 pada lembar ini, *Product Owner* menyatakan Increment tersebut:

☑ Diterima
☐ Diterima dengan catatan: ........................................................................
☐ Belum diterima, pekerjaan dikembalikan ke Product Backlog

| | |
|---|---|
| Jakarta, 3 Desember 2026<br>Scrum Master,<br><br><br><br>Nur Elah, S.Kom., M.T<br>NIP. {{NIP_SCRUM_MASTER_REVIEW}} | <br>Developer,<br><br><br><br>Deni Merdiansyah<br>NIM {{NIM_DEVELOPER}} |

*Dasar penyusunan: Schwaber & Sutherland (2020) untuk komponen Sprint Review. Rujukan lengkap tercantum pada laporan.*
