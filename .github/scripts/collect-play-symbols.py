"""Archive deobfuscation metadata from the exact signed Android App Bundle."""

import hashlib
import json
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def collect(bundle, destination):
    destination.mkdir(parents=True, exist_ok=False)
    with bundle.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()

    with ZipFile(bundle) as archive:
        names = archive.namelist()
        metadata = "BUNDLE-METADATA/com.android.tools.build."
        mapping = metadata + "obfuscation/proguard.map"
        native_prefix = metadata + "debugsymbols/"
        symbols = sorted(name for name in names if name.startswith(native_prefix)
                         and name.endswith((".sym", ".dbg")))
        if mapping in names:
            data = archive.read(mapping)
            if not data.strip():
                raise ValueError("Empty R8 mapping in release AAB")
            (destination / "mapping.txt").write_bytes(data)
        elif "BUNDLE-METADATA/com.android.tools/r8.json" in names:
            raise ValueError("R8 release AAB has no embedded mapping")
        if symbols:
            with ZipFile(destination / "native-debug-symbols.zip", "w", ZIP_DEFLATED) as output:
                for name in symbols:
                    output.writestr(name.removeprefix(native_prefix), archive.read(name))

    report = {
        "bundle_sha256": digest,
        "r8_mapping": mapping if mapping in names else None,
        "native_libraries": sorted(name for name in names if "/lib/" in name and name.endswith(".so")),
        "native_symbol_files": symbols,
    }
    (destination / "play-symbols.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    collect(Path(sys.argv[1]), Path(sys.argv[2]))
