#!/usr/bin/env python3
"""Обновляет data/metrics.json: звёзды, форки, дата push, последний релиз, открытые issues.
Отмечает в data/updates.md репозитории, у которых с прошлого раза появился новый релиз или push.
Токен: GITHUB_TOKEN или GH_TOKEN (в Actions выдаётся автоматически).
"""
from __future__ import annotations

import datetime as dt
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")


def gh(path):
    req = urllib.request.Request(f"https://api.github.com/{path}", headers={
        "Accept": "application/vnd.github+json", "User-Agent": "business-skills-index",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def main():
    mp = ROOT / "data/metrics.json"
    old = json.loads(mp.read_text(encoding="utf-8")) if mp.exists() else {}
    new, notes = {}, []
    for p in sorted((ROOT / "catalog").glob("*.yaml")):
        repo = yaml.safe_load(p.read_text(encoding="utf-8"))["repo"]
        d = gh(f"repos/{repo}")
        if not d:
            notes.append(f"- {repo}: репозиторий недоступен (удалён, переименован или закрыт)")
            new[repo] = {**old.get(repo, {}), "missing": True}
            continue
        rel = gh(f"repos/{repo}/releases/latest") or {}
        m = {"stars": d["stargazers_count"], "forks": d["forks_count"], "open_issues": d["open_issues_count"],
             "pushed_at": d["pushed_at"], "archived": d["archived"],
             "license": (d.get("license") or {}).get("spdx_id") or "none",
             "release": rel.get("tag_name"), "release_at": rel.get("published_at"),
             "renamed_to": d["full_name"] if d["full_name"].lower() != repo.lower() else None}
        o = old.get(repo, {})
        if o:
            if m["release"] and m["release"] != o.get("release"):
                notes.append(f"- {repo}: новый релиз {m['release']} ({(m['release_at'] or '')[:10]})")
            elif (m["pushed_at"] or "") > (o.get("pushed_at") or ""):
                notes.append(f"- {repo}: обновления (push {m['pushed_at'][:10]}), звёзды {o.get('stars')} → {m['stars']}")
            if m["archived"] and not o.get("archived"):
                notes.append(f"- {repo}: репозиторий заархивирован")
        new[repo] = m
    mp.write_text(json.dumps(new, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    if notes:
        up = ROOT / "data/updates.md"
        header = "# Обновления репозиториев из индекса\n\nНовые записи сверху. Файл пишет scripts/metrics.py.\n"
        body = up.read_text(encoding="utf-8").replace(header, "", 1) if up.exists() else ""
        up.write_text(header + f"\n## {dt.date.today()}\n\n" + "\n".join(notes) + "\n" + body, encoding="utf-8")
    print(f"metrics: {len(new)} репозиториев, событий: {len(notes)}")


if __name__ == "__main__":
    main()
