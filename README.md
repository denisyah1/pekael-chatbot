# Pekael

Chatbot berbasis Retrieval-Augmented Generation (RAG) menggunakan LangChain untuk layanan informasi Praktik Kerja Lapangan (PKL) mahasiswa Prodi Pendidikan Teknik Informatika dan Komputer (PTIK), Universitas Negeri Jakarta.

Pekael menjawab pertanyaan mahasiswa **hanya** berdasarkan buku panduan PKL resmi yang telah divalidasi, dan menampilkan rujukan halaman sumber pada setiap jawaban berbasis dokumen.

| Komponen | Teknologi |
|---|---|
| Bahasa | Python 3.11 |
| Framework RAG | LangChain |
| Model generatif | Google Gemini API |
| Embedding | `gemini-embedding-001` |
| Vector store | FAISS (`IndexFlatL2`, CPU) |
| Ekstraksi PDF / OCR | PyMuPDF / Tesseract OCR |
| Antarmuka | Streamlit |
| Evaluasi | Ragas (Faithfulness, Answer Relevancy, Context Recall) + UAT |

> **Status:** fase Setup. Pipeline RAG dan UI dibangun bertahap pada Sprint 1–6 (lihat [`docs/scrum/`](docs/scrum/README.md)).

## Prasyarat (Windows)

1. **Python 3.11 64-bit**

   ```powershell
   winget install --id Python.Python.3.11 --exact --scope user
   py -0p   # pastikan 3.11 terdaftar
   ```

