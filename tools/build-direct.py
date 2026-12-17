#!/usr/bin/env python3
"""Build Colin's Shadowrocket direct rule-set.

Sources:
  1. Loyalsoldier/surge-rules direct.txt (auto-built daily upstream)
  2. Rules/custom-direct.list  (hand-verified domains, one per line)
Minus Rules/exclude.list (exact rule lines to drop).
Output: Rules/direct.list  (DOMAIN / DOMAIN-SUFFIX lines, sorted, deduped)
"""
import datetime
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
UPSTREAM = "https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/ruleset/direct.txt"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "shadowrocket-config-builder"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode("utf-8", "replace")


def parse(text):
    rules = set()
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split(",")]
        if len(parts) >= 2 and parts[0] in ("DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD"):
            rules.add(f"{parts[0]},{parts[1].lower()}")
        elif "," not in line and "." in line:
            # bare domain in custom list -> suffix rule
            rules.add(f"DOMAIN-SUFFIX,{line.lower()}")
    return rules


def read_local(name):
    p = ROOT / "Rules" / name
    return parse(p.read_text(encoding="utf-8")) if p.exists() else set()


def main():
    rules = parse(fetch(UPSTREAM))
    upstream_count = len(rules)
    custom = read_local("custom-direct.list")
    exclude = read_local("exclude.list")
    rules |= custom
    rules -= exclude
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    header = [
        "# Colin direct rule-set for Shadowrocket",
        f"# Built: {now:%Y-%m-%d %H:%M} CST",
        f"# Upstream: Loyalsoldier/surge-rules direct ({upstream_count} rules)",
        f"# Custom: {len(custom)} rules, Excluded: {len(exclude)} rules",
        f"# Total: {len(rules)} rules",
        "",
    ]
    out = ROOT / "Rules" / "direct.list"
    out.write_text("\n".join(header + sorted(rules)) + "\n", encoding="utf-8")
    print(f"upstream={upstream_count} custom={len(custom)} exclude={len(exclude)} total={len(rules)}")


if __name__ == "__main__":
    main()
