# openaccountants/openaccountants

[GitHub](https://github.com/openaccountants/openaccountants) · Категория: [Финансы, учёт, налоги](../categories/finance.md) · [Право и комплаенс](../categories/legal.md)

**Тир A · 76.8/100 · место 17 из 94** · статус: Кандидат · куратор 8/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 579 |
| Последний push | 2026-12-28 |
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
- Безопасность: установка через curl \| sh (скрипт заявляет «no telemetry»); OpenSSF Scorecard и CI-валидация. В датасете Bloom Security свободно одно имя (GitHub priznanie-digital в slovakia-pit), и это ссылка на источник, а не команда установки.

## Оценка куратора

8/10, проверено 2026-12-28. 2000+ налоговых скилов со ссылками на закон, включая штаты США: пригодится для Heard & Booked. Лицензия AGPL. Выводы проверять у бухгалтера; hosted-коннектор не использовать.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Библиотека налоговых/бухгалтерских скиллов для 130–172 юрисдикций с консервативными допущениями и ссылками на статуты. На Reddit отзывы позитивные (пользователи импортируют скиллы), есть HN и Product Hunt; SkillCritic — с оговорками: большинство скиллов не проверены бухгалтерами, хостинговый коннектор отправляет вопросы третьей стороне, лицензия AGPL (хотя посты заявляли MIT).

- Плюс: Огромный охват юрисдикций
- Плюс: Статусы верификации (research/CPA)
- Плюс: Консервативные допущения, ссылки на нормы
- Минус: Большинство скиллов не проверены CPA
- Минус: Расхождения в лицензии (MIT в постах vs AGPL)
- Минус: Ошибка поля SS-4 в скиле Form 5472

Источники:

- [Claude Skills covering tax computation across 172 jurisdictions](https://www.reddit.com/r/ClaudeAI/comments/1slyiog/) — reddit
- [A library of 130+ open source jurisdiction-specific accounting Skills](https://www.reddit.com/r/ClaudeAI/comments/1tq6l8q/) — reddit
- [HN: Open Accountants](https://news.ycombinator.com/item?id=48233224) — hn
- [Product Hunt: Open Accountants](https://www.producthunt.com/products/open-accountants) — ph
- [SkillCritic: openaccountants/openaccountants — with caveats](https://skillcritic.com/skills/openaccountants/openaccountants/) — catalog
- [Bloom Security: Skill Rotsquatting](https://bloom.security/blog/skill-rotsquatting) — blog, 2026-12-15
- [Bloom affected-skills.csv](https://github.com/bloom-security/project-dibs/blob/main/skill-rotsquatting/affected-skills.csv) — blog, 2026-12-15
- [Issue #3231: Form 5472 SS-4 field](https://github.com/openaccountants/openaccountants/issues/3231) — issue, 2026-12-19

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 8/10.
- 2026-12-21: добавлен флаг риска по отчёту Bloom Security о rotsquatting (https://bloom.security/blog/skill-rotsquatting); issue #3231 (https://github.com/openaccountants/openaccountants/issues/3231) — скил Form 5472 указывает не то поле новой формы SS-4. Оценка без изменений: репозиторий активно исправляется.
- 2026-12-28: снят флаг rotsquatting, поставленный 2026-12-21: он был завышен. В датасете Bloom свободно только одно имя, остальные четыре ссылки под контролем владельцев, и это ссылки на источник, а не установка (https://github.com/bloom-security/project-dibs/tree/main/skill-rotsquatting). Ошибка SS-4 (#3231) не исправлена: PR #3306 закрыт без слияния (https://github.com/openaccountants/openaccountants/pull/3306).

