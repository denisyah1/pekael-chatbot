"""Signed knowledge base bundles: move a frozen index version to a server without rebuilding it (D-62).

The source PDFs, OCR corrections and indexes are never committed (NFR-07), so a hosted copy of
Pekael starts without a knowledge base. Rebuilding there would OCR the scans again and could give
text that differs from the verified pages. Instead the active version folder is packed locally and
installed on the server from the admin room.

``index.pkl`` is a pickle, and loading a pickle can run code, so a bundle is installed only when its
HMAC-SHA256 signature, made with the secret ``KB_BUNDLE_KEY`` known only to the owner, matches.
"""

from __future__ import annotations

import hashlib
import hmac
import io
import json
import re
import shutil
import zipfile
from pathlib import Path

FILES = ("index.faiss", "index.pkl", "manifest.json")
SIGNATURE = "SIGNATURE"
MAX_FILE_BYTES = 50 * 1024 * 1024
BUILD_ID = re.compile(r"^[0-9]{8}T[0-9]{6,12}-[0-9a-z]{4,16}$")


class BundleError(ValueError):
    """The bundle is not a Pekael knowledge base bundle, is damaged, or its signature does not match."""


def _signature(contents: dict[str, bytes], key: str) -> str:
    mac = hmac.new(key.encode("utf-8"), digestmod=hashlib.sha256)
    for name in FILES:
        mac.update(name.encode("utf-8") + b"\0" + hashlib.sha256(contents[name]).digest())
    return mac.hexdigest()


def create_bundle(version_folder: str | Path, key: str) -> bytes:
    """Zip one index version folder together with its signature."""
    if not key:
        raise BundleError("KB_BUNDLE_KEY is not set")
    folder = Path(version_folder)
    contents = {name: (folder / name).read_bytes() for name in FILES}
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in FILES:
            archive.writestr(name, contents[name])
        archive.writestr(SIGNATURE, _signature(contents, key))
    return buffer.getvalue()


def read_bundle(data: bytes, key: str) -> tuple[str, dict[str, bytes]]:
    """Check a bundle and return (build_id, files). Nothing is written and nothing is unpickled here."""
    if not key:
        raise BundleError("KB_BUNDLE_KEY is not set on this server")
    try:
        archive = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile as exc:
        raise BundleError("Not a zip file") from exc
    with archive:
        names = set(archive.namelist())
        if names != set(FILES) | {SIGNATURE}:
            raise BundleError(f"Unexpected bundle contents: {sorted(names)}")
        for info in archive.infolist():
            if info.file_size > MAX_FILE_BYTES:
                raise BundleError(f"{info.filename} is too large")
        contents = {name: archive.read(name) for name in FILES}
        signature = archive.read(SIGNATURE).decode("ascii", errors="replace").strip()
    if not hmac.compare_digest(signature, _signature(contents, key)):
        raise BundleError("Signature does not match: the bundle was changed or made with another key")
    try:
        manifest = json.loads(contents["manifest.json"])
    except ValueError as exc:
        raise BundleError("manifest.json is not valid JSON") from exc
    build_id = str(manifest.get("build_id", ""))
    if not BUILD_ID.match(build_id):
        raise BundleError(f"Invalid build_id {build_id!r}")
    return build_id, contents


def install_bundle(data: bytes, key: str, index_path: str | Path) -> str:
    """Write a verified bundle as ``versions/<build_id>`` under ``index_path`` and return the build_id.

    The caller activates it with ``FaissVectorStore.activate_version``, which reloads and checks it.
    """
    build_id, contents = read_bundle(data, key)
    versions = Path(index_path) / "versions"
    final = versions / build_id
    temp = versions / f".building-bundle-{build_id}"  # same prefix as an unfinished build, never listed as a version
    shutil.rmtree(temp, ignore_errors=True)
    temp.mkdir(parents=True)
    for name, content in contents.items():
        (temp / name).write_bytes(content)
    if final.exists():
        shutil.rmtree(final)
    temp.rename(final)
    return build_id
