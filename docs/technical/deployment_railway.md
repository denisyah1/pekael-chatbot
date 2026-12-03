# Penerapan Pekael di Railway

> Keputusan: D-61 (Railway), D-62 (paket knowledge base bertanda tangan). Ringkasan sprint: [`docs/scrum/sprint-06/`](../scrum/sprint-06/sprint_backlog.md)

## Susunan

| Bagian | Isi |
|---|---|
| `Dockerfile` | `python:3.11-slim`, Tesseract `ind` dan `eng`, `requirements.txt`, paket `pekael`, perintah `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0 --server.headless=true` |
| `railway.toml` | Builder Dockerfile, health check `/_stcore/health`, restart bila gagal |
| `.dockerignore` | `.env`, `data/`, `docs/`, `tests/`, `scripts/`, PDF tidak ikut ke image |
| Volume Railway | Dipasang di `/app/data`, berisi `index/`, `source/`, `corrections/` |
| Variabel Railway | Dari `scripts/railway_variables.py` (`.env.railway`), tanpa Groq, OpenAI, NIM, NIP |
| Knowledge base | Paket `data/bundles/kb-<build_id>.zip` dari `scripts/export_kb_bundle.py`, dipasang dari ruang admin |

## Langkah

1. **Siapkan di laptop**
   - `.venv\Scripts\python.exe scripts\railway_variables.py` → `.env.railway` (23 variabel) dan `KB_BUNDLE_KEY` baru di `.env` bila belum ada.
   - `.venv\Scripts\python.exe scripts\export_kb_bundle.py` → `data\bundles\kb-20261124T053813125686-565a9929.zip` (188 KB).
   - Commit dan push `Dockerfile`, `railway.toml`, `.dockerignore`, `.gitignore`, kode, dan skrip ke GitHub.
2. **Buat proyek Railway**: masuk railway.com dengan akun GitHub → New Project → Deploy from GitHub repo → pilih repository Pekael. Railway membaca `railway.toml` dan membangun dari `Dockerfile`.
3. **Variabel**: layanan Pekael → Variables → Raw Editor → tempel seluruh isi `.env.railway` → Update Variables. Hapus `.env.railway` dari laptop setelahnya.
4. **Volume**: kanvas proyek → klik kanan layanan (atau Ctrl+K) → Add Volume → mount path `/app/data`.
5. **Alamat publik**: layanan → Settings → Networking → Generate Domain. Bila diminta port, pakai port yang terdeteksi Railway (aplikasi mendengarkan variabel `PORT` dari Railway). Pastikan App Sleeping/Serverless tidak aktif agar responden tidak menunggu server bangun.
6. **Tunggu deploy**: Deploy Logs memuat `You can now view your Streamlit app`, health check hijau.
7. **Pasang knowledge base**: buka `https://<domain>/admin` → masuk → tab Riwayat versi → Pulihkan dari paket knowledge base → unggah `kb-20261124T053813125686-565a9929.zip` → Pasang dan aktifkan. Paket ditolak bila tanda tangannya tidak cocok dengan `KB_BUNDLE_KEY` server.
8. **Smoke test di website** (S6-T03): pertanyaan dalam cakupan ("Berapa SKS minimal untuk ikut PKL?"), pertanyaan dokumen tambahan ("Siapa koordinator PKL Prodi PTIK?"), pertanyaan tanpa jawaban ("Kapan batas akhir pendaftaran PKL semester ini?"), di luar PKL ("Apa itu machine learning?"), salah kata sandi admin, rujukan dan kutipan tampil, tampilan ponsel.
9. **Uji ketahanan**: Deployments → Restart, lalu buka lagi. Sidebar harus tetap menunjukkan 2 dokumen dan 61 potongan tanpa memasang ulang paket.
10. **Selama UAT**: jangan bangun ulang atau ganti buku dari ruang admin (pengaturan dibekukan, D-59, dan file koreksi OCR tidak ada di server). Pantau Railway → Usage dan kuota Gemini di Google AI Studio.

## Uji lokal sebelum penerapan (28 November 2026)

- `pip download --no-deps --only-binary=:all: --platform manylinux_2_28_x86_64 ... --python-version 3.11 -r requirements.txt` → 12 dari 12 paket tersedia untuk Linux (faiss-cpu, numpy, pymupdf, pillow berupa wheel manylinux_2_28).
- Docker Desktop tidak berjalan, image belum dibangun lokal. Build pertama terjadi di Railway.
- `streamlit run app.py --server.port=8599 --server.address=0.0.0.0 --server.headless=true` → `/_stcore/health` = `ok`, `/admin` HTTP 200, proses uji dihentikan dengan PID-nya.
- Simulasi server kosong: `install_bundle()` ke folder sementara lalu `activate_version()` → build `20261124T053813125686-565a9929` aktif, 2 dokumen, 61 potongan, pencarian berjalan.

## Keterbatasan

- Membangun ulang knowledge base di server membaca ulang halaman scan dengan OCR tanpa file koreksi, sehingga teksnya dapat berbeda dari yang diverifikasi. Pembaruan knowledge base di server dilakukan dengan paket dari laptop.
- Satu layanan dengan volume tidak dapat memakai replika, dan ada jeda singkat saat redeploy.
- Kuota Gemini versi gratis: 15 permintaan per menit dan 500 per hari untuk seluruh responden.
