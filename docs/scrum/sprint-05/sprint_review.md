# Lembar Validasi Sprint Report 5 — Bagian B: Sprint Review

| | |
|---|---|
| Sprint | : Sprint 5 |
| Periode Sprint | : 20 – 26 November 2026 |
| Tanggal *Sprint Review* | : 26 November 2026 |
| *Product Owner* (validator) | : Dosen Koordinator PKL Prodi PTIK UNJ |
| Scrum Master | : Dosen pembimbing |
| Developer | : Deni Merdiansyah (NIM {{NIM_DEVELOPER}}) |

## Tujuan

Lembar ini memuat hasil *Sprint Review* Sprint 5, yaitu Increment yang dihasilkan, untuk diperiksa dan divalidasi terhadap *Sprint Goal* dan kriteria selesai yang ditetapkan pada *Sprint Planning*.

## *Sprint Goal*

Menghasilkan kandidat Pekael yang isinya sudah divalidasi *Product Owner*: knowledge base mencakup Buku Pedoman PKL dan dokumen knowledge base tambahan dari *Product Owner*, dataset evaluasi sekitar 30 pertanyaan beserta jawaban acuan telah divalidasi, pengaturan pencarian dan instruksi jawaban dibekukan untuk evaluasi akhir, dan uji coba evaluasi Ragas dengan layanan gratis berjalan, sehingga Sprint 6 dapat langsung dipakai untuk penerapan, evaluasi, dan UAT.

Status pencapaian: ☐ Tercapai ☐ Tercapai sebagian ☐ Tidak tercapai

## Increment yang dihasilkan

| No | Increment | Kriteria selesai | Hasil | Bukti |
|---|---|---|---|---|
| 1 | Knowledge base dua dokumen | Jawaban dapat bersumber dari Buku Pedoman dan dokumen tambahan, rujukan menyebut nama dokumen dan halaman PDF, versi lama tetap dapat diaktifkan kembali | Dokumen knowledge base tambahan dari *Product Owner* (8 halaman) dipakai bersama 19 halaman Buku Pedoman. Rujukan dikelompokkan per dokumen, ruang admin menampilkan peta halaman per dokumen, dan versi lama yang hanya berisi Buku Pedoman tetap tersimpan. Pada uji 44 pertanyaan, 36 dari 36 pertanyaan dalam cakupan dijawab, termasuk rumus nilai akhir yang sebelumnya belum terjawab, dan pertanyaan Koordinator PKL serta format margin laporan kini terjawab dari dokumen tambahan | Logbook 20 dan 21 November, EXP-010, EXP-011 |
| 2 | Dataset evaluasi | Sekitar 30 pertanyaan dengan jawaban acuan dan konteks rujukan, divalidasi *Product Owner* | 44 pertanyaan yang sama dengan pertanyaan pengujian sejak Sprint 3: 38 dengan jawaban acuan, 3 pertanyaan PKL yang diarahkan, dan 3 pertanyaan di luar PKL. Lembar validasi tanpa halaman sumber sudah disiapkan. Validasi *Product Owner* belum dilakukan | Lembar validasi dataset evaluasi, D-57 |
| 3 | Konfigurasi evaluasi akhir | Pengaturan pencarian dan instruksi jawaban dibekukan dan dicatat, uji coba Ragas ketiga metrik berjalan | Evaluator Ragas memakai Groq versi gratis. Uji coba pada 36 pertanyaan berjalan dalam dua sesi karena kuota harian: rerata Faithfulness 0,93, Answer Relevancy 0,90, Context Recall 0,97, setiap nilai rendah diperiksa dan dikelompokkan penyebabnya. Pengaturan dibekukan apa adanya tanpa penyesuaian berdasarkan nilai uji coba | Laporan uji coba evaluasi Ragas, EXP-012, D-52, D-58, D-59 |
| 4 | Keputusan hosting | Platform dan estimasi biaya disetujui sebelum UAT publik | Belum dikerjakan | — |

## Hasil pengujian

