# Lembar Validasi Sprint Report 6 — Bagian C: Sprint Retrospective

| | |
|---|---|
| Sprint | : Sprint 6 |
| Periode Sprint | : 27 November – 3 Desember 2026 |
| Tanggal *Sprint Retrospective* | : 3 Desember 2026 |
| Scrum Master | : Dosen pembimbing |
| Developer | : Deni Merdiansyah (NIM {{NIM_DEVELOPER}}) |

## Tujuan

Lembar ini memuat hasil *Sprint Retrospective* Sprint 6, sprint terakhir pengembangan Pekael, yaitu evaluasi cara kerja selama sprint dan pelajaran untuk keseluruhan pengembangan, untuk dikonfirmasi oleh Scrum Master.

## Yang berjalan baik

- Validasi dataset oleh *Product Owner* selesai pada hari pertama sprint, sesuai rencana perbaikan Sprint 5.
- Biaya hosting diperkirakan dari pemakaian memori yang diukur langsung, sehingga paket Railway dipilih dengan dasar angka.
- Knowledge base dipindahkan ke server tanpa membangun ulang, sehingga isi yang dipakai responden UAT sama dengan yang dievaluasi.
- Kesalahan pengaturan pada penerapan pertama cepat ditelusuri, dan website kini mencatat pengaturan yang belum terisi tanpa menampilkan nilainya.
- Kuesioner UAT memakai enam pernyataan proposal apa adanya, tanpa meminta nama, NIM, atau email responden.

## Yang perlu diperbaiki

- Penerapan, evaluasi akhir, dan UAT berlangsung dalam satu minggu yang sama, sehingga sebagian pekerjaan tidak sempat dicatat di logbook setiap hari.
- Pengaturan di layanan hosting perlu diperiksa langsung setelah ditempel, karena perubahan baru berlaku setelah diterapkan.
- Pengelolaan dokumen tambahan dari ruang admin tidak selesai sampai akhir pengembangan.

## Hambatan dan penyebab

| Hambatan | Penyebab | Dampak pada sprint |
|---|---|---|
| Login admin nonaktif pada penerapan pertama | Pengaturan akun admin belum diterapkan pada layanan Railway | Penerapan tertunda sampai pengaturan diterapkan ulang |
| Kuota layanan gratis (Gemini 500 pertanyaan per hari, Groq 200.000 token per hari) | Seluruh layanan memakai versi gratis | UAT disebar bertahap dan evaluasi Ragas dibagi dua sesi |
| Docker tidak berjalan di laptop | Docker Desktop tidak aktif | Image pertama kali dibangun langsung di Railway |

## Pelajaran untuk keseluruhan pengembangan

| Pelajaran | Penerapan |
|---|---|
| Masukan *Product Owner* dan dosen pembimbing paling efektif bila langsung diuji ulang dengan pertanyaan yang sama | Uji 44 pertanyaan setelah setiap perubahan sejak Sprint 3 |
| Keputusan yang memengaruhi hasil penelitian perlu dibekukan sebelum data dikumpulkan | Pengaturan dibekukan pada Sprint 5 sebelum evaluasi akhir dan UAT |
| Layanan gratis cukup untuk penelitian ini bila kuotanya dihitung lebih dulu | Evaluasi dan UAT dijadwalkan mengikuti kuota harian |

## Tindak lanjut rencana perbaikan Sprint 5

| Tindakan | Terlaksana | Catatan |
|---|---|---|
| Menyelesaikan validasi dataset oleh *Product Owner* pada hari pertama sprint sebelum evaluasi akhir dijalankan | ☑ | Dataset v3 tervalidasi dan tercatat pada logbook 27 November |
| Menjadwalkan evaluasi akhir Ragas dalam dua sesi berurutan dengan pengaturan yang sudah dibekukan | ☑ | Skrip evaluasi dapat dilanjutkan dengan jawaban yang sama setelah kuota pulih |
| Menetapkan hosting dan memeriksa pernyataan UAT sebelum penerapan dan penyebaran kuesioner | ☑ | Railway (D-61) dan kuesioner enam pernyataan (D-63) |

## Checklist akhir Sprint

| Butir | Status |
|---|---|
| *Sprint Planning* terlaksana dan divalidasi *Product Owner* | ☑ |
| Logbook diisi setiap hari kerja aktif | ☑ |
| *Sprint Review* terlaksana dan Increment divalidasi *Product Owner* | ☑ |
| *Sprint Retrospective* terlaksana | ☑ |
| Product Backlog diperbarui | ☑ |

## Konfirmasi Scrum Master

Berdasarkan checklist di atas, peristiwa Scrum pada Sprint 6 telah terlaksana sesuai rencana.

| | |
|---|---|
| Jakarta, 3 Desember 2026<br>Scrum Master,<br><br><br><br>Dr. Widodo, M. Kom.<br>NIP. {{NIP_SCRUM_MASTER_RETRO}} | <br>Developer,<br><br><br><br>Deni Merdiansyah<br>NIM {{NIM_DEVELOPER}} |

*Dasar penyusunan: Schwaber & Sutherland (2020) untuk komponen Sprint Retrospective. Rujukan lengkap tercantum pada laporan.*
