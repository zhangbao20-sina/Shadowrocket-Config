#!/usr/bin/env python3
"""Build Rules/ai.list from v2fly domain-list-community category-ai-!cn (+ custom)."""
import pathlib, urllib.request, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/"
CUSTOM_FILE = ROOT / "Rules/custom-ai.list"
CUSTOM = [l.strip() for l in CUSTOM_FILE.read_text(encoding="utf-8").splitlines()
          if l.strip() and not l.strip().startswith("#")] if CUSTOM_FILE.exists() else []
seen_files, domains = set(), set()
def fetch(name):
    req = urllib.request.Request(BASE + name, headers={"User-Agent": "shadowrocket-config-sync"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")
def walk(name):
    if name in seen_files: return
    seen_files.add(name)
    for line in fetch(name).splitlines():
        line = line.split("#")[0].strip()
        if not line: continue
        if line.startswith("include:"):
            walk(line[8:].strip()); continue
        if line.startswith("full:"):
            domains.add(("DOMAIN", line[5:].split("@")[0].strip())); continue
        if line.startswith(("regexp:", "keyword:")): continue
        d = line.split("@")[0].strip().lstrip(".")
        if d: domains.add(("DOMAIN-SUFFIX", d))
walk("category-ai-!cn")
for d in CUSTOM: domains.add(("DOMAIN-SUFFIX", d))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%d %H:%M CST")
lines = [f"# AI rule-set built {now} from v2fly category-ai-!cn + custom (muse.ai etc.)",
         f"# total {len(domains)}"]
lines += [f"{t},{d}" for t, d in sorted(domains, key=lambda x: x[1])]
(ROOT / "Rules/ai.list").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"ai rules={len(domains)} files={len(seen_files)}")
