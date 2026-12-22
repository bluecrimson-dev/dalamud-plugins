"""Count each published plugin archive once across stable and testing versions."""
import hashlib
import json
from pathlib import Path
import re
import sys

RELEASES = "https://github.com/bluecrimson-dev/dalamud-plugins/releases/download/"
TAG = re.compile(r"([a-z0-9_-]+)-v([0-9]+(?:\.[0-9]+){3})")


def update(rows, pages):
    assets = {}
    seen = set()
    for page in pages:
        for release in page:
            tag = release["tag_name"]
            match = TAG.fullmatch(tag)
            if release["draft"] or not match:
                continue
            for asset in release["assets"]:
                name = asset["name"]
                if name.lower() != match[1] + ".zip" or asset["state"] != "uploaded":
                    continue
                if asset["id"] in seen:
                    continue
                seen.add(asset["id"])
                count = asset["download_count"]
                if type(count) is not int or count < 0:
                    raise ValueError(f"Invalid download count for {tag}")
                assets[tag, name] = count

    changed = False
    for row in rows:
        plugin = row["InternalName"]
        name = plugin + ".zip"
        # Require every advertised version to exist before updating any files.
        for key in ("AssemblyVersion", "TestingAssemblyVersion"):
            if not row.get(key):
                continue
            tag = plugin.lower() + "-v" + row[key]
            if (tag, name) not in assets:
                raise ValueError(f"Missing release asset for {tag}")
            url = RELEASES + tag + "/" + name
            keys = ("DownloadLinkTesting",) if key == "TestingAssemblyVersion" else (
                "DownloadLinkInstall", "DownloadLinkUpdate")
            if any(row[k] != url for k in keys):
                raise ValueError(f"Unexpected link for {tag}")
        total = sum(value for (_, filename), value in assets.items() if filename == name)
        if total < row.get("DownloadCount", 0):
            raise ValueError(f"Count decreased for {plugin}. Check release history.")
        if row.get("DownloadCount") != total:
            row["DownloadCount"] = total
            changed = True
        print(f"{plugin}: {total}")
    return changed


def refresh(root, pages):
    feed = root / "docs/repo.json"
    inventory = root / "SHA256SUMS"
    contents = feed.read_bytes()
    rows = json.loads(contents)
    if not update(rows, pages):
        return
    checks = inventory.read_bytes()
    previous = hashlib.sha256(contents).hexdigest().upper().encode() + b"  docs/repo.json"
    if checks.splitlines().count(previous) != 1:
        raise ValueError("Feed checksum mismatch")
    new = json.dumps(rows, indent=4, ensure_ascii=False).encode("utf-8")
    digest = hashlib.sha256(new).hexdigest().upper().encode()
    feed.write_bytes(new)
    inventory.write_bytes(checks.replace(previous, digest + b"  docs/repo.json"))


if __name__ == "__main__":
    # gh api --paginate --slurp produces an array of release pages.
    refresh(Path(__file__).resolve().parents[2], json.loads(Path(sys.argv[1]).read_bytes()))
