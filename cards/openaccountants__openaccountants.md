# openaccountants/openaccountants

[GitHub](https://github.com/openaccountants/openaccountants) · Категория: [Финансы, учёт, налоги](../categories/finance.md) · [Право и комплаенс](../categories/legal.md)

**Тир A · 76.7/100 · место 18 из 74** · статус: Кандидат · куратор 8/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 549 |
| Последний push | 2026-12-11 |
| Лицензия | AGPL-3.0 |
| Скилов внутри | 2619 |
| Формат | mixed |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Более 2000 налоговых скилов по 190+ странам и штатам, каждая цифра со ссылкой на закон; часть одобрена лицензированными бухгалтерами, плюс калькуляторы и MCP-сервер.

## Как использовать

- Налоговые обязательства компании при выходе в новую страну
- Корпоративный налог, payroll и social security по юрисдикции
- Налоговое резидентство и трансфертное ценообразование
- Регистрация компании за рубежом

## Ключевые скилы

`<cc>-tax-overview`, `<cc>-corporate-tax`, `<cc>-payroll-social`, `<cc>-company-formation`, `<cc>-transfer-pricing`, `<cc>-tax-residency`, `990-returns`, `uk-statutory-residence-test`

## Установка

```bash
curl -fsSL https://raw.githubusercontent.com/openaccountants/openaccountants/main/agent-skills/install.sh | sh -s -- <коды стран> --to ./.claude/skills; либо Claude Code-маркетплейс (.claude-plugin/marketplace.json) или MCP-плагин (openaccountants.com/connect, Python MCP-сервер из mcp/)
```

## Совместимость

- claude-code: declared
- claude-ai: declared
- cursor: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: MCP-сервер/плагин OpenAccountants для актуальных одобренных версий; лицензия AGPL-3.0 (код) + собственная лицензия на контент
- Риск: hosted MCP отправляет налоговые вопросы третьей стороне
- Безопасность: установка через curl \| sh (скрипт заявляет «no telemetry»); OpenSSF Scorecard и CI-валидация

## Оценка куратора

8/10, проверено 2026-12-11. 2000+ налоговых скилов со ссылками на закон, включая штаты США: пригодится для Heard & Booked. Лицензия AGPL. Выводы проверять у бухгалтера; hosted-коннектор не использовать.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Библиотека налоговых/бухгалтерских скиллов для 130–172 юрисдикций с консервативными допущениями и ссылками на статуты. На Reddit отзывы позитивные (пользователи импортируют скиллы), есть HN и Product Hunt; SkillCritic — с оговорками: большинство скиллов не проверены бухгалтерами, хостинговый коннектор отправляет вопросы третьей стороне, лицензия AGPL (хотя посты заявляли MIT).

- Плюс: Огромный охват юрисдикций
- Плюс: Статусы верификации (research/CPA)
- Плюс: Консервативные допущения, ссылки на нормы
- Минус: Большинство скиллов не проверены CPA
- Минус: Расхождения в лицензии (MIT в постах vs AGPL)

Источники:

- [Claude Skills covering tax computation across 172 jurisdictions](https://www.reddit.com/r/ClaudeAI/comments/1slyiog/) — reddit
- [A library of 130+ open source jurisdiction-specific accounting Skills](https://www.reddit.com/r/ClaudeAI/comments/1tq6l8q/) — reddit
- [HN: Open Accountants](https://news.ycombinator.com/item?id=48233224) — hn
- [Product Hunt: Open Accountants](https://www.producthunt.com/products/open-accountants) — ph
- [SkillCritic: openaccountants/openaccountants — with caveats](https://skillcritic.com/skills/openaccountants/openaccountants/) — catalog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 8/10.

