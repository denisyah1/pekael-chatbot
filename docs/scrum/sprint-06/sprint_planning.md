# Lembar Validasi Sprint Report 6 — Bagian A: Sprint Planning

| | |
|---|---|
| Sprint | : Sprint 6 |
| Periode Sprint | : 27 November – 3 Desember 2026 |
| *Product Owner* (validator) | : Dosen Koordinator PKL Prodi PTIK UNJ |
| Scrum Master | : Dosen pembimbing |
| Developer | : Deni Merdiansyah (NIM {{NIM_DEVELOPER}}) |

## Tujuan

Lembar ini memuat hasil *Sprint Planning* Sprint 6 untuk divalidasi oleh *Product Owner* dari sisi penerapan kepada pengguna, pengumpulan data evaluasi, dan urutan pengerjaan, sebelum Sprint 6 dikerjakan. Sesuai Scrum Guide, *Sprint backlog* terdiri atas *Sprint Goal*, item yang dipilih untuk Sprint, dan rencana pengerjaannya, ketiganya disajikan pada bagian 2 sampai 4.

## *Sprint Goal*

Menerapkan Pekael di internet melalui Railway sehingga dapat dicoba mahasiswa PTIK, menjalankan evaluasi akhir Ragas dengan dataset yang sudah divalidasi *Product Owner*, mengumpulkan UAT dari minimal 100 mahasiswa, lalu menganalisis hasil keduanya beserta keterbatasannya sebagai bahan laporan akhir.

## Item yang dipilih

| No | Item | Prioritas | Alasan dipilih pada Sprint 6 |
|---|---|---|---|
| 1 | Pemilihan hosting dan estimasi biaya (SUP-04, dibawa dari Sprint 5) | Tinggi | Penerapan dan UAT memerlukan platform yang sudah ditetapkan beserta biayanya |
| 2 | Deployment dan smoke test di lingkungan target (SUP-05) | Tinggi | Mahasiswa perlu mencoba Pekael melalui internet sebelum mengisi UAT |
| 3 | Evaluasi Ragas akhir dengan tiga metrik (SUP-06) | Tinggi | Data evaluasi penelitian dengan dataset yang sudah divalidasi |
| 4 | UAT minimal 100 responden dan analisis (SUP-07) | Tinggi | Data evaluasi penelitian dari pengguna |
| 5 | Pengelolaan dokumen tambahan dari ruang admin (lanjutan PBI-08, dibawa dari Sprint 5) | Sedang | Admin dapat menambah atau melepas dokumen *Product Owner* tanpa mengubah pengaturan lokal |

## Rencana pengerjaan (*Sprint backlog*)

| | |
|---|---|
| Masukan | : Pekael dengan pengaturan yang dibekukan pada Sprint 5, dataset evaluasi v3 yang sudah divalidasi *Product Owner*, hasil uji coba Ragas Sprint 5 |
| Alat | : Railway, Streamlit, LangChain, FAISS, Gemini `gemini-3.5-flash-lite`, Ragas dengan evaluator Groq versi gratis, kuesioner UAT |
| Prinsip | : Pengaturan jawaban tidak diubah selama pengumpulan data, kata sandi dan API key hanya disimpan di pengaturan Railway, hasil dilaporkan apa adanya |

| No | Tugas | Item terkait | Keluaran | Waktu |
|---|---|---|---|---|
| 1 | Menetapkan Railway sebagai platform, memeriksa batas paket dan menyusun estimasi biaya | 1 | Keputusan hosting dan estimasi biaya | 27 November 2026 |
| 2 | Menyiapkan berkas penerapan: lingkungan Python 3.11 dengan Tesseract, alamat dan port website, penyimpanan tetap untuk knowledge base, dan pengaturan rahasia di Railway | 2 | Berkas penerapan | 27 – 28 November 2026 |
| 3 | Menerapkan Pekael di Railway dan menguji fungsi utama: pertanyaan mahasiswa, rujukan, arahan, login admin, pembaruan dokumen, serta knowledge base tetap ada setelah dijalankan ulang | 2 | Website publik yang teruji | 28 November 2026 |
| 4 | Menambah dan melepas dokumen tambahan dari ruang admin (dibawa dari Sprint 5) | 5 | Ruang admin untuk beberapa dokumen | 28 – 29 November 2026 |
| 5 | Memeriksa enam pernyataan UAT pada Tabel 3.7 dan menyiapkan kuesioner (dibawa dari Sprint 5) | 4 | Kuesioner UAT siap disebar | 28 November 2026 |
| 6 | Mengukur waktu jawab di website publik pada pagi, siang, dan malam (dibawa dari Sprint 5) | 2 | Catatan waktu jawab | 29 November – 1 Desember 2026 |
| 7 | Menjalankan evaluasi akhir Ragas pada 38 pertanyaan dalam dua sesi, serta memeriksa 6 pertanyaan arahan dan di luar PKL secara terpisah | 3 | Nilai per pertanyaan dan rata-rata tiga metrik | 29 – 30 November 2026 |
| 8 | Menyebarkan UAT kepada mahasiswa PTIK setelah mereka mencoba Pekael, minimal 100 responden | 4 | Data UAT | 29 November – 2 Desember 2026 |
| 9 | Menghitung skor UAT dan persentase penerimaan sesuai metode proposal | 4 | Rekap UAT | 2 Desember 2026 |
| 10 | Menganalisis hasil Ragas dan UAT, kasus gagal, dan keterbatasan | 3, 4 | Bahan Bab IV | 2 – 3 Desember 2026 |
| 11 | Menyusun dokumentasi akhir: cara menjalankan, pengaturan, penerapan, evaluasi, dan keterbatasan | 1 – 5 | Dokumentasi akhir | 3 Desember 2026 |