| Jenis pengujian | Cakupan | Hasil |
|---|---|---|
| Pengujian otomatis | Seluruh komponen termasuk beberapa dokumen, evaluator Groq, dataset evaluasi, dan modul evaluasi | 351 lulus, 0 gagal |
| Uji 44 pertanyaan (EXP-011) | 36 dalam cakupan, 5 pertanyaan PKL yang tidak ada di Buku Pedoman, 3 di luar PKL | 36 dari 36 dijawab, 2 pertanyaan PKL kini dijawab dari dokumen tambahan, 3 diarahkan, 3 di luar PKL ditolak |
| Uji evaluator Ragas | Satu contoh fiktif | Ketiga metrik berjalan: Faithfulness 1,00, Answer Relevancy 0,99, Context Recall 1,00 |
| Uji coba Ragas (EXP-012) | 36 pertanyaan uji | 36 dari 36 dinilai, rerata Faithfulness 0,93, Answer Relevancy 0,90, Context Recall 0,97 |
| Waktu jawab | Uji 44 pertanyaan | Median 1,67 sampai 1,79 detik pada 20 sampai 25 November |

## Pekerjaan yang belum selesai

| Pekerjaan | Alasan | Tindak lanjut |
|---|---|---|
| Validasi dataset evaluasi oleh *Product Owner* (S5-T05) | Susunan dataset diubah menjadi 44 pertanyaan pada 24 November, lembar validasi baru siap setelah itu | Diperiksa *Product Owner* pada awal Sprint 6, sebelum evaluasi akhir |
| Pengukuran waktu jawab pada pagi, siang, dan malam (bagian S5-T06) | Waktu sprint dipakai untuk dokumen tambahan, dataset, dan evaluator | Dibawa ke Sprint 6 |
| Menambah dan melepas dokumen tambahan dari ruang admin (S5-T09) | Dokumen tambahan saat ini diatur dari pengaturan lokal dan sudah selalu ikut dibangun | Dibawa ke Sprint 6 |
| Pemeriksaan enam pernyataan UAT pada Tabel 3.7 (S5-T10) | Belum sempat dikerjakan | Dibawa ke Sprint 6, sebelum UAT |
| Perbandingan hosting dan estimasi biaya (S5-T11) | Belum sempat dikerjakan | Dibawa ke Sprint 6, sebelum penerapan |

## Masukan *Product Owner*

........................................................................................................................

........................................................................................................................

## Perubahan Product Backlog

| Perubahan | Alasan |
|---|---|
| Dokumen knowledge base tambahan dari *Product Owner* dimasukkan ke knowledge base | Dokumen diserahkan *Product Owner* pada awal Sprint 5 |
| Evaluator Ragas memakai Groq versi gratis, bukan OpenAI | Kredit OpenAI berbayar, keputusan Developer |
| Dataset evaluasi memakai 44 pertanyaan pengujian | Permintaan Developer agar dataset sama dengan pengujian sebelumnya |
| Hosting, pemeriksaan pernyataan UAT, dan pengelolaan dokumen tambahan dari ruang admin dipindah ke Sprint 6 | Belum selesai pada Sprint 5 |

## Pernyataan validasi

Berdasarkan pemeriksaan terhadap Increment Sprint 5 pada lembar ini, *Product Owner* menyatakan Increment tersebut:

☐ Diterima
☐ Diterima dengan catatan: ........................................................................
☐ Belum diterima, pekerjaan dikembalikan ke Product Backlog

| | |
|---|---|
| Jakarta, 26 November 2026<br>Scrum Master,<br><br><br><br>Nur Elah, S.Kom., M.T<br>NIP. {{NIP_SCRUM_MASTER_REVIEW}} | <br>Developer,<br><br><br><br>Deni Merdiansyah<br>NIM {{NIM_DEVELOPER}} |

*Dasar penyusunan: Schwaber & Sutherland (2020) untuk komponen Sprint Review. Rujukan lengkap tercantum pada laporan.*
