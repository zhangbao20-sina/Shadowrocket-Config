#!/usr/bin/env python3
"""Sync AWAvenue (秋风) upstream into this repo's mirrors.
- Modules/ThirdParty/AWAvenue-Ads-Rule-Shadowrocket.module (with local update-url header)
- Rules/awavenue-ads.list (plain rule-set referenced by main config)
"""
import pathlib, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/main/Filters/"
HEADER = (
 "#!url=https://raw.githubusercontent.com/zhangbao20-sina/Shadowrocket-Config/main/Modules/ThirdParty/AWAvenue-Ads-Rule-Shadowrocket.module\n"
 "#!update-url=https://raw.githubusercontent.com/zhangbao20-sina/Shadowrocket-Config/main/Modules/ThirdParty/AWAvenue-Ads-Rule-Shadowrocket.module\n"
 "# Local mirror maintained by zhangbao20-sina/Shadowrocket-Config\n"
 "# Upstream: https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/main/Filters/AWAvenue-Ads-Rule-Shadowrocket.module\n"
 "# License: GPL-3.0; original author/homepage/source metadata retained.\n")

def fetch(name):
    req = urllib.request.Request(BASE + name, headers={"User-Agent": "shadowrocket-config-sync"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode("utf-8", "replace")

module = HEADER + fetch("AWAvenue-Ads-Rule-Shadowrocket.module")
(ROOT / "Modules/ThirdParty/AWAvenue-Ads-Rule-Shadowrocket.module").write_text(module, encoding="utf-8")
rules = fetch("AWAvenue-Ads-Rule-Surge-RULE-SET.list")
(ROOT / "Rules/awavenue-ads.list").write_text(rules, encoding="utf-8")
print(f"module={len(module)} rules={len(rules.splitlines())}")
