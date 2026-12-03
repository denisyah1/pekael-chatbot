"""Write the Railway service variables from the local .env into .env.railway (D-61, D-62).

Only what the website needs is copied: Gemini, retrieval, OCR and admin settings plus the bundle
key. Evaluation keys (Groq, OpenAI) and personal identifiers (NIM, NIP) stay local. Paths stay
relative because the Railway volume is mounted at /app/data. KB_BUNDLE_KEY is generated and added
to .env when it is missing. Values are never printed: open .env.railway, copy everything into
Railway → service → Variables → Raw Editor, then delete the file. Usage from the project root:

    .venv\\Scripts\\python.exe scripts\\railway_variables.py
"""

import secrets
import sys
from pathlib import Path

from dotenv import dotenv_values

ENV = Path(".env")
OUT = Path(".env.railway")  # ignored by Git through the .env.* pattern
COPIED = (
    "GEMINI_API_KEY", "GEMINI_CHAT_MODEL", "GEMINI_REASONING_EFFORT", "GEMINI_TIMEOUT_SECONDS",
    "GEMINI_EMBEDDING_MODEL", "EMBEDDING_OUTPUT_DIMENSION", "CHUNK_SIZE", "CHUNK_OVERLAP", "RETRIEVAL_K",
    "RETRIEVAL_MAX_L2_DISTANCE", "FAISS_INDEX_PATH", "KNOWLEDGE_BASE_PATH", "KNOWLEDGE_BASE_PAGES",
    "KNOWLEDGE_BASE_EXTRA_PATHS", "PDF_MAX_UPLOAD_MB", "QUESTION_MAX_CHARS", "OCR_MIN_TEXT_CHARS_PER_PAGE",
    "OCR_RENDER_DPI", "OCR_CORRECTIONS_PATH", "TESSERACT_LANG", "ADMIN_USERNAME", "ADMIN_PASSWORD", "KB_BUNDLE_KEY",
)
FIXED = {"APP_ENV": "production", "LOG_LEVEL": "INFO", "TESSERACT_CMD": ""}  # Linux: tesseract is on PATH
REQUIRED = ("GEMINI_API_KEY", "ADMIN_USERNAME", "ADMIN_PASSWORD", "KB_BUNDLE_KEY")


def ensure_bundle_key() -> bool:
    """Append a random KB_BUNDLE_KEY to .env when it is missing. Returns True when one was added."""
    if (dotenv_values(ENV).get("KB_BUNDLE_KEY") or "").strip():
        return False
    text = ENV.read_text(encoding="utf-8")
    ENV.write_text(text.rstrip("\n") + "\n\n# Signs knowledge base bundles for the hosted Pekael (D-62)\n"
                   f"KB_BUNDLE_KEY={secrets.token_urlsafe(32)}\n", encoding="utf-8")
    return True


def main() -> int:
    if not ENV.is_file():
        print(".env tidak ditemukan")
        return 2
    added = ensure_bundle_key()
    values = dotenv_values(ENV)
    lines = []
    for name in COPIED:
        value = (values.get(name) or "").strip()
        if name in values:
            lines.append(f"{name}={value}")
    lines += [f"{name}={value}" for name, value in FIXED.items()]
    missing = [n for n in REQUIRED if not (values.get(n) or "").strip()]
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{OUT} dibuat: {len(lines)} variabel (nilai tidak ditampilkan).")
    if added:
        print("KB_BUNDLE_KEY baru dibuat dan ditambahkan ke .env.")
    if missing:
        print("Belum diisi di .env:", ", ".join(missing))
        return 1
    print("Salin seluruh isi file ke Railway → Variables → Raw Editor, lalu hapus file ini.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
