# Materi Bimbingan Akhir Sprint 5

| | |
|---|---|
| Sprint | : Sprint 5 (20 – 26 November 2026), validasi ahli dan revisi |
| Peserta | : *Product Owner*, Scrum Master, Developer |
| Agenda | : *Sprint Review*, *Sprint Retrospective*, validasi dataset evaluasi, penjelasan evaluasi Ragas |

## Ringkasan Sprint 5 dalam satu tabel

| Hasil | Angka |
|---|---|
| Dokumen knowledge base | Buku Pedoman (19 halaman) + dokumen tambahan *Product Owner* (8 halaman), 61 potongan teks |
| Uji 44 pertanyaan | 36 dari 36 pertanyaan dalam cakupan dijawab, 3 pertanyaan di luar PKL ditolak |
| Dataset evaluasi | 44 pertanyaan, 38 dengan jawaban acuan, menunggu validasi *Product Owner* |
| Uji coba Ragas (36 pertanyaan) | Faithfulness 0,93, Answer Relevancy 0,90, Context Recall 0,97 |
| Waktu jawab | Median sekitar 1,7 detik |
| Pengujian otomatis | 351 lulus, 0 gagal |

## Urutan penyampaian

1. **Dokumen tambahan dari *Product Owner* sudah masuk.** Pekael kini menjawab dari dua dokumen dan rujukan menyebut nama dokumen serta halamannya. Pertanyaan yang dulu tidak terjawab (rumus nilai akhir, Koordinator PKL, margin dan huruf laporan) kini terjawab.
2. **Evaluator Ragas diganti dari OpenAI ke Groq.** OpenAI memerlukan kredit berbayar, Groq versi gratis dapat dipakai tanpa biaya. Metrik penelitian tetap tiga metrik yang sama. Penilai berbeda dari model yang menjawab, sehingga Pekael tidak menilai dirinya sendiri.
3. **Dataset evaluasi 44 pertanyaan.** Isinya sama dengan pertanyaan yang diujikan sejak Sprint 3. Ketiga metrik Ragas dihitung pada pertanyaan yang punya jawaban acuan, pertanyaan yang diarahkan dan pertanyaan di luar PKL diperiksa dari statusnya.
4. **Hasil uji coba Ragas** beserta contoh satu pertanyaan per metrik (bagian cara menjalankan dan alur satu pertanyaan).
5. **Temuan uji coba yang dilaporkan apa adanya**: kalimat basa-basi menurunkan Faithfulness, penilai dapat salah tafsir, dua pertanyaan kurang lengkap karena halaman yang diperlukan tidak ditemukan, dan bahasa tebakan pertanyaan penilai memengaruhi Answer Relevancy. Pengaturan tidak diubah berdasarkan nilai ini dan dibekukan untuk evaluasi akhir.
6. **Pekerjaan yang dibawa ke Sprint 6**: validasi dataset, hosting, pemeriksaan pernyataan UAT, pengukuran waktu jawab pagi, siang, malam, dan pengelolaan dokumen tambahan dari ruang admin.

## Yang perlu dimintakan pada bimbingan

| No | Permintaan | Kepada |
|---|---|---|
| 1 | Pemeriksaan dan tanda tangan lembar validasi dataset evaluasi (44 pertanyaan) | *Product Owner* |
| 2 | Keputusan versi sistematika laporan yang dipakai sebagai jawaban acuan E4 (tiga versi di Buku Pedoman, versi Bab I sampai V di dokumen tambahan) | *Product Owner* |
| 3 | Konfirmasi jawaban acuan yang berasal dari praktik PTIK di dokumen tambahan: no. 19, 20, 21 | *Product Owner* |
| 4 | Kontak Koordinator PKL yang boleh ditampilkan (di dokumen tambahan masih berupa keterangan) | *Product Owner* |
| 5 | Persetujuan penggantian evaluator dari OpenAI ke Groq, karena spec dan proposal menyebut OpenAI | Dosen pembimbing |
| 6 | Persetujuan evaluasi akhir dijalankan dalam dua sesi karena kuota harian layanan gratis | Dosen pembimbing |
| 7 | Validasi *Sprint Review* (status *Sprint Goal* dan Increment) dan konfirmasi checklist *Sprint Retrospective* | Scrum Master |

## Cara menjalankan Ragas, langkah demi langkah

**Persiapan (sekali saja)**