## Increment dan kriteria selesai

| Increment | Kriteria selesai | Titik validasi |
|---|---|---|
| Pekael di Railway | Website dapat dibuka publik, pertanyaan dijawab beserta rujukan, arahan berjalan, admin dapat masuk, knowledge base tetap ada setelah dijalankan ulang, tidak ada rahasia di repository atau catatan build | *Product Owner* mencoba website pada *Sprint Review* |
| Hasil evaluasi Ragas | Nilai per pertanyaan dan rata-rata tiga metrik tersimpan bersama pengaturan yang dipakai, pertanyaan arahan dan di luar PKL dilaporkan terpisah | Peneliti memeriksa, dikonfirmasi pada *Sprint Review* |
| Hasil UAT | Minimal 100 responden mahasiswa PTIK, skor dan persentase penerimaan dihitung sesuai proposal | Dosen pembimbing |
| Dokumentasi akhir | Cara menjalankan, penerapan, evaluasi, dan keterbatasan tercatat dan dapat diulang | Dosen pembimbing |

## Peran dan keterlibatan pada Sprint 6

| Peran | Pemegang | Keterlibatan | Keluaran |
|---|---|---|---|
| *Product Owner* | Dosen koordinator PKL | Memvalidasi rencana, mencoba website, membantu penyebaran UAT kepada mahasiswa PTIK | Bukti validasi |
| Scrum Master | Dosen pembimbing | Memastikan peristiwa Scrum terlaksana, memeriksa instrumen UAT dan analisis | Konfirmasi checklist |
| Developers | Peneliti | Menerapkan Pekael, menjalankan evaluasi, mengolah UAT, dan mengisi logbook | Logbook, Increment |

## Jadwal peristiwa Sprint 6

| Peristiwa | Waktu | Pelaksana |
|---|---|---|
| *Sprint Planning* | 27 November 2026 | Peneliti, *Product Owner* |
| Pengerjaan harian (logbook) | 27 November – 3 Desember 2026 | Peneliti |
| Penyebaran UAT | 29 November – 2 Desember 2026 | Peneliti, *Product Owner* |
| *Sprint Review* | 3 Desember 2026 | Peneliti, *Product Owner*, Scrum Master |
| *Sprint Retrospective* | 3 Desember 2026 | Peneliti, Scrum Master |

## Risiko dan penanganan

| Risiko | Dampak | Penanganan |
|---|---|---|
| Kredit paket Trial Railway habis selama UAT | Website berhenti saat responden mencoba | Pemakaian dipantau setiap hari, estimasi pemakaian satu minggu jauh di bawah kredit, peningkatan ke paket Hobby disiapkan dengan persetujuan Developer |
| Kuota Gemini versi gratis (15 permintaan per menit, 500 per hari) tidak cukup bila banyak responden bertanya bersamaan | Sebagian pertanyaan mendapat pesan gangguan | UAT disebar beberapa hari, responden diminta mencoba beberapa pertanyaan, jawaban yang sama dipakai ulang, pemakaian dipantau |
| Jumlah responden kurang dari 100 dalam satu minggu | Data UAT tidak memenuhi batasan penelitian | Penyebaran dibantu *Product Owner* sejak hari ketiga, jumlah responden dipantau setiap hari |
| Kuota harian evaluator Groq | Evaluasi Ragas terhenti di tengah | Evaluasi dijalankan dua sesi berurutan dengan jawaban yang sama (D-58) |
| Knowledge base hilang saat website dijalankan ulang | Pertanyaan tidak dapat dijawab | Knowledge base disimpan di penyimpanan tetap Railway dan diuji dengan menjalankan ulang sebelum UAT |
| Alamat website berubah di tengah UAT | Tautan kuesioner tidak lagi berlaku | Satu akun dan satu alamat dipakai selama UAT |

## Pernyataan validasi

Berdasarkan kebutuhan informasi PKL di Prodi PTIK, *Sprint Planning* Sprint 6 pada lembar ini, yaitu *Sprint Goal*, item yang dipilih, rencana pengerjaan, serta Increment yang diharapkan, telah divalidasi dan dapat dilaksanakan.

| | |
|---|---|
| Jakarta, 27 November 2026<br>*Product Owner* (Dosen Koordinator PKL),<br><br><br><br>Bambang Satrio, S. Pd., M. Kom.<br>NIP. {{NIP_PRODUCT_OWNER}} | <br>Developer,<br><br><br><br>Deni Merdiansyah<br>NIM {{NIM_DEVELOPER}} |

*Dasar penyusunan: Schwaber & Sutherland (2020) untuk komponen Sprint Planning, Liu et al. (2019) dan Verwijs & Russo (2023) untuk peran perencanaan Sprint yang jelas dan umpan balik pemangku kepentingan. Rujukan lengkap tercantum pada laporan.*
