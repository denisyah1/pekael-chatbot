# Kuesioner User Acceptance Testing (UAT) Pekael

| | |
|---|---|
| Sistem yang diuji | : Pekael, chatbot layanan informasi Praktik Kerja Lapangan (PKL) Prodi PTIK UNJ |
| Responden | : Mahasiswa aktif PTIK UNJ yang akan melaksanakan PKL (angkatan 2024 dan sebagian angkatan 2025) |
| Target | : Minimal 100 responden |
| Media | : Google Form, diisi setelah responden mencoba Pekael |
| Skala | : Likert 5 poin |
| Jumlah pernyataan | : 6 (3 pengujian kinerja, 3 pengujian kepuasan pengguna) |

## Teks pembuka formulir

Bagian ini disalin ke judul dan deskripsi Google Form.

**Judul:** Kuesioner Uji Penerimaan Pengguna Chatbot Pekael

**Deskripsi:**

> Halo, terima kasih sudah bersedia mengisi kuesioner ini.
>
> Kuesioner ini merupakan bagian dari penelitian skripsi tentang Pekael, chatbot layanan informasi PKL untuk mahasiswa Prodi PTIK UNJ. Pengisian memerlukan sekitar 5 menit.
>
> Sebelum mengisi, silakan buka Pekael di tautan berikut dan ajukan minimal tiga pertanyaan seputar PKL, misalnya tentang syarat, lama pelaksanaan, penilaian, atau penulisan laporan:
> **[tautan Pekael]**
>
> Jawaban Anda hanya dipakai untuk keperluan penelitian dan dianalisis secara keseluruhan. Kuesioner ini tidak meminta nama, NIM, atau alamat email.

## Pertanyaan penyaring

Pertanyaan ini memastikan responden sesuai kriteria penelitian. Keduanya wajib diisi dan tidak dihitung dalam skor.

| No | Pertanyaan | Pilihan jawaban |
|---|---|---|
| A1 | Apakah Anda mahasiswa aktif Prodi Pendidikan Teknik Informatika dan Komputer (PTIK) UNJ? | Ya · Tidak |
| A2 | Angkatan Anda | 2024 · 2025 · Lainnya |
| A3 | Apakah Anda sudah mencoba mengajukan pertanyaan kepada Pekael sebelum mengisi kuesioner ini? | Sudah · Belum |

Responden yang menjawab "Tidak" pada A1 atau "Belum" pada A3 tidak dihitung dalam analisis.

## Pernyataan UAT

**Petunjuk untuk responden:** Pilih satu jawaban yang paling sesuai dengan pengalaman Anda setelah mencoba Pekael.

| Jawaban | Skor |
|---|---|
| Sangat Setuju (SS) | 5 |
| Setuju (S) | 4 |
| Ragu-ragu (RR) | 3 |
| Tidak Setuju (TS) | 2 |
| Sangat Tidak Setuju (STS) | 1 |

| No | Kategori | Pernyataan | SS | S | RR | TS | STS |
|---|---|---|---|---|---|---|---|
| 1 | Pengujian Kinerja | Sistem chatbot Pekael memberikan jawaban dengan cepat (< 5 detik) | ☐ | ☐ | ☐ | ☐ | ☐ |
| 2 | Pengujian Kinerja | Jawaban yang diberikan sesuai dengan pertanyaan yang diajukan | ☐ | ☐ | ☐ | ☐ | ☐ |
| 3 | Pengujian Kinerja | Sistem menampilkan rujukan sumber dokumen yang jelas pada setiap jawaban | ☐ | ☐ | ☐ | ☐ | ☐ |
| 4 | Pengujian Kepuasan Pengguna | Antarmuka chatbot Pekael mudah digunakan | ☐ | ☐ | ☐ | ☐ | ☐ |
| 5 | Pengujian Kepuasan Pengguna | Saya terbantu dalam mencari informasi PKL dengan adanya chatbot Pekael | ☐ | ☐ | ☐ | ☐ | ☐ |
| 6 | Pengujian Kepuasan Pengguna | Saya akan merekomendasikan chatbot Pekael kepada mahasiswa lain | ☐ | ☐ | ☐ | ☐ | ☐ |

## Masukan (tidak wajib, tidak dihitung dalam skor)

| No | Pertanyaan | Bentuk jawaban |
|---|---|---|
| B1 | Kritik atau saran untuk Pekael | Paragraf, tidak wajib |

Masukan ini dipakai untuk analisis hubungan hasil Ragas dengan pengalaman pengguna, bukan sebagai butir penilaian.

## Cara membuat di Google Form

