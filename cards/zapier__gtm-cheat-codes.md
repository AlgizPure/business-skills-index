# zapier/gtm-cheat-codes

[GitHub](https://github.com/zapier/gtm-cheat-codes) · Категория: [Продажи, outbound, GTM](../categories/sales.md) · [Обработка лидов и обслуживание клиентов](../categories/operations.md)

**Тир B · 64.7/100 · место 25 из 46** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 374 |
| Последний push | 2026-07-13 |
| Лицензия | MIT |
| Скилов внутри | 21 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Полевое руководство GTM-команд Zapier: 21 скил для планирования кампаний, CRM-контекста, клиентских кейсов, триажа входящих и проверяемых агентных воркфлоу с одобрением.

## Как использовать

- Пакет материалов кампании из брифа
- Постмортем кампании по данным
- Ежедневная обработка лидов и маршрутизация владельцу аккаунта
- Поиск social proof и написание customer stories

## Ключевые скилы

`mega-campaign-generator`, `campaign-postmortem`, `daily-lead-steward`, `find-lead-account-owner`, `customer-story-writer`, `named-account-trigger-radar`, `cross-crm-opportunity-sync`, `install-zapier`

## Установка

```bash
git clone и использовать как Claude Code-плагин (.claude-plugin/plugin.json) или скопировать нужные папки skills/<категория>/<skill> в ~/.claude/skills; для действий подключить Zapier MCP (скил install-zapier)
```

## Совместимость

- claude-code: declared
- codex: declared
- cursor: declared
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Zapier MCP / Zapier SDK (платная подписка Zapier), CRM, Google Sheets
- Безопасность: не замечено; акцент на approval gates и audit trail

## Оценка куратора

7/10, проверено 2026-12-11. Зрелые enterprise-паттерны от Zapier, но привязка к Zapier. Ориентирован на governance и реальные бизнес-процессы; тестов нет, обновлялся в июне 2026.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: positive.

Полевое руководство Zapier для GTM-команд: 14 воспроизводимых workflow как agent skills (планирование кампаний, CRM-контекст, customer proof). Hysenlabs: стоит внедрять командам, у которых уже есть CRM/хелпдеск и Codex/Claude Code; слабость — контроль процессов остаётся на команде, нет релизов. Блог Zapier популяризирует подход.

- Плюс: Ревьюируемые workflow, MIT
- Плюс: Реальный опыт GTM-команды Zapier
- Минус: Нужны свои CRM/хелпдеск и интеграции
- Минус: Это инструкции, а не runtime; нет релизов

Источники:

- [hysenlabs: gtm-cheat-codes review](https://hysenlabs.com/projects/zapier-gtm-cheat-codes) — blog
- [Zapier blog: Agent skills for GTM](https://zapier.com/blog/agent-skills-for-gtm/) — blog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 7/10.