1. Isi pengaturan lokal `.env`: `GEMINI_API_KEY` untuk Pekael dan embedding, `GROQ_API_KEY` untuk penilai, `GROQ_EVAL_MODEL=openai/gpt-oss-120b`.
2. Pastikan knowledge base sudah dibangun (`scripts\build_knowledge_base.py`).
3. Buat dataset dari jawaban acuan yang sudah divalidasi: `scripts\build_ground_truth.py`. Hasilnya `data\evaluation\ground_truth.jsonl`.
4. Uji bahwa ketiga metrik berjalan dengan satu contoh fiktif: `scripts\smoke_test_ragas.py`.

**Menjalankan evaluasi**

5. Buka PowerShell di folder proyek lalu jalankan:

   `.\.venv\Scripts\python.exe scripts\run_ragas_evaluation.py --experiment EXP-012 --scope uji36 --pause 20`

   Arti pilihannya: `--experiment` nama folder hasil, `--scope uji36` 36 pertanyaan uji (`pkl` untuk 38 pertanyaan), `--pause 20` jeda 20 detik antarpertanyaan agar tidak melewati batas 8.000 token per menit.
6. Terminal menampilkan satu baris per pertanyaan, misalnya `[14/36] 14 answered faith 0.500 answe 0.897 conte 1.000`.
7. Bila kuota harian Groq (200.000 token, sekitar 21 pertanyaan) habis, skrip berhenti sendiri. Esok harinya jalankan perintah yang sama dengan tambahan `--resume`. Pertanyaan yang sudah dinilai tidak diulang, dan jawaban Pekael yang sudah tersimpan dipakai kembali sehingga yang dinilai tetap sama.

