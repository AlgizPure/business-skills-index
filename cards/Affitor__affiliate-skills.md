# Affitor/affiliate-skills

[GitHub](https://github.com/Affitor/affiliate-skills) · Категория: [Заработок и запуск продукта](../categories/monetization.md) · [Маркетинг и контент](../categories/marketing.md)

**Тир B · 60.3/100 · место 53 из 74** · статус: Кандидат · куратор 6/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 837 |
| Последний push | 2026-10-19 |
| Лицензия | MIT |
| Скилов внутри | 55 |
| Формат | skill-md |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

~52 скила для аффилиат-маркетинга по воронке: поиск программ, контент, блог, лендинги, деплой, аналитика с замкнутым циклом оптимизации.

## Как использовать

- Поиск и сравнение партнёрских программ
- Обзорные и сравнительные статьи
- Сборка и деплой лендинга на GitHub Pages
- Проверка FTC-комплаенса раскрытия

## Ключевые скилы

`affiliate-program-search`, `comparison-post-writer`, `affiliate-blog-builder`, `funnel-planner`, `grand-slam-offer`, `compliance-checker`, `content-decay-detector`, `github-pages-deployer`

## Установка

```bash
npx skills add Affitor/affiliate-skills; или git clone https://github.com/Affitor/affiliate-skills.git ~/.claude/skills/affiliate-skills && ./setup; OpenClaw: clawhub install affiliate-skills
```

## Совместимость

- claude-code: declared
- gemini-cli: declared
- cursor: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: API каталога openaffiliate.dev / Affitor (промо автора), локальный демон affiliate-check
- Риск: research-скилы ходят на list.affitor.com
- Безопасность: корневой скил запускает фоновый демон и ходит к внешнему API openaffiliate.dev — проверить

## Оценка куратора

6/10, проверено 2026-12-11. Широкий охват с evals, но нишевый и завязан на сервис автора. Типизированные input/output, registry.json, evals-скрипт; часть скилов шаблонная.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

45–52 скилла для партнёрского маркетинга по всей воронке (research → контент → лендинги → аналитика). Hysenlabs хвалит механизм цепочек (suggested_next) и опору на реальные источники; Show HN — 3 комментария. Скилл исследования программ опирается на базу list.affitor.com автора.

- Плюс: Продуманные цепочки скиллов по воронке
- Плюс: FTC-дисклеймеры, MIT
- Минус: Установка через curl bun \| bash (#37)
- Минус: Данные по программам — из сервиса автора

Источники:

- [hysenlabs: Affitor affiliate-skills review](https://hysenlabs.com/projects/affitor-affiliate-skills) — blog
- [Show HN: AI Skills for Affiliate Marketing](https://news.ycombinator.com/item?id=47420553) — hn
- [GitHub issue #37: curl bun install \| bash](https://github.com/Affitor/affiliate-skills/issues/37) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 6/10.

