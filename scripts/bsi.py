#!/usr/bin/env python3
"""Командная строка индекса для LLM-сессий.

  python3 scripts/bsi.py top [N] [--cat CATEGORY]      рейтинг
  python3 scripts/bsi.py search СЛОВО [СЛОВО...]       поиск по названию, назначению, сценариям, ключевым скилам
  python3 scripts/bsi.py show owner/repo               карточка
  python3 scripts/bsi.py cats                          список категорий
  python3 scripts/bsi.py feedback --skill owner/repo --agent codex --project heard-and-booked \
      --task "что делали" --outcome worked|partial|failed|not-run --score 1..5 \
      [--sub-skill name] [--model gpt-5.5] [--session URL_или_ID] [--note "текст"]
                                                       создать файл отзыва в feedback/ГГГГ/ММ/
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import secrets
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def catalog():
    return {e["repo"]: e for e in (yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "catalog").glob("*.yaml")))}


def rating():
    p = ROOT / "data/rating.json"
    return {r["repo"]: r for r in json.loads(p.read_text(encoding="utf-8"))["rows"]} if p.exists() else {}


def cmd_top(a):
    rows = sorted(rating().values(), key=lambda r: r["rank"])
    if a.cat:
        cat = catalog()
        rows = [r for r in rows if r["category"] == a.cat or a.cat in (cat[r["repo"]].get("also") or [])]
    for r in rows[: a.n]:
        print(f"{r['rank']:>3}. {r['tier']} {r['score']:>5}  {r['repo']:<50} [{r['category']}/{r['status']}] {r['purpose_ru'][:90]}")


def cmd_search(a):
    words = [w.lower() for w in a.words]
    rt = rating()
    hits = []
    for repo, e in catalog().items():
        hay = " ".join(str(x) for x in [repo, e.get("purpose_ru"), e.get("use_cases_ru"), e.get("key_skills"), e.get("tags"), e.get("category")]).lower()
        if all(w in hay for w in words):
            hits.append((rt.get(repo, {}).get("score", 0), repo, e))
    for s, repo, e in sorted(hits, key=lambda x: -x[0]):
        print(f"{s:>5}  {repo:<50} [{e['category']}] {e.get('purpose_ru', '')[:100]}")
    if not hits:
        print("Ничего не найдено. Предложите кандидата: inbox/proposals/ (см. AGENTS.md).")


def cmd_show(a):
    p = ROOT / "cards" / (a.repo.replace("/", "__") + ".md")
    print(p.read_text(encoding="utf-8") if p.exists() else f"Нет карточки {p.relative_to(ROOT)}")


def cmd_cats(a):
    tax = yaml.safe_load((ROOT / "data/taxonomy.yaml").read_text(encoding="utf-8"))
    for cid, c in tax["categories"].items():
        print(f"{cid:<14} {tax['groups'][c['group']]:<20} {c['title']}")
    print("\nПроекты:", ", ".join(tax["projects"]))
    print("Агенты:", ", ".join(tax["agents"]))


def cmd_feedback(a):
    if a.skill not in catalog():
        sys.exit(f"{a.skill} нет в catalog/. Сначала предложите его в inbox/proposals/.")
    today = dt.date.today()
    slug = re.sub(r"[^a-z0-9]+", "-", a.skill.lower()).strip("-")
    path = ROOT / f"feedback/{today:%Y}/{today:%m}/{today}--{slug}--{a.agent}--{secrets.token_hex(3)}.md"
    meta = {"skill": a.skill, "sub_skill": a.sub_skill, "agent": a.agent, "model": a.model, "session": a.session,
            "project": a.project, "date": today.isoformat(), "task": a.task, "outcome": a.outcome, "score": a.score,
            "install_ok": a.install_ok}
    meta = {k: v for k, v in meta.items() if v is not None}
    body = a.note or "## Что получилось\n\n-\n\n## Что не получилось\n\n-\n\n## Совет следующей сессии\n\n-\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("---\n" + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False) + "---\n\n" + body + "\n", encoding="utf-8")
    print(path.relative_to(ROOT))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    t = sp.add_parser("top"); t.add_argument("n", nargs="?", type=int, default=20); t.add_argument("--cat"); t.set_defaults(f=cmd_top)
    s = sp.add_parser("search"); s.add_argument("words", nargs="+"); s.set_defaults(f=cmd_search)
    sh = sp.add_parser("show"); sh.add_argument("repo"); sh.set_defaults(f=cmd_show)
    c = sp.add_parser("cats"); c.set_defaults(f=cmd_cats)
    f = sp.add_parser("feedback")
    for k in ("skill", "agent", "task", "outcome"):
        f.add_argument(f"--{k}", required=True)
    f.add_argument("--score", type=int, required=True, choices=range(1, 6))
    for k in ("project", "sub-skill", "model", "session", "note"):
        f.add_argument(f"--{k}")
    f.add_argument("--install-ok", dest="install_ok", type=lambda v: v.lower() in ("1", "true", "yes", "да"))
    f.set_defaults(f=cmd_feedback)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
