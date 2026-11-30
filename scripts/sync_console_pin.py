#!/usr/bin/env python3
"""Re-pin the fusion-console entry in registry.json to its latest stable release.

Reads the latest release of dahai80/fusion-console (GitHub's "latest" skips
drafts and prereleases), rebuilds the entry's `version` and `artifacts`
(url + sha256 + size for every platform already pinned) from that release's
assets, and updates the "Latest release" line in apps/fusion-console.md.
sha256 is the `digest` GitHub records for each uploaded asset, with the
release's sha256sums.txt as fallback. Fails without writing anything if any
pinned platform is missing from the new release. No change when the pin is
already current. Stdlib only; GITHUB_TOKEN is used when set.

    python3 scripts/sync_console_pin.py
"""
import json
import os
import re
import sys
import urllib.request

REPO = "dahai80/fusion-console"
ENTRY = "fusion-console"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(ROOT, "registry.json")
DOC = os.path.join(ROOT, "apps", "fusion-console.md")
HEX64 = re.compile(r"[0-9a-f]{64}")


def get(url, raw=False):
    hdr = {"User-Agent": "fusion-skills-sync", "Accept": "application/octet-stream" if raw else "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN") and url.startswith("https://api.github.com/"):
        hdr["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=hdr), timeout=60) as r:
        body = r.read()
    return body.decode() if raw else json.loads(body)


def main():
    rel = get("https://api.github.com/repos/%s/releases/latest" % REPO)
    tag = rel["tag_name"]
    raw = open(REGISTRY, encoding="utf-8").read()
    reg = json.loads(raw)
    entry = next(e for e in reg["entries"] if e["id"] == ENTRY)
    old = entry.get("version")
    if old == tag:
        print("%s already pinned to %s" % (ENTRY, tag))
        return 0
    assets = {a["name"]: a for a in rel.get("assets") or []}
    sums = {}
    if "sha256sums.txt" in assets:
        for line in get(assets["sha256sums.txt"]["browser_download_url"], raw=True).splitlines():
            parts = line.split()
            if len(parts) == 2 and HEX64.fullmatch(parts[0].lower()):
                sums[os.path.basename(parts[1].lstrip("*"))] = parts[0].lower()  # listed as dist/<name>
    arts, missing = [], []
    for a in entry.get("artifacts") or []:
        name = a["url"].rsplit("/", 1)[-1].replace(old, tag)
        asset = assets.get(name)
        digest = str((asset or {}).get("digest") or "")
        sha = digest[7:] if digest.startswith("sha256:") else sums.get(name, "")
        if not asset or not HEX64.fullmatch(sha):
            missing.append(name)
            continue
        arts.append({"os": a["os"], "arch": a["arch"], "url": asset["browser_download_url"], "sha256": sha, "size": asset["size"]})
    if missing:
        print("%s %s is missing assets or checksums for: %s; pin left at %s" % (REPO, tag, ", ".join(missing), old), file=sys.stderr)
        return 1
    entry["version"], entry["artifacts"] = tag, arts
    indent = 2 if raw.startswith("{\n  \"") else None
    with open(REGISTRY, "w", encoding="utf-8") as f:
        f.write(json.dumps(reg, indent=indent, ensure_ascii=False) + "\n")
    if os.path.exists(DOC):
        doc = open(DOC, encoding="utf-8").read()
        new = re.sub(r"Latest release: \*\*v[0-9][^*]*\*\*", "Latest release: **%s**" % tag, doc)
        if new != doc:
            open(DOC, "w", encoding="utf-8").write(new)
    print("%s re-pinned %s -> %s (%d artifacts)" % (ENTRY, old, tag, len(arts)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
