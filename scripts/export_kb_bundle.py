"""Pack the active knowledge base version into a signed bundle for the hosted Pekael (D-62).

The bundle is written to data/bundles/ (not committed) and is installed from the admin room:
Riwayat versi → Pulihkan dari paket knowledge base. The server must have the same KB_BUNDLE_KEY.
No API calls. Usage from the project root:

    .venv\\Scripts\\python.exe scripts\\export_kb_bundle.py [build_id]
"""

import argparse
import json
import sys
from pathlib import Path

from pekael.config.app_configurator import AppConfigurator
from pekael.services.kb_bundle import BundleError, create_bundle, read_bundle

OUT_DIR = Path("data/bundles")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("build_id", nargs="?", help="version to pack (default: the active one)")
    args = parser.parse_args()

    config = AppConfigurator.read_config()
    if not config.kb_bundle_key:
        print("KB_BUNDLE_KEY belum diisi di .env. Jalankan scripts\\railway_variables.py untuk membuatnya.")
        return 2
    index = Path(config.faiss_index_path)
    build_id = args.build_id or (index / "ACTIVE").read_text(encoding="utf-8").strip()
    folder = index / "versions" / build_id
    if not folder.is_dir():
        print(f"Versi {build_id} tidak ditemukan di {index}")
        return 2
    key = config.kb_bundle_key.get_secret_value()
    try:
        data = create_bundle(folder, key)
        checked, _ = read_bundle(data, key)  # the same check the server runs
    except (BundleError, OSError) as exc:
        print(f"Gagal: {exc}")
        return 1
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / f"kb-{checked}.zip"
    out.write_bytes(data)
    documents = ", ".join(s["source_file"] for s in manifest.get("sources", []))
    print(f"Paket: {out} ({len(data) / 1024:.0f} KB)")
    print(f"  versi     : {checked}")
    print(f"  dokumen   : {documents}")
    print(f"  potongan  : {manifest.get('chunk_count')}, {manifest.get('embedding_model')} {manifest.get('dimension')} dimensi")
    print("Unggah di ruang admin: Riwayat versi → Pulihkan dari paket knowledge base.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
