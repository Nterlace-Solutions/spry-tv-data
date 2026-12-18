#!/usr/bin/env python3
"""Refresh manifest.json from data/*.json. Pass --bump to raise data_version.

The signature lives beside it in manifest.json.sig, so the signed bytes are exactly the file's bytes.
Re-sign after every run, or the app ignores the update."""
import datetime, hashlib, json, pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
path = root / "manifest.json"
manifest = json.loads(path.read_text()) if path.exists() else {"schema_version": 1, "data_version": 0, "min_app_version": "1.0"}
manifest.pop("signature", None)
if "--bump" in sys.argv:
    manifest["data_version"] += 1
manifest["generated"] = datetime.date.today().isoformat()
manifest["files"] = {}
for file in sorted((root / "data").glob("*.json")):
    raw = file.read_bytes()
    json.loads(raw)
    manifest["files"][f"data/{file.name}"] = {"sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)}
path.write_text(json.dumps(manifest, indent=1) + "\n")
print("data_version", manifest["data_version"], "files", len(manifest["files"]))