1. Buka forms.google.com, pilih formulir kosong, lalu isi judul dan deskripsi dari bagian Teks pembuka formulir. Ganti **[tautan Pekael]** dengan alamat Railway.
2. Buka **Setelan → Respons**:
   - **Kumpulkan alamat email**: Jangan kumpulkan.
   - **Batasi ke 1 respons**: Aktif. Responden harus masuk akun Google agar satu orang hanya mengisi sekali, tetapi alamat emailnya tidak terlihat oleh peneliti.
   - **Izinkan pengeditan respons**: Nonaktif.
3. Tambahkan **Bagian (Section)** "Pertanyaan penyaring" berisi A1 sampai A3 sebagai **Pilihan ganda**, semua **Wajib**.
4. Pada A1, pilih menu titik tiga → **Buka bagian berdasarkan jawaban**. Jawaban "Tidak" diarahkan ke **Kirim formulir**, jawaban "Ya" ke bagian berikutnya. Lakukan hal yang sama pada A3 untuk jawaban "Belum".
5. Tambahkan bagian "Pernyataan UAT". Buat setiap pernyataan 1 sampai 6 sebagai satu pertanyaan **Pilihan ganda** yang **Wajib**, dengan lima pilihan berurutan sama di semua butir:
   - Sangat Setuju
   - Setuju
   - Ragu-ragu
   - Tidak Setuju
   - Sangat Tidak Setuju

   Pilihan ganda per butir lebih mudah dibaca di ponsel dibanding kisi pilihan ganda, dan setiap butir menjadi satu kolom tersendiri di Google Sheets. Tulis nomor dan kategori di depan pernyataan, misalnya "1. (Kinerja) Sistem chatbot Pekael memberikan jawaban dengan cepat (< 5 detik)".
6. Tambahkan bagian "Masukan" berisi B1 sebagai **Paragraf**, tidak wajib.
7. Buka tab **Respons → Tautkan ke Spreadsheet** agar jawaban tersimpan di Google Sheets.
8. Uji formulir dengan **Pratinjau** (ikon mata) di laptop dan ponsel, kirim satu jawaban uji, lalu hapus jawaban uji itu dari tab Respons dan baris Spreadsheet sebelum formulir disebar.
9. Bagikan dengan tombol **Kirim → ikon tautan → Persingkat URL**.

## Cara menghitung skor UAT

Rumus sesuai proposal:

**Persentase penerimaan = (skor total yang diperoleh ÷ skor maksimum) × 100%**

**Skor maksimum = jumlah responden × jumlah pernyataan × 5**

Langkah di Google Sheets:

1. Saring baris responden yang menjawab "Ya" pada A1 dan "Sudah" pada A3. Hanya baris ini yang dihitung.
2. Ubah setiap jawaban menjadi angka di kolom baru, misalnya untuk jawaban di sel D2:
   `=SWITCH(D2, "Sangat Setuju", 5, "Setuju", 4, "Ragu-ragu", 3, "Tidak Setuju", 2, "Sangat Tidak Setuju", 1)`
3. Jumlahkan seluruh skor angka keenam butir dari semua responden yang dihitung, itulah skor total.
4. Hitung skor maksimum: jumlah responden × 6 × 5.
5. Hitung persentase penerimaan keseluruhan. Untuk tiap kategori dipakai 3 butir, sehingga skor maksimum kategori adalah jumlah responden × 3 × 5.

Interpretasi sesuai proposal:

| Persentase | Kategori |
|---|---|
| 0 – 20% | Sangat Lemah |
| 21 – 40% | Lemah |
| 41 – 60% | Cukup |
| 61 – 80% | Kuat |
| 81 – 100% | Sangat Kuat |

Aturan pembulatan yang diusulkan: persentase dibulatkan dua angka di belakang koma, lalu batas atas setiap kategori dibaca inklusif (misalnya 80,00% termasuk Kuat dan 80,01% termasuk Sangat Kuat). Aturan ini perlu dikonfirmasi dosen pembimbing sebelum data dianalisis.

**Contoh perhitungan (bukan data penelitian):** 100 responden, skor total 2.460. Skor maksimum = 100 × 6 × 5 = 3.000. Persentase = 2.460 ÷ 3.000 × 100% = 82,00%, termasuk kategori Sangat Kuat.

## Catatan pelaksanaan

- Pastikan Pekael di Railway sudah diuji dan knowledge base terpasang sebelum tautan formulir disebar.
- Kuota Gemini versi gratis 500 pertanyaan per hari dan 15 per menit. Sebar formulir bertahap selama beberapa hari dan minta responden mencoba sekitar tiga pertanyaan.
- Data jawaban di Google Sheets adalah data responden, tidak disimpan di repository.
- Enam pernyataan ini mengikuti tabel instrumen proposal. Narasi proposal menyebut lima sampai tujuh butir per kategori, sehingga penggunaan tiga butir per kategori perlu dikonfirmasi dosen pembimbing sebelum formulir disebar.
