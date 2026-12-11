# Firmable/firmable-mcp-gtm-skills

[GitHub](https://github.com/Firmable/firmable-mcp-gtm-skills) · Категория: [Продажи, outbound, GTM](../categories/sales.md)

**Тир B · 61.1/100 · место 51 из 74** · статус: Наблюдаем · куратор 6/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 166 |
| Последний push | 2026-12-11 |
| Лицензия | MIT |
| Скилов внутри | 22 |
| Формат | marketplace |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

22 GTM-скила поверх Firmable MCP (B2B-данные о компаниях, преимущественно АНЗ): брифы по аккаунтам, lookalike, гигиена CRM, оценка TAM.

## Как использовать

- Бриф по аккаунту перед встречей
- Поиск похожих компаний для ABM
- Проверка готовности списка к загрузке в CRM
- Оценка TAM и white space по территориям

## Ключевые скилы

`account-brief`, `find-lookalike-accounts`, `build-prospecting-list`, `buying-committee-mapper`, `crm-gap-finder`, `tam-market-sizer`, `meeting-prep-brief`, `personalized-outreach`

## Установка

```bash
Подключить Firmable MCP как коннектор, затем /plugin marketplace add Firmable/gtm-skills и /plugin install firmable-account-intel@firmable-gtm-skills (также firmable-prospecting, firmable-crm-hygiene, firmable-market-planning)
```

## Совместимость

- claude-code: declared
- claude-ai: declared
- cowork: declared
- cursor: declared
- codex: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Платная подписка Firmable и Firmable MCP; для 4 скилов — подключённый CRM
- Риск: требует Firmable MCP (платные B2B-данные)
- Безопасность: данные CRM и запросы уходят в Firmable MCP; есть CI security-проверки PR

## Оценка куратора

6/10, проверено 2026-12-11. Качественно, но полностью привязано к платному Firmable. Аккуратно оформленный вендорский маркетплейс с таблицей, что трогает каждый скил; без Firmable бесполезен.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

22 GTM-скилла для account briefs и prospecting, работающих через Firmable MCP (B2B-данные, сильны в Австралии/APAC). Гайд youngtriesai показывает, как получить sales-ready бриф; без подписки Firmable скиллы малополезны.

- Плюс: Готовые account briefs на реальных данных
- Минус: Требует платного Firmable

Источники:

- [Get a sales-ready account brief in Claude Code with Firmable](https://www.youngtriesai.com/en/guides/2026-12-03-guide-firmable-gtm-skills/) — blog, 2026-12-03
- [Firmable MCP docs](https://developer.firmable.ai/products/mcp) — blog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус watch, оценка 6/10.

