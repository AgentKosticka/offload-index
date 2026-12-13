"""Validate static catalog metadata. Never fetch or execute PR-provided content."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlparse


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


entries = json.loads(Path("index.json").read_text())
check(isinstance(entries, list), "expected list")
seen = set()
owners = {}
repositories = {}
for entry in entries:
    name = entry["Name"]
    check(re.fullmatch(r"[a-z0-9][a-z0-9-]*", name), "bad name")
    check(entry["ID"].split("/") == [entry["Publisher"], name], "bad ID")
    check(owners.setdefault(name, entry["Publisher"]) == entry["Publisher"], "name conflict")
    repository = entry["Repository"]
    check(re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository) and ".." not in repository, "bad repository")
    check(repositories.setdefault(name, repository) == repository, "repository changed")
    version = entry["Version"]
    check(re.fullmatch(r"\d+\.\d+\.\d+([-+][\w.-]+)?", version), "bad version")
    check((name, version) not in seen, "duplicate")
    seen.add((name, version))
    url = urlparse(entry["URL"])
    check(url.scheme == "https" and url.netloc and not url.username, "bad source")
    check(url.netloc == "github.com" and url.path == f"/{repository}/releases/download/v{version}/extension.offload", "source does not match repository and version")
    for key, n in [("SHA256", 64), ("Key", 64), ("Signature", 128)]:
        check(re.fullmatch("[a-f0-9]{" + str(n) + "}", entry[key]), key)
    check(entry["Description"] and entry["Core"], "missing metadata")
if "--verify" in sys.argv:
    with tempfile.TemporaryDirectory() as tmp:
        key = Path(tmp, "key")
        key.write_bytes(bytes.fromhex("302a300506032b6570032100" + Path("index.pub").read_text()))
        sig = Path(tmp, "sig")
        sig.write_bytes(bytes.fromhex(Path("index.json.sig").read_text()))
        subprocess.run(["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", key,
                        "-keyform", "DER", "-rawin", "-in", "index.json", "-sigfile", sig], check=True)
print(f"Validated {len(entries)} entries.")
