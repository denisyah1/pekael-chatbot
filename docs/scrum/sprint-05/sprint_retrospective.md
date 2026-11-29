# Lembar Validasi Sprint Report 5 — Bagian C: Sprint Retrospective

| | |
|---|---|
| Sprint | : Sprint 5 |
| Periode Sprint | : 20 – 26 November 2026 |
| Tanggal *Sprint Retrospective* | : 26 November 2026 |
| Scrum Master | : Dosen pembimbing |
| Developer | : Deni Merdiansyah (NIM {{NIM_DEVELOPER}}) |

## Tujuan

Lembar ini memuat hasil *Sprint Retrospective* Sprint 5, yaitu evaluasi cara kerja selama sprint dan rencana perbaikan untuk sprint berikutnya, untuk dikonfirmasi oleh Scrum Master.

## Yang berjalan baik

- Dokumen knowledge base tambahan dari *Product Owner* langsung dapat dipakai pada hari pertama sprint dan diuji ulang dengan seluruh pertanyaan uji.
- Setiap perubahan yang memengaruhi jawaban langsung diuji ulang dengan 44 pertanyaan (rencana perbaikan Sprint 4), sehingga kesalahan pada pertanyaan Koordinator PKL dan pembersih sapaan segera ketahuan dan diperbaiki.
- Evaluasi Ragas tetap berjalan tanpa biaya dengan mengganti evaluator ke layanan gratis.
- Setiap nilai Ragas disimpan bersama langkah penilaiannya, sehingga penyebab nilai rendah dapat dijelaskan dan dibedakan antara kesalahan Pekael dan kesalahan penilai.
- Dataset evaluasi dan lembar validasinya dibuat dari satu sumber, sehingga perubahan susunan dataset dapat diterapkan dalam satu sesi.

## Yang perlu diperbaiki

- Susunan dataset evaluasi berubah dua kali, sehingga validasi *Product Owner* belum dapat dilakukan pada sprint ini.
- Batas kuota harian layanan penilai baru diketahui saat uji coba berjalan, sehingga penilaian perlu dua sesi.
- Pekerjaan hosting dan pemeriksaan pernyataan UAT belum tersentuh, padahal keduanya diperlukan sebelum UAT.

## Hambatan dan penyebab

| Hambatan | Penyebab | Dampak pada sprint |
|---|---|---|
| Penilaian Ragas berhenti pada pertanyaan ke-18 | Kuota Groq versi gratis 200.000 token per hari, sekitar 9.400 token per pertanyaan | Penilaian dibagi dua sesi, evaluasi akhir juga perlu dua sesi |
| Jawaban penilai untuk Faithfulness sempat terpotong | Batas panjang jawaban bawaan Ragas terlalu kecil untuk model penilai yang berpikir lebih dulu | Batas dinaikkan sebelum uji coba |
| Dokumen tambahan belum memuat kontak Koordinator PKL | Isian kontak masih berupa keterangan | Kontak Koordinator PKL belum dapat ditampilkan Pekael |

## Rencana perbaikan untuk Sprint 6

| Tindakan | Penanggung jawab | Diperiksa pada |
|---|---|---|
| Menyelesaikan validasi dataset oleh *Product Owner* pada hari pertama sprint sebelum evaluasi akhir dijalankan | Developer, *Product Owner* | *Sprint Review* Sprint 6 |
| Menjadwalkan evaluasi akhir Ragas dalam dua sesi berurutan dengan pengaturan yang sudah dibekukan | Developer | *Sprint Review* Sprint 6 |
| Menetapkan hosting dan memeriksa pernyataan UAT sebelum penerapan dan penyebaran kuesioner | Developer, dosen pembimbing | *Sprint Review* Sprint 6 |

## Tindak lanjut rencana perbaikan Sprint 4

| Tindakan | Terlaksana | Catatan |
|---|---|---|
| Menjalankan uji 44 contoh pertanyaan setiap kali instruksi Gemini diubah, sebelum perubahan dipakai | ☑ | Dijalankan setelah penambahan dokumen dan setelah perbaikan pemeriksaan arahan (EXP-010, EXP-011) |
| Menyelesaikan pemeriksaan label daftar topik bersama penyusunan dataset evaluasi pada awal sprint | ☑ | Halaman sumber setiap pertanyaan diperiksa dan dicatat di dataset evaluasi |
| Mengukur waktu jawab pada beberapa waktu berbeda (pagi, siang, malam) sebagai bahan keputusan model berbayar | ☐ | Waktu jawab tercatat pada setiap uji, pengukuran pada pagi, siang, dan malam dibawa ke Sprint 6 |

## Checklist akhir Sprint

| Butir | Status |
|---|---|
| *Sprint Planning* terlaksana dan divalidasi *Product Owner* | ☑ |
| Logbook diisi setiap hari kerja aktif | ☑ |
| *Sprint Review* terlaksana dan Increment divalidasi *Product Owner* | ☑ |
| *Sprint Retrospective* terlaksana | ☑ |
| Product Backlog diperbarui | ☑ |

## Konfirmasi Scrum Master

Berdasarkan checklist di atas, peristiwa Scrum pada Sprint 5 telah terlaksana sesuai rencana.

| | |
|---|---|
| Jakarta, 26 November 2026<br>Scrum Master,<br><br><br><br>Dr. Widodo, M. Kom.<br>NIP. {{NIP_SCRUM_MASTER_RETRO}} | <br>Developer,<br><br><br><br>Deni Merdiansyah<br>NIM {{NIM_DEVELOPER}} |

*Dasar penyusunan: Schwaber & Sutherland (2020) untuk komponen Sprint Retrospective. Rujukan lengkap tercantum pada laporan.*