2. **Tesseract OCR** (dipakai hanya saat membangun knowledge base dari halaman PDF hasil scan)

   ```powershell
   winget install --id UB-Mannheim.TesseractOCR --exact
   ```

   Installer bawaan hanya berisi bahasa Inggris. Tambahkan bahasa Indonesia: unduh [`ind.traineddata`](https://github.com/tesseract-ocr/tessdata/raw/main/ind.traineddata) lalu salin ke `C:\Program Files\Tesseract-OCR\tessdata\` (memerlukan izin administrator). Periksa hasilnya:

   ```powershell
   & "C:\Program Files\Tesseract-OCR\tesseract.exe" --list-langs   # harus memuat eng dan ind
   ```

   Paket Python `pytesseract` **tidak** memasang executable ini. Jika `tesseract` tidak ada di PATH, isi `TESSERACT_CMD` di `.env`.

## Instalasi

```powershell
git clone https://github.com/denisyah1/pekael-chatbot.git
cd pekael-chatbot
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt -e .
```

- `requirements.txt`: dependency runtime yang dipin.
- `requirements-dev.txt`: runtime + pytest.
- `requirements-eval.txt`: runtime + Ragas dan klien `openai` (dipakai untuk API Groq yang kompatibel dengan OpenAI), khusus skrip evaluasi (tidak diperlukan chatbot maupun deployment):
  `pip install -r requirements-eval.txt`
- `requirements-lock.txt`: seluruh dependency transitif lingkungan pengembangan (dev + eval) hasil `pip freeze`, untuk reproduksi persis:
  `pip install -r requirements-lock.txt -e .`

**FAISS:** `faiss-cpu` terpasang langsung dari pip pada Windows 11 + Python 3.11. Conda/Miniforge hanya diperlukan bila instalasi pip gagal di mesin lain.

## Konfigurasi

```powershell
Copy-Item .env.example .env
```

Isi `.env` dengan nilai asli. File ini di-ignore oleh Git dan **tidak boleh** di-commit.

| Variabel | Keterangan |
|---|---|
| `GEMINI_API_KEY` | Wajib untuk menjawab pertanyaan |
| `ADMIN_USERNAME`, `ADMIN_PASSWORD` | Satu akun admin; login admin nonaktif bila kosong |
| `KNOWLEDGE_BASE_PATH`, `KNOWLEDGE_BASE_PAGES` | Buku pedoman dan halaman yang disetujui Product Owner |
| `KNOWLEDGE_BASE_EXTRA_PATHS` | Dokumen tambahan dari Product Owner, dipisah koma, dipakai seluruh halamannya |
| `GROQ_API_KEY`, `GROQ_EVAL_MODEL` | Hanya untuk skrip evaluasi Ragas (Groq versi gratis, key dari console.groq.com), tidak dibutuhkan chatbot |
| `TESSERACT_CMD` | Contoh: `C:\Program Files\Tesseract-OCR\tesseract.exe` |
| `CHUNK_SIZE`, `CHUNK_OVERLAP`, `RETRIEVAL_K`, `RETRIEVAL_MAX_L2_DISTANCE` | Parameter eksperimen; perubahan dicatat di [`docs/experiment_log.md`](docs/experiment_log.md) |

Nilai kosong atau yang masih berawalan `replace_with_` dianggap belum diisi. Pada hosting, isi variabel yang sama melalui secrets manager platform.

## Menjalankan Pekael

Bangun knowledge base sekali (dan setiap kali buku pedoman, dokumen tambahan, atau pengaturan potongan berubah):

```powershell
.\.venv\Scripts\python.exe scripts\build_knowledge_base.py
```

Jalankan website secara lokal, lalu buka http://localhost:8501:

```powershell
.\.venv\Scripts\streamlit.exe run app.py
```

Ruang admin ada di http://localhost:8501/admin. Akun dibaca dari `ADMIN_USERNAME` dan `ADMIN_PASSWORD` di `.env`, login nonaktif bila keduanya kosong.

Hentikan dengan `Ctrl+C`. Tanpa website, pertanyaan dapat diajukan dari terminal dengan `scripts\ask.py "pertanyaan"`.

## Perlindungan Secret

Aktifkan hook pre-commit sekali setiap clone:

```powershell
git config core.hooksPath .githooks
```

Hook menjalankan `scripts/check_secrets.py` dan memblokir commit yang memuat file `.env` atau pola API key/password. Pemindaian manual seluruh repo:

```powershell
.\.venv\Scripts\python.exe scripts\check_secrets.py --all
```

Jika sebuah key pernah ter-commit atau terkirim ke tempat lain, anggap sudah bocor: revoke dan buat key baru.

## Pengujian

```powershell
.\.venv\Scripts\python.exe -m pytest
```

Test rutin tidak memanggil API eksternal (memakai embedding palsu/mock). Test yang ditandai `live` dilewati secara default.

Uji model Gemini dengan API sungguhan dijalankan manual (3 panggilan kecil, tanpa retry):

```powershell
.\.venv\Scripts\python.exe scripts\smoke_test_models.py
```

Uji ketiga metrik Ragas (evaluator Groq versi gratis dan embedding Gemini, satu sampel fiktif):

```powershell
.\.venv\Scripts\python.exe scripts\smoke_test_ragas.py
```

Evaluasi Ragas pada dataset (`data/evaluation/ground_truth.jsonl`, dibuat `scripts/build_ground_truth.py`). Kuota gratis Groq cukup untuk sekitar 21 pertanyaan per hari, lanjutkan dengan `--resume`:

```powershell
.\.venv\Scripts\python.exe scripts
un_ragas_evaluation.py --experiment EXP-012 --scope uji36 --pause 20 [--resume]
```

### Penerapan di Railway

Langkah lengkap di [`docs/technical/deployment_railway.md`](docs/technical/deployment_railway.md). Ringkasnya: buat daftar variabel (`scriptsailway_variables.py`), kemas knowledge base (`scripts\export_kb_bundle.py`), deploy repository dari Railway dengan volume di `/app/data`, lalu pasang paket knowledge base dari ruang admin (Riwayat versi).

Hasil smoke test dicatat di [`docs/technical/smoke_tests.md`](docs/technical/smoke_tests.md).

## Ekspor Dokumen ke Word/PDF

Dokumen Scrum (`docs/scrum/`) dapat diekspor menjadi Word dan PDF dengan format laporan yang seragam (logo UNJ, judul penelitian, Times New Roman, A4). Prasyarat: [pandoc](https://pandoc.org) (`winget install --id JohnMacFarlane.Pandoc --exact`), dan Microsoft Word untuk PDF.

```powershell
.\.venv\Scripts\python.exe scripts\export_docs.py              # semua dokumen Scrum → docs/export/
.\.venv\Scripts\python.exe scripts\export_docs.py --sprint 1   # hanya Sprint 1
.\.venv\Scripts\python.exe scripts\export_docs.py --pdf        # sekaligus PDF
```

NIM dan NIP pada lembar validasi diambil dari `NIM_DEVELOPER` dan `NIP_PRODUCT_OWNER` di `.env`, sehingga tidak tersimpan di repository. Template tampilan ada di `docs/templates/reference.docx` dan dapat dibangun ulang dari template Word dengan `--build-reference <file.docx>`.

## Struktur

```text
app.py                  # UI Streamlit (Sprint 4)
src/pekael/
  config/               # AppConfig, AppConfigurator, logging
  core/                 # ChatbotManager, Chain, prompts, schemas
  models/               # GeminiModel
  loaders/              # BaseLoader, PDFLoader, DocumentLoaderFactory
  splitters/            # BaseSplitter, RecursiveCharacterSplitter, DocumentSplitterFactory
  vectorstores/         # BaseVectorStore, FaissVectorStore, VectorStoreFactory
  services/             # OCR, admin auth, pengelolaan sumber
  evaluation/           # dataset dan evaluator Ragas
scripts/                # inspeksi PDF, build knowledge base, smoke test, evaluasi, cek secret
data/                   # sumber, hasil ekstraksi, indeks (tidak di-commit)
tests/                  # unit, integration, fixtures
docs/                   # dokumentasi Scrum, decision log, experiment log
```

## Dokumen Acuan

- [`project_spec.md`](project_spec.md): spesifikasi proyek
- [`implementation_plan.md`](implementation_plan.md): rencana implementasi
- [`docs/scrum/`](docs/scrum/README.md): Product Backlog, sprint, review, retrospective, lembar validasi
- [`docs/decision_log.md`](docs/decision_log.md): keputusan teknis
