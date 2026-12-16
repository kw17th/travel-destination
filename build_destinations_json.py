#!/usr/bin/env python3
"""从小程序内联 DATA 生成公开版核心字段 JSON。

公开口径（Summer 2026-12-16 拍板）：
- 仅核心字段：name / lat / lng / city / province / category / verified
- 原 visited 标记改名为 verified（已验证），不再表达「去过」
- 剔除：库内路径深链、Notion 内部链接、来源平台/链接、备注、坐标来源、内部检索串
"""
import json
import re
from pathlib import Path

SRC = Path(__file__).parent / "src" / "index.html"
OUT = Path(__file__).parent / "destinations.json"

FIELDS = ["n", "lat", "lng", "c", "p", "k", "s", "g", "a", "v", "src", "u", "dn", "o"]
PHONE_RE = re.compile(r"1[3-9]\d{9}")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+")


def main():
    html = SRC.read_text(encoding="utf-8")
    m = re.search(r"const DATA = (\{.*?\});\n", html, re.S)
    if not m:
        raise SystemExit("未在 index.html 中找到 DATA")
    data = json.loads(m.group(1))

    items, dropped = [], []
    for it in data["items"]:
        r = dict(zip(FIELDS, it))
        name = (r["n"] or "").strip()
        city = (r["c"] or "").strip()
        province = (r["p"] or "").strip()
        category = (r["k"] or "").strip()
        try:
            lat, lng = float(r["lat"]), float(r["lng"])
        except (TypeError, ValueError):
            dropped.append((name, "坐标非数值"))
            continue
        if not (-90 <= lat <= 90 and -180 <= lng <= 180):
            dropped.append((name, f"坐标越界 {lat},{lng}"))
            continue
        if not name or not city or not category:
            dropped.append((name, "名称/城市/类目为空"))
            continue
        # 核心字段二次扫敏感信息（理论上不应出现）
        blob = " ".join([name, city, province, category])
        if PHONE_RE.search(blob) or EMAIL_RE.search(blob):
            dropped.append((name, "核心字段含联系方式"))
            continue
        items.append({
            "name": name,
            "lat": round(lat, 6),
            "lng": round(lng, 6),
            "city": city,
            "province": province,
            "category": category,
            "verified": bool(r["v"]),
        })

    payload = {
        "count": len(items),
        "verified": sum(1 for x in items if x["verified"]),
        "items": items,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"输出: {OUT}")
    print(f"条目: {len(items)}（已验证 {payload['verified']}）")
    if dropped:
        print(f"剔除 {len(dropped)} 条:")
        for name, why in dropped:
            print(f"  - {name or '(无名)'}: {why}")


if __name__ == "__main__":
    main()
