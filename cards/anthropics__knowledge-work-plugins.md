# anthropics/knowledge-work-plugins

[GitHub](https://github.com/anthropics/knowledge-work-plugins) · Категория: [Операции и управление](../categories/operations.md) · [Продажи, outbound, GTM](../categories/sales.md) · [Финансы, учёт, налоги](../categories/finance.md) · [Маркетинг и контент](../categories/marketing.md) · [Право и комплаенс](../categories/legal.md)

**Тир S · 92.6/100 · место 1 из 94** · статус: Кандидат · куратор 9/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 38730 |
| Последний push | 2026-12-18 |
| Лицензия | Apache-2.0 |
| Скилов внутри | 256 |
| Формат | marketplace |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Официальные плагины Anthropic по ролям (sales, finance, legal, HR, marketing, data, ops, engineering) плюс партнёрские (Slack, Zoom, Carta и др.) для Cowork.

## Как использовать

- Подготовка к звонку и research аккаунта для продаж
- Close management и SOX-тестирование в финансах
- Compliance check договоров для юристов
- Построение дашбордов и анализ данных

## Ключевые скилы

`account-research`, `call-prep`, `close-management`, `compliance-check`, `competitive-intelligence`, `build-dashboard`, `campaign-plan`, `create-cowork-plugin`

## Установка

```bash
Из Cowork (claude.com/plugins) или в Claude Code: claude plugin marketplace add anthropics/knowledge-work-plugins и claude plugin install sales@knowledge-work-plugins
```

## Совместимость

- cowork: declared
- claude-code: declared
- claude-ai: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Коннекторы MCP к CRM/Slack/Zoom/Carta и др. (часть — платные SaaS); bio-research требует Nextflow/Docker
- Безопасность: в bio-research подсказка установки curl -s https://get.nextflow.io \| bash; остальное не замечено

## Оценка куратора

9/10, проверено 2026-12-28. Лучшая отправная точка для ведения бизнеса. Это официальные плагины Anthropic по ролям: small-business, sales, finance, marketing, operations, legal, product-management. Полную пользу дают с подключёнными CRM и таблицами. Для Heard & Booked и клиник сначала смотреть small-business, sales и operations.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: positive.

Официальные плагины Anthropic для Claude Cowork/Code по функциям (sales, finance, legal, marketing, PM, data и др.). В обзорах и на Reddit Data Analysis, Productivity и Sales называют самыми полезными «из коробки», остальным нужна настройка под компанию; ценность сильно зависит от подключённых коннекторов (CRM, хранилища данных).

- Плюс: Официальный источник, активное сопровождение
- Плюс: Структура skills+commands+connectors+subagents
- Плюс: Sales/Data/Productivity работают почти без настройки (по отзывам)
- Минус: Вертикальные плагины (HR, Ops, финуслуги) — каркасы, требуют контекста компании
- Минус: Без платных коннекторов (CRM, Snowflake и т.п.) ценность падает
- Минус: Есть сообщения о излишне уверенных выводах и рискованных действиях

Источники:

- [Rating Claude Cowork Plugins. Full Tier List of 21 plugins](https://www.reddit.com/r/ClaudeCowork/comments/1rz4jft/rating_claude_cowork_plugins_full_tier_list_of_21/) — reddit
- [SkillCritic: anthropics/knowledge-work-plugins — with caveats](https://skillcritic.com/skills/anthropics/knowledge-work-plugins/) — catalog
- [mrkeyoor: knowledge-work-plugins](https://mrkeyoor.com/repos/knowledge-work-plugins/) — blog
- [Claude World: Anthropic Knowledge Work Plugins overview](https://claude-world.com/articles/anthropic-knowledge-work-plugins-overview/) — blog
- [HN: Anthropic – Legal Productivity Plugin](https://news.ycombinator.com/item?id=46883133) — hn
- [GitHub issue #1470: invoice-chase sends reminders on disputed invoices](https://github.com/anthropics/knowledge-work-plugins/issues/1470) — issue
- [MOIC: We Tested Five Popular Marketing Skills for Claude](https://www.moicdigital.com/blog/claude-marketing-skills-test) — blog, 2026-12-22

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 9/10.
- 2026-12-28: маркетинговый пак вошёл в слепой тест MOIC (https://www.moicdigital.com/blog/claude-marketing-skills-test): явного выигрыша перед Claude без скилов нет. Вывод общий по пяти пакам, оценка без изменений.

