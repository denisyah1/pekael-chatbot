import importlib.util
import io
import zipfile
from pathlib import Path

import pytest
from langchain_core.documents import Document
from langchain_core.embeddings import DeterministicFakeEmbedding

from pekael.services.kb_bundle import BundleError, create_bundle, install_bundle, read_bundle
from pekael.vectorstores.faiss_vector_store import FaissVectorStore

KEY = "kunci-uji-" + "x" * 20


class FakeEmbeddings(DeterministicFakeEmbedding):
    model: str = "fake-embedding"


def _built(tmp_path) -> tuple[FaissVectorStore, Path]:
    store = FaissVectorStore(tmp_path / "laptop", FakeEmbeddings(size=16))
    report = store.ingest_document([
        Document("Minimal 100 SKS.", metadata={"source_file": "pedoman.pdf", "source_hash": "565a9929ea00", "page": 10, "chunk_id": "a"}),
        Document("Nilai minimal B+.", metadata={"source_file": "pedoman.pdf", "source_hash": "565a9929ea00", "page": 11, "chunk_id": "b"}),
    ])
    return store, Path(report.index_path)


def test_bundle_moves_the_exact_version_to_an_empty_server(tmp_path):
    laptop, folder = _built(tmp_path)
    data = create_bundle(folder, KEY)

    server_path = tmp_path / "server"
    build_id = install_bundle(data, KEY, server_path)
    server = FaissVectorStore(server_path, FakeEmbeddings(size=16))
    server.activate_version(build_id)

    assert build_id == laptop.active_build_id()
    assert server.active_build_id() == build_id
    assert [r.document.page_content for r in server.get_relevant_document("SKS", k=2)] == \
           [r.document.page_content for r in laptop.get_relevant_document("SKS", k=2)]
    assert [v["build_id"] for v in server.versions()] == [build_id]  # no leftover temporary folder


def test_changed_bundle_or_other_key_is_rejected_before_anything_is_written(tmp_path):
    _, folder = _built(tmp_path)
    data = create_bundle(folder, KEY)

    with pytest.raises(BundleError, match="Signature"):
        install_bundle(data, "kunci-lain-" + "y" * 20, tmp_path / "server")

    original = zipfile.ZipFile(io.BytesIO(data))
    tampered = io.BytesIO()
    with zipfile.ZipFile(tampered, "w") as out:
        for name in original.namelist():
            content = original.read(name)
            out.writestr(name, content + b"x" if name == "index.pkl" else content)
    with pytest.raises(BundleError, match="Signature"):
        install_bundle(tampered.getvalue(), KEY, tmp_path / "server")
    assert not (tmp_path / "server").exists()


@pytest.mark.parametrize("names", [["index.faiss"], ["index.faiss", "index.pkl", "manifest.json", "SIGNATURE", "../evil.py"]])
def test_bundle_with_unexpected_files_is_rejected(names):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as out:
        for name in names:
            out.writestr(name, b"x")
    with pytest.raises(BundleError, match="Unexpected"):
        read_bundle(buffer.getvalue(), KEY)


def test_not_a_zip_or_no_key_is_rejected():
    with pytest.raises(BundleError, match="zip"):
        read_bundle(b"%PDF-1.7", KEY)
    with pytest.raises(BundleError, match="KB_BUNDLE_KEY"):
        read_bundle(b"", "")


def _railway_module():
    spec = importlib.util.spec_from_file_location("railway_variables", Path(__file__).resolve().parents[2] / "scripts" / "railway_variables.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_railway_variables_copy_only_website_settings_and_add_a_bundle_key(tmp_path, monkeypatch, capsys):
    secret = "AIza" + "S" * 35
    (tmp_path / ".env").write_text(
        f"GEMINI_API_KEY={secret}\nADMIN_USERNAME=admin1\nADMIN_PASSWORD=rahasia\nGROQ_API_KEY=gsk_x\n"
        "NIM_DEVELOPER=123\nTESSERACT_CMD=C:\\Program Files\\Tesseract-OCR\\tesseract.exe\nRETRIEVAL_K=4\n", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    module = _railway_module()

    assert module.main() == 0

    out = (tmp_path / ".env.railway").read_text(encoding="utf-8")
    assert f"GEMINI_API_KEY={secret}" in out and "RETRIEVAL_K=4" in out and "APP_ENV=production" in out
    assert "TESSERACT_CMD=\n" in out  # the Windows path is not copied
    assert "GROQ" not in out and "NIM_" not in out
    assert "KB_BUNDLE_KEY=" in (tmp_path / ".env").read_text(encoding="utf-8")
    assert secret not in capsys.readouterr().out  # values are never printed


def test_missing_hosting_settings_are_named_without_values():
    from pydantic import SecretStr

    from pekael.config.app_configurator import AppConfigurator
    from pekael.config.settings import AppConfig

    config = AppConfig(gemini_api_key=SecretStr("AIza" + "k" * 35), admin_username="admin1")

    assert AppConfigurator.missing_settings(config) == ["ADMIN_PASSWORD", "KB_BUNDLE_KEY"]