**Membaca hasil** (folder `data\evaluation\results\EXP-012\`)

8. `summary.json`: rata-rata, median, dan nilai terendah tiap metrik, beserta model, versi paket, dan pengaturan yang dipakai.
9. `scores.csv`: nilai tiap pertanyaan, dapat dibuka dengan Excel.
10. `rows.jsonl`: seluruh langkah penilaian tiap pertanyaan (pernyataan, alasan penilai, tebakan pertanyaan, kemiripan), dipakai untuk memeriksa nilai rendah secara manual.

## Alur satu pertanyaan, dari pertanyaan sampai tiga nilai

Contoh: pertanyaan no. 14, **"Apa syarat tambahan kalau PKL di luar negeri?"**

### Tahap A: Pekael menjawab (sama seperti saat dipakai mahasiswa)

| Langkah | Yang terjadi | Hasil pada contoh |
|---|---|---|
| 1. Periksa pertanyaan | Pertanyaan tidak kosong dan tidak lebih dari 500 karakter | Lolos |
| 2. Cari potongan teks | Pertanyaan diubah menjadi vektor oleh Gemini lalu dicari 4 potongan terdekat di FAISS | Buku Pedoman hlm. 11, dokumen tambahan hlm. 1, 2, dan 1 |
| 3. Periksa kedekatan | Potongan terdekat harus berjarak paling jauh 0,64 | Jarak 0,455, lolos |
| 4. Susun instruksi | Pertanyaan, 4 potongan, dan aturan menjawab digabung | — |
| 5. Gemini menjawab | Gemini menulis jawaban dan nomor potongan yang dipakai | "…syarat tambahannya: memperoleh izin orang tua…" |
| 6. Periksa rujukan | Rujukan diambil dari potongan yang benar-benar dipakai | Buku Pedoman hlm. 11, dokumen tambahan hlm. 1 |

Yang disimpan untuk penilaian: pertanyaan, jawaban Pekael, 4 potongan teks (konteks), dan jawaban acuan dari dataset.

### Tahap B: penilai menghitung tiga metrik

**Faithfulness: apakah Pekael mengarang?**

| Masukan | Proses | Keluaran |
|---|---|---|
| Jawaban Pekael + 4 potongan | (1) Penilai memecah jawaban menjadi pernyataan tunggal. (2) Penilai memeriksa setiap pernyataan, tertulis di potongan atau tidak, beserta alasannya | 4 pernyataan, 2 didukung |

Rumus: pernyataan yang didukung ÷ semua pernyataan = 2 ÷ 4 = **0,50**. Dua pernyataan yang tidak didukung adalah kalimat pengantar "Berikut adalah syarat tambahan" dan penutup "Semoga informasi ini membantu". Panggilan penilai: 2 kali.

**Answer Relevancy: apakah jawaban menjawab pertanyaannya?**

| Masukan | Proses | Keluaran |
|---|---|---|
| Pertanyaan + jawaban Pekael | (1) Penilai membaca jawaban saja lalu menebak pertanyaannya, tiga kali. (2) Gemini mengubah pertanyaan asli dan ketiga tebakan menjadi vektor. (3) Kemiripan arah vektor dihitung (*cosine similarity*). (4) Bila ketiga tebakan menyatakan jawaban mengelak, nilai menjadi 0 | Kemiripan 0,951, 0,951, dan 0,790 (tebakan ketiga berbahasa Inggris) |

Rumus: rata-rata kemiripan = (0,951 + 0,951 + 0,790) ÷ 3 = **0,90**. Panggilan penilai: 3 kali, ditambah embedding Gemini.

**Context Recall: apakah potongan yang ditemukan sudah lengkap?**

| Masukan | Proses | Keluaran |
|---|---|---|
| Jawaban acuan + 4 potongan | (1) Penilai memecah jawaban acuan menjadi pernyataan. (2) Penilai memeriksa setiap pernyataan, ada di potongan atau tidak | 1 pernyataan, 1 ditemukan |

Rumus: pernyataan acuan yang ditemukan ÷ semua pernyataan acuan = 1 ÷ 1 = **1,00**. Panggilan penilai: 1 kali.

### Ringkasan alur

| Metrik | Membandingkan | Menilai bagian Pekael | Contoh no. 14 |
|---|---|---|---|
| Faithfulness | Jawaban dengan potongan teks | Tahap menjawab (langkah 5) | 0,50 |
| Answer Relevancy | Jawaban dengan pertanyaan | Tahap menjawab (langkah 5) | 0,90 |
| Context Recall | Jawaban acuan dengan potongan teks | Tahap mencari (langkah 2) | 1,00 |

Satu pertanyaan memerlukan sekitar 6 panggilan penilai dan sekitar 9.400 token, dengan waktu penilaian sekitar 30 sampai 50 detik termasuk menunggu batas token per menit.

## Antisipasi pertanyaan pembimbing

| Pertanyaan | Jawaban singkat |
|---|---|
| Kenapa tidak memakai OpenAI seperti di proposal? | Akun OpenAI memerlukan kredit berbayar dan saldonya kosong sejak Setup. Groq gratis dan menjalankan metrik Ragas yang sama. Penggantian dicatat sebagai keputusan D-52 |
| Kenapa penilai berbeda dari model yang menjawab? | Agar Pekael tidak menilai jawabannya sendiri. Pekael memakai Gemini, penilai memakai `gpt-oss-120b` di Groq |
| Apakah sah dinilai dalam dua sesi? | Ya. Jawaban Pekael yang dinilai sama, model penilai dan pengaturannya sama. Yang dipisah hanya waktu penilaiannya |
| Kenapa nilai rendah tidak diperbaiki? | Hasil dilaporkan apa adanya. Pengaturan dibekukan sebelum evaluasi akhir agar nilai tidak disesuaikan dengan hasil (D-59) |
| Apakah nilai 0,33 berarti Pekael salah? | Tidak selalu. Pada no. 15 jawabannya sesuai buku, penilai yang salah membaca. Karena itu setiap nilai rendah diperiksa manual |
| Kenapa Answer Relevancy tidak pernah 1? | Metrik ini membandingkan kemiripan makna dua kalimat yang susunan katanya berbeda, dan sebagian tebakan penilai berbahasa Inggris (rata-rata 0,84 dibanding 0,96 untuk bahasa Indonesia) |
| Berapa nilai minimal yang dianggap baik? | Proposal tidak menetapkan nilai minimal. Nilai dilaporkan apa adanya beserta keterbatasannya |
| Apakah ini hasil akhir penelitian? | Belum. Ini uji coba. Evaluasi akhir dijalankan pada Sprint 6 dengan dataset yang sudah divalidasi *Product Owner* |

## Dokumen yang dibawa

| Dokumen | Keperluan |
|---|---|
| Sprint Review Sprint 5 | Validasi Scrum Master |
| Sprint Retrospective Sprint 5 | Konfirmasi Scrum Master |
| Lembar Validasi Dataset Evaluasi | Diperiksa dan ditandatangani *Product Owner* |
| Laporan Uji Coba Evaluasi Ragas | Bahan penjelasan hasil |
| Product Backlog Utama | Acuan item yang dikerjakan |
