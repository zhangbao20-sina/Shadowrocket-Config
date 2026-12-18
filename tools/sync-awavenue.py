#!/usr/bin/env python3
"""Sync upstream mirrors into this repo (daily):
- AWAvenue module + Rules/awavenue-ads.list
- Rules/lan.list (blackmatrix7 Lan)
- Rules/cncidr.list (Loyalsoldier cncidr)
- Rules/proxy.list (Loyalsoldier proxy)
"""
import pathlib, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = (
 "#!url=https://raw.githubusercontent.com/zhangbao20-sina/Shadowrocket-Config/main/Modules/ThirdParty/AWAvenue-Ads-Rule-Shadowrocket.module\n"
 "#!update-url=https://raw.githubusercontent.com/zhangbao20-sina/Shadowrocket-Config/main/Modules/ThirdParty/AWAvenue-Ads-Rule-Shadowrocket.module\n"
 "# Local mirror maintained by zhangbao20-sina/Shadowrocket-Config\n"
 "# Upstream: https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/main/Filters/AWAvenue-Ads-Rule-Shadowrocket.module\n"
 "# License: GPL-3.0; original author/homepage/source metadata retained.\n")
def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "shadowrocket-config-sync"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode("utf-8", "replace")
BASE = "https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/main/Filters/"
(ROOT / "Modules/ThirdParty/AWAvenue-Ads-Rule-Shadowrocket.module").write_text(HEADER + fetch(BASE + "AWAvenue-Ads-Rule-Shadowrocket.module"), encoding="utf-8")
(ROOT / "Rules/awavenue-ads.list").write_text(fetch(BASE + "AWAvenue-Ads-Rule-Surge-RULE-SET.list"), encoding="utf-8")
(ROOT / "Rules/lan.list").write_text(fetch("https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Lan/Lan.list"), encoding="utf-8")
(ROOT / "Rules/cncidr.list").write_text(fetch("https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/ruleset/cncidr.txt"), encoding="utf-8")
(ROOT / "Rules/proxy.list").write_text(fetch("https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/ruleset/proxy.txt"), encoding="utf-8")
print("synced awavenue, lan, cncidr, proxy")
