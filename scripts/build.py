#!/usr/bin/env python3
"""Сборка индекса: проверка данных, расчёт рейтинга, генерация README, таблиц и карточек.

Запуск: python3 scripts/build.py            # проверить и пересобрать
        python3 scripts/build.py --check    # только проверить (для CI и сессий перед push)
Источник истины: catalog/*.yaml, feedback/**/*.md, data/metrics.json, data/taxonomy.yaml.
Сгенерированные файлы (не править руками): README.md (между маркерами), RATING.md,
categories/*.md, cards/*.md, FEEDBACK.md, data/rating.csv, data/rating.json, data/history.csv.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import math
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TODAY = dt.date.today()

REQUIRED_CATALOG = ["repo", "category", "status", "purpose_ru", "curator"]
REQUIRED_FEEDBACK = ["skill", "agent", "date", "outcome", "score", "task"]
OUTCOMES = {"worked": "работает", "partial": "частично", "failed": "не работает", "not-run": "не запустился"}
BEGIN, END = "<!-- BEGIN:GENERATED -->", "<!-- END:GENERATED -->"


def load_yaml(p: Path):
    with p.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def parse_front_matter(p: Path):
    text = p.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
    if not m:
        raise ValueError("нет YAML front matter между строками ---")
    meta = yaml.safe_load(m.group(1)) or {}
    return meta, m.group(2).strip()


def repo_id(repo: str) -> str:
    return repo.replace("/", "__")


def as_date(v):
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    if isinstance(v, str) and v:
        return dt.date.fromisoformat(v[:10])
    return None


# ---------------------------------------------------------------- загрузка

def load_all():
    errors: list[str] = []
    tax = load_yaml(ROOT / "data/taxonomy.yaml")
    cats, statuses, agents = tax["categories"], tax["statuses"], set(tax["agents"])
    metrics = {}
    mp = ROOT / "data/metrics.json"
    if mp.exists():
        metrics = json.loads(mp.read_text(encoding="utf-8"))

    catalog = {}
    for p in sorted((ROOT / "catalog").glob("*.yaml")):
        try:
            e = load_yaml(p) or {}
        except Exception as ex:  # noqa: BLE001
            errors.append(f"{p.name}: YAML не читается: {ex}")
            continue
        for k in REQUIRED_CATALOG:
            if k not in e:
                errors.append(f"{p.name}: нет поля {k}")
        if p.stem != repo_id(e.get("repo", "")):
            errors.append(f"{p.name}: имя файла должно быть {repo_id(e.get('repo', ''))}.yaml")
        if e.get("category") not in cats:
            errors.append(f"{p.name}: неизвестная категория {e.get('category')}")
        for c in e.get("also", []) or []:
            if c not in cats:
                errors.append(f"{p.name}: неизвестная доп. категория {c}")
        if e.get("status") not in statuses:
            errors.append(f"{p.name}: неизвестный статус {e.get('status')}")
        sc = (e.get("curator") or {}).get("score")
        if not isinstance(sc, (int, float)) or not 0 <= sc <= 10:
            errors.append(f"{p.name}: curator.score должен быть числом 0..10")
        catalog[e.get("repo")] = e

    feedback = []
    for p in sorted((ROOT / "feedback").rglob("*.md")):
        if p.name.lower() == "readme.md":
            continue
        rel = p.relative_to(ROOT)
        try:
            meta, body = parse_front_matter(p)
        except Exception as ex:  # noqa: BLE001
            errors.append(f"{rel}: {ex}")
            continue
        for k in REQUIRED_FEEDBACK:
            if k not in meta:
                errors.append(f"{rel}: нет поля {k}")
        if meta.get("skill") not in catalog:
            errors.append(f"{rel}: skill '{meta.get('skill')}' нет в catalog/ (сначала предложите его в inbox/proposals)")
        if meta.get("agent") not in agents:
            errors.append(f"{rel}: agent '{meta.get('agent')}' не из списка {sorted(agents)}")
        if meta.get("outcome") not in OUTCOMES:
            errors.append(f"{rel}: outcome должен быть одним из {list(OUTCOMES)}")
        s = meta.get("score")
        if not isinstance(s, int) or not 1 <= s <= 5:
            errors.append(f"{rel}: score — целое 1..5")
        d = None
        try:
            d = as_date(meta.get("date"))
        except Exception:  # noqa: BLE001
            pass
        if not d:
            errors.append(f"{rel}: date в формате YYYY-MM-DD")
        elif d > TODAY + dt.timedelta(days=1):
            errors.append(f"{rel}: дата в будущем")
        meta["_date"], meta["_body"], meta["_path"] = d, body, str(rel)
        feedback.append(meta)
    return tax, catalog, metrics, feedback, errors


# ---------------------------------------------------------------- рейтинг

def maintenance_score(pushed):
    d = as_date(pushed)
    if not d:
        return 0.3
    age = (TODAY - d).days
    if age <= 30:
        return 1.0
    if age <= 90:
        return 0.8
    if age <= 180:
        return 0.5
    if age <= 365:
        return 0.25
    return 0.05


def popularity_score(stars):
    if not stars:
        return 0.0
    return min(1.0, math.log10(stars + 1) / math.log10(50000))


def field_score(prior: float, items):
    """Байесовское сглаживание к оценке куратора: k=2 «виртуальных» отзыва; полураспад веса 120 дней."""
    k = 2.0
    num, den = k * prior, k
    for f in items:
        age = max(0, (TODAY - f["_date"]).days) if f.get("_date") else 365
        w = 0.5 ** (age / 120)
        s = (f["score"] - 1) / 4
        if f["outcome"] == "failed":
            s = min(s, 0.25)
        elif f["outcome"] == "not-run":
            s = min(s, 0.1)
        num += w * s
        den += w
    return num / den


def penalties(e):
    p = 0
    lic = (e.get("license") or "none").lower()
    if lic in ("none", "noassertion", "нет", ""):
        p += 4
    p += min(9, 3 * len(e.get("risk_flags") or []))
    return p


def tier(score):
    for t, lim in (("S", 80), ("A", 70), ("B", 60), ("C", 45)):
        if score >= lim:
            return t
    return "D"


def compute(catalog, metrics, feedback):
    by_skill: dict[str, list] = {}
    for f in feedback:
        by_skill.setdefault(f["skill"], []).append(f)
    rows = []
    for repo, e in catalog.items():
        m = metrics.get(repo, {})
        cur = float(e["curator"]["score"]) / 10
        fb = by_skill.get(repo, [])
        fs = field_score(cur, fb)
        ms = maintenance_score(m.get("pushed_at") or e.get("last_update"))
        ps = popularity_score(m.get("stars") or e.get("stars"))
        total = 100 * (0.40 * cur + 0.30 * fs + 0.15 * ms + 0.15 * ps) - penalties(e)
        if e["status"] == "rejected":
            total = min(total, 40)
        total = round(max(0, min(100, total)), 1)
        n = len(fb)
        conf = "высокая" if n >= 5 else "средняя" if n >= 2 else "низкая" if n == 1 else "нет отзывов"
        used = sorted({p for p in (e.get("used_in") or [])} | {f.get("project") for f in fb if f.get("project")})
        agents_ok = sorted({f["agent"] for f in fb if f["outcome"] in ("worked", "partial")})
        rows.append({
            "repo": repo, "id": repo_id(repo), "category": e["category"], "status": e["status"],
            "score": total, "tier": tier(total), "curator": e["curator"]["score"],
            "field": round(fs * 10, 1), "feedback_n": n, "confidence": conf,
            "worked": sum(f["outcome"] == "worked" for f in fb),
            "partial": sum(f["outcome"] == "partial" for f in fb),
            "failed": sum(f["outcome"] in ("failed", "not-run") for f in fb),
            "stars": m.get("stars") or e.get("stars") or 0,
            "pushed_at": (m.get("pushed_at") or e.get("last_update") or "")[:10] if isinstance(m.get("pushed_at") or e.get("last_update") or "", str) else str(m.get("pushed_at") or e.get("last_update")),
            "license": e.get("license") or "none", "used_in": used, "agents_ok": agents_ok,
            "skills_count": e.get("skills_count"), "purpose_ru": e.get("purpose_ru", ""),
        })
    rows.sort(key=lambda r: (-r["score"], -r["stars"]))
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    return rows, by_skill


# ---------------------------------------------------------------- вывод

def md_escape(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def short(s: str, n=110):
    s = md_escape(s)
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def status_label(tax, s):
    return tax["statuses"].get(s, s)


def table(rows, tax, with_cat=True, limit=None):
    head = "| # | Репозиторий | Тир | Балл | Куратор | Практика | Отзывы | Статус |" + (" Категория |" if with_cat else "") + " Назначение |\n"
    head += "|---:|---|:---:|---:|---:|---:|---:|---|" + ("---|" if with_cat else "") + "---|\n"
    out = []
    for r in rows[: limit or len(rows)]:
        cat = tax["categories"][r["category"]]["title"]
        fbtxt = f"{r['feedback_n']} ({r['worked']}✓/{r['failed']}✗)" if r["feedback_n"] else "—"
        line = (f"| {r['rank']} | [{r['repo']}](cards/{r['id']}.md) | **{r['tier']}** | {r['score']} | {r['curator']} | "
                f"{r['field'] if r['feedback_n'] else '—'} | {fbtxt} | {status_label(tax, r['status'])} |")
        if with_cat:
            line += f" {cat} |"
        line += f" {short(r['purpose_ru'])} |"
        out.append(line)
    return head + "\n".join(out) + "\n"


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8")


def fix_links(md: str, prefix: str) -> str:
    return md.replace("](cards/", f"]({prefix}cards/")


def stale_generated(tax, catalog):
    keep_cards = {repo_id(repo) + ".md" for repo in catalog}
    keep_cats = {cid + ".md" for cid in tax["categories"]}
    stale = [p for p in sorted((ROOT / "cards").glob("*.md")) if p.name not in keep_cards]
    stale += [p for p in sorted((ROOT / "categories").glob("*.md")) if p.name not in keep_cats]
    return stale


def render(tax, catalog, rows, by_skill, feedback):
    for p in stale_generated(tax, catalog):
        p.unlink()
    cats = tax["categories"]
    groups = tax["groups"]
    stamp = TODAY.isoformat()

    # RATING.md
    rating = [f"# Полный рейтинг персональной библиотеки скилов Альгиза\n\nОбновлено: {stamp}. Всего: {len(rows)}. "
              "Методика — [METHODOLOGY.md](METHODOLOGY.md). Таблица с поиском и сортировкой: [data/rating.csv](data/rating.csv).\n\n"]
    rating.append(table(rows, tax))
    write(ROOT / "RATING.md", "".join(rating))

    # categories/*.md
    for cid, c in cats.items():
        rs = [r for r in rows if r["category"] == cid or cid in (catalog[r["repo"]].get("also") or [])]
        txt = f"# {c['title']}\n\nРаздел: {groups[c['group']]}. Позиций: {len(rs)}. Обновлено: {stamp}.\n\n"
        if rs:
            txt += fix_links(table(rs, tax, with_cat=False), "../")
            txt += "\n## Кратко по каждому\n\n"
            for r in rs:
                e = catalog[r["repo"]]
                txt += f"### [{r['repo']}](../cards/{r['id']}.md) — {r['tier']} {r['score']}\n\n{md_escape(e.get('purpose_ru'))}\n\n"
                uc = e.get("use_cases_ru") or []
                if uc:
                    txt += "".join(f"- {md_escape(u)}\n" for u in uc[:4]) + "\n"
                v = (e.get("curator") or {}).get("verdict_ru")
                if v:
                    txt += f"Вердикт куратора: {md_escape(v)}\n\n"
        else:
            txt += "Пока пусто.\n"
        write(ROOT / f"categories/{cid}.md", txt)

    # cards/*.md
    for r in rows:
        e = catalog[r["repo"]]
        cur = e.get("curator") or {}
        L = [f"# {r['repo']}\n",
             f"[GitHub](https://github.com/{r['repo']}) · Категория: [{cats[r['category']]['title']}](../categories/{r['category']}.md)"
             + "".join(f" · [{cats[a]['title']}](../categories/{a}.md)" for a in (e.get("also") or [])) + "\n",
             f"**Тир {r['tier']} · {r['score']}/100 · место {r['rank']} из {len(rows)}** · статус: {status_label(tax, r['status'])} · "
             f"куратор {r['curator']}/10 · практика {r['field'] if r['feedback_n'] else '—'}/10 · отзывов сессий: {r['feedback_n']} ({r['confidence']})\n",
             "| Параметр | Значение |\n|---|---|",
             f"| Звёзды | {r['stars']} |", f"| Последний push | {r['pushed_at'] or '—'} |",
             f"| Лицензия | {e.get('license') or 'none'} |",
             f"| Скилов внутри | {e.get('skills_count') if e.get('skills_count') is not None else '—'} |",
             f"| Формат | {e.get('format') or '—'} |",
             f"| Язык | {e.get('language') or '—'} |",
             f"| Где используем | {', '.join(tax['projects'].get(p, p) for p in r['used_in']) or '—'} |",
             f"| Агенты, где сработало | {', '.join(r['agents_ok']) or '—'} |", ""]
        L.append(f"## Назначение\n\n{md_escape(e.get('purpose_ru'))}\n")
        if e.get("use_cases_ru"):
            L.append("## Как использовать\n\n" + "".join(f"- {md_escape(u)}\n" for u in e["use_cases_ru"]))
        if e.get("key_skills"):
            L.append("## Ключевые скилы\n\n" + ", ".join(f"`{md_escape(k)}`" for k in e["key_skills"]) + "\n")
        if e.get("install"):
            L.append("## Установка\n\n```bash\n" + str(e["install"]).strip() + "\n```\n")
        ag = e.get("agents") or {}
        if ag:
            L.append("## Совместимость\n\n" + "\n".join(f"- {k}: {v}" for k, v in ag.items()) + "\n\n"
                     "declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.\n")
        deps = e.get("deps") or []
        risks = e.get("risk_flags") or []
        if deps or risks or e.get("security_ru"):
            L.append("## Зависимости и риски\n")
            L += [f"- Зависимость: {md_escape(d)}" for d in deps]
            L += [f"- Риск: {md_escape(x)}" for x in risks]
            if e.get("security_ru"):
                L.append(f"- Безопасность: {md_escape(e['security_ru'])}")
            L.append("")
        L.append("## Оценка куратора\n")
        L.append(f"{cur.get('score')}/10, проверено {cur.get('reviewed_at', '—')}. {md_escape(cur.get('verdict_ru', ''))}\n")
        if cur.get("evidence"):
            L.append("Основание: " + md_escape(cur["evidence"]) + "\n")
        ext = e.get("reviews") or {}
        if ext.get("summary_ru") or ext.get("sources"):
            L.append("## Внешние отзывы\n")
            if ext.get("sentiment"):
                L.append(f"Тональность: {ext['sentiment']}.\n")
            if ext.get("summary_ru"):
                L.append(md_escape(ext["summary_ru"]) + "\n")
            for pr in ext.get("pros_ru") or []:
                L.append(f"- Плюс: {md_escape(pr)}")
            for cn in ext.get("cons_ru") or []:
                L.append(f"- Минус: {md_escape(cn)}")
            if ext.get("sources"):
                L.append("\nИсточники:\n")
                for s in ext["sources"]:
                    L.append(f"- [{md_escape(s.get('title') or s['url'])}]({s['url']})" + (f" — {s.get('type')}, {s.get('date')}" if s.get("date") else (f" — {s.get('type')}" if s.get("type") else "")))
            L.append("")
        fb = sorted(by_skill.get(r["repo"], []), key=lambda f: f["_date"] or dt.date.min, reverse=True)
        L.append("## Отзывы сессий\n")
        if fb:
            L.append("| Дата | Агент | Проект | Задача | Итог | Оценка | Файл |\n|---|---|---|---|---|---:|---|")
            for f in fb:
                L.append(f"| {f['_date']} | {f['agent']} | {f.get('project') or '—'} | {short(f['task'], 80)} | {OUTCOMES[f['outcome']]} | {f['score']}/5 | [открыть](../{f['_path']}) |")
            L.append("")
        else:
            L.append("Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).\n")
        if cur.get("history"):
            L.append("## История решений куратора\n")
            L += [f"- {md_escape(h)}" for h in cur["history"]]
            L.append("")
        write(ROOT / f"cards/{r['id']}.md", "\n".join(L) + "\n")

    # FEEDBACK.md — журнал отзывов
    fl = sorted(feedback, key=lambda f: f["_date"] or dt.date.min, reverse=True)
    t = f"# Журнал отзывов сессий\n\nВсего: {len(fl)}. Обновлено: {stamp}.\n\n"
    if fl:
        t += "| Дата | Скил | Агент | Проект | Итог | Оценка | Файл |\n|---|---|---|---|---|---:|---|\n"
        for f in fl:
            t += f"| {f['_date']} | [{f['skill']}](cards/{repo_id(f['skill'])}.md) | {f['agent']} | {f.get('project') or '—'} | {OUTCOMES[f['outcome']]} | {f['score']}/5 | [открыть]({f['_path']}) |\n"
    else:
        t += "Отзывов пока нет.\n"
    write(ROOT / "FEEDBACK.md", t)

    # README — генерируемая часть
    used = [r for r in rows if r["status"] in ("in-use", "trial")]
    g = [f"Обновлено: {stamp} · позиций в индексе: {len(rows)} · отзывов сессий: {len(feedback)}\n"]
    g.append("### Используем и пробуем\n")
    if used:
        g.append("| Репозиторий | Статус | Балл | Где | Назначение |\n|---|---|---:|---|---|\n" + "".join(
            f"| [{r['repo']}](cards/{r['id']}.md) | {status_label(tax, r['status'])} | {r['score']} | {', '.join(r['used_in']) or '—'} | {short(r['purpose_ru'], 90)} |\n" for r in used))
    else:
        g.append("Пока ничего не переведено в статус «Используем» или «В пробе».\n")
    g.append("\n### Топ-20 общего рейтинга\n\n" + table(rows, tax, limit=20))
    g.append("\nПолный список — [RATING.md](RATING.md).\n\n### По разделам\n")
    for gid, gt in groups.items():
        items = [(cid, c) for cid, c in cats.items() if c["group"] == gid]
        g.append(f"\n**{gt}**\n\n")
        for cid, c in items:
            rs = [r for r in rows if r["category"] == cid or cid in (catalog[r["repo"]].get("also") or [])]
            best = rs[0] if rs else None
            g.append(f"- [{c['title']}](categories/{cid}.md) — {len(rs)}" + (f"; лидер: [{best['repo']}](cards/{best['id']}.md) ({best['tier']} {best['score']})" if best else "") + "\n")
    gen = "".join(g)
    rp = ROOT / "README.md"
    readme = rp.read_text(encoding="utf-8") if rp.exists() else f"{BEGIN}\n{END}\n"
    if BEGIN in readme and END in readme:
        pre, rest = readme.split(BEGIN, 1)
        _, post = rest.split(END, 1)
        readme = pre + BEGIN + "\n" + gen + "\n" + END + post
    write(rp, readme)

    # CSV / JSON / история
    cols = ["rank", "repo", "tier", "score", "curator", "field", "feedback_n", "worked", "partial", "failed",
            "status", "category", "stars", "pushed_at", "license", "skills_count", "used_in", "purpose_ru"]
    import io
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(cols)
    for r in rows:
        w.writerow([";".join(r[c]) if isinstance(r[c], list) else r[c] for c in cols])
    write(ROOT / "data/rating.csv", buf.getvalue())

    jp = ROOT / "data/rating.json"
    prev = {}
    if jp.exists():
        try:
            prev = {x["repo"]: x for x in json.loads(jp.read_text(encoding="utf-8"))["rows"]}
        except Exception:  # noqa: BLE001
            prev = {}
    hp = ROOT / "data/history.csv"
    hist = hp.read_text(encoding="utf-8") if hp.exists() else "date,repo,old_score,new_score,old_tier,new_tier,feedback_n\n"
    changed = False
    for r in rows:
        p = prev.get(r["repo"])
        if p is None or abs(p["score"] - r["score"]) >= 1.0 or p["tier"] != r["tier"]:
            hist += f"{stamp},{r['repo']},{p['score'] if p else ''},{r['score']},{p['tier'] if p else ''},{r['tier']},{r['feedback_n']}\n"
            changed = True
    if changed or not hp.exists():
        write(hp, hist)
    if changed or not jp.exists() or set(prev) != set(catalog):
        write(jp, json.dumps({"generated": stamp, "rows": rows}, ensure_ascii=False, indent=1) + "\n")


def export_site(tax, catalog, rows, by_skill, metrics):
    """data/site.json — всё для витрины на GitHub Pages (site/)."""
    items = []
    for r in rows:
        e = catalog[r["repo"]]
        fb = sorted(by_skill.get(r["repo"], []), key=lambda f: f["_date"] or dt.date.min, reverse=True)
        items.append({**r,
                      "also": e.get("also") or [], "type": e.get("type"), "tags": e.get("tags") or [],
                      "use_cases_ru": e.get("use_cases_ru") or [], "key_skills": e.get("key_skills") or [],
                      "install": e.get("install"), "agents": e.get("agents") or {}, "deps": e.get("deps") or [],
                      "risk_flags": e.get("risk_flags") or [], "security_ru": e.get("security_ru"),
                      "format": e.get("format"), "language": e.get("language"),
                      "verdict_ru": (e.get("curator") or {}).get("verdict_ru"),
                      "reviewed_at": str((e.get("curator") or {}).get("reviewed_at") or ""),
                      "history": (e.get("curator") or {}).get("history") or [],
                      "reviews": e.get("reviews") or {},
                      "release": (metrics.get(r["repo"]) or {}).get("release"),
                      "feedback": [{"date": str(f["_date"]), "agent": f["agent"], "model": f.get("model"),
                                    "project": f.get("project"), "sub_skill": f.get("sub_skill"), "task": f["task"],
                                    "outcome": f["outcome"], "score": f["score"], "path": f["_path"],
                                    "body": f["_body"][:1500]} for f in fb]})
    site = {"generated": TODAY.isoformat(), "groups": tax["groups"], "categories": tax["categories"],
            "statuses": tax["statuses"], "projects": tax["projects"], "items": items}
    write(ROOT / "data/site.json", json.dumps(site, ensure_ascii=False, indent=1) + "\n")


def main():
    tax, catalog, metrics, feedback, errors = load_all()
    if errors:
        print("Ошибки данных:")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    rows, by_skill = compute(catalog, metrics, feedback)
    print(f"OK: каталог {len(catalog)}, отзывов {len(feedback)}")
    if "--check" in sys.argv:
        return
    render(tax, catalog, rows, by_skill, feedback)
    export_site(tax, catalog, rows, by_skill, metrics)
    print("Сгенерировано.")


if __name__ == "__main__":
    main()
