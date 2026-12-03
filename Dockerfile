# Pekael website for Railway (D-61). The knowledge base is not in the image: it lives on the
# Railway volume mounted at /app/data and is installed from a signed bundle (D-62).
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Tesseract is only used when the admin builds from a scanned PDF (FR-09)
RUN apt-get update \
    && apt-get install -y --no-install-recommends tesseract-ocr tesseract-ocr-ind tesseract-ocr-eng \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt ./
RUN pip install -r requirements.txt

COPY pyproject.toml README.md ./
COPY src ./src
RUN pip install --no-deps .

COPY app.py ./
COPY .streamlit ./.streamlit

EXPOSE 8501
# Railway sets PORT. The data folders are created on the volume at start.
CMD ["sh", "-c", "mkdir -p data/index data/source data/corrections && exec streamlit run app.py --server.port=${PORT:-8501} --server.address=0.0.0.0 --server.headless=true"]
