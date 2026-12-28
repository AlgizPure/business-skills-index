#!/usr/bin/env python3
"""Еженедельный поиск новых бизнес-скилов на GitHub.

Пишет inbox/scan/YYYY-MM-DD.md со списком репозиториев, которых нет в catalog/ и которые
ещё не показывались (data/scan-seen.json). Куратор разбирает файл и переносит годные в catalog/.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import time
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
SINCE = (dt.date.today() - dt.timedelta(days=45)).isoformat()
MIN_STARS = int(os.environ.get("SCAN_MIN_STARS", "40"))

QUERIES = [
    "claude skills business", "agent skills business", "SKILL.md marketing", "claude skills sales",
    "claude skills finance", "claude skills founder", "startup skills claude", "consulting skills claude",
    "accounting skills agent", "tax skills agent", "ecommerce skills claude", "seo skills claude",
    "ads skills claude", "gtm skills agent", "outbound skills claude", "crm skills claude",
    "small business skills agent", "pricing skills agent", "codex skills marketing", "agent skills legal",
    "real estate skills claude", "claude plugin marketplace business", "cowork plugins", "agency skills claude",
    "skills linkedin agent", "investor skills claude", "operations skills claude", "lead generation skills claude",
]
STOP = ("awesome-claude-code", "dotfiles", "course", "homework")


def search(q):
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(
        {"q": f"{q} pushed:>={SINCE} stars:>={MIN_STARS}", "sort": "stars", "order": "desc", "per_page": 30})
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "business-skills-index",
                                               **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r).get("items", [])


def main():
    known = {yaml.safe_load(p.read_text(encoding="utf-8"))["repo"].lower() for p in (ROOT / "catalog").glob("*.yaml")}
    sp = ROOT / "data/scan-seen.json"
    seen = json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else {}
    found = {}
    for q in QUERIES:
        try:
            items = search(q)
        except Exception as e:  # noqa: BLE001
            print("ошибка поиска", q, e)
            items = []
        for it in items:
            fn = it["full_name"]
            if fn.lower() in known or any(s in fn.lower() for s in STOP):
                continue
            f = found.setdefault(fn, {"repo": fn, "stars": it["stargazers_count"], "pushed": it["pushed_at"][:10],
                                      "created": it["created_at"][:10], "license": (it.get("license") or {}).get("spdx_id") or "none",
                                      "desc": (it.get("description") or "").replace("|", "/")[:200], "queries": []})
            f["queries"].append(q)
        time.sleep(2.5)  # лимит search API — 30 запросов в минуту
    fresh = [f for f in found.values() if f["repo"] not in seen]
    grown = [f for f in found.values() if f["repo"] in seen and f["stars"] >= 2 * max(1, seen[f["repo"]]) and f["stars"] >= 200]
    for f in found.values():
        seen[f["repo"]] = max(f["stars"], seen.get(f["repo"], 0))
    sp.write_text(json.dumps(seen, ensure_ascii=False, indent=0, sort_keys=True) + "\n", encoding="utf-8")
    today = dt.date.today().isoformat()
    lines = [f"# Скан новых кандидатов {today}\n",
             f"Фильтр: push не раньше {SINCE}, звёзд не меньше {MIN_STARS}. Новых: {len(fresh)}; заметно выросли: {len(grown)}.\n",
             "Разбор: куратор отмечает [x] принятые и создаёт для них catalog/*.yaml; остальное остаётся как история.\n"]
    for title, lst in (("Новые", fresh), ("Выросли вдвое и больше", grown)):
        lines.append(f"\n## {title}\n")
        if not lst:
            lines.append("—\n")
        for f in sorted(lst, key=lambda x: -x["stars"]):
            lines.append(f"- [ ] [{f['repo']}](https://github.com/{f['repo']}) — ★{f['stars']}, создан {f['created']}, push {f['pushed']}, {f['license']}. {f['desc']}")
    out = ROOT / f"inbox/scan/{today}.md"
    if out.exists():
        # Второй запуск за день: сохраняем пометки куратора и только дописываем новое.
        body = out.read_text(encoding="utf-8")
        extra = [ln for ln in lines if ln.startswith("- [ ] [") and ln.split("](", 1)[0][len("- [ ] "):] + "](" not in body]
        if extra:
            out.write_text(body.rstrip("\n") + "\n\n## Повторный скан\n\n" + "\n".join(extra) + "\n", encoding="utf-8")
    else:
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"scan: новых {len(fresh)}, выросли {len(grown)} → {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
