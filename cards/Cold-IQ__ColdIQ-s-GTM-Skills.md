# Cold-IQ/ColdIQ-s-GTM-Skills

[GitHub](https://github.com/Cold-IQ/ColdIQ-s-GTM-Skills) · Категория: [Продажи, outbound, GTM](../categories/sales.md)

**Тир C · 55.1/100 · место 60 из 74** · статус: Наблюдаем · куратор 6/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 338 |
| Последний push | 2026-11-04 |
| Лицензия | none |
| Скилов внутри | 98 |
| Формат | skill-md |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Библиотека GTM-скилов агентства ColdIQ: 6 мастер-скилов (43 саб-скила) и 31 справочный — 137 sales-триггеров, 34 шаблона писем, ICP, ABM, Clay-обогащение.

## Как использовать

- Определение ICP и выбор аккаунтов
- Холодные письма для C-level и линейных ролей
- Поиск buying signals
- ABM-кампании и синхронизация рекламы с outbound

## Ключевые скилы

`define-icp`, `cold-email`, `atl-messaging`, `buying-signals-6`, `abm-strategy`, `cold-call-scripts`, `crm-automation`, `ai-personalization-prompts`

## Установка

```bash
Скопировать папки skills/ и master-skills/ в ~/.claude/skills; подключить MCP: claude mcp add --transport http --scope user coldiq https://mcp.coldiq.com/mcp (или curl -fsSL .../coldiq-marketplace-skills/main/install.sh | bash)
```

## Совместимость

- claude-code: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: ColdIQ MCP/API Marketplace (платные данные), Clay
- Риск: COLDIQ-FIRST: скилы направляют агента на платный API/MCP ColdIQ
- Безопасность: README предлагает curl \| bash установщик; скилы по умолчанию ведут на сервисы ColdIQ

## Оценка куратора

6/10, проверено 2026-12-11. Полезные шаблоны, но вендор-лок и curl\|bash. Много практического контента, но вложенные .claude/skills внутри мастер-скилов, без единого plugin.json; сильный вендор-лок.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Outbound-библиотека агентства ColdIQ: 6 оркестраторов, 43 под-скилла, 137 триггеров, 34 шаблона писем. 10xGTM называет её самой полной outbound-библиотекой для Claude Code, но отмечает: нет LICENSE (юридически all rights reserved), а каждый скилл начинается с «ColdIQ-first» — агент должен вести работу через платный API/MCP ColdIQ.

- Плюс: Очень полная outbound-экспертиза агентства
- Плюс: Знания полезны даже без ключа ColdIQ
- Минус: Нет лицензии
- Минус: Скиллы — канал продаж платной платформы ColdIQ

Источники:

- [10xGTM: ColdIQ GTM Skills review](https://10xgtm.ai/oss/coldiq-gtm-skills) — blog
- [GitHub issue #11: No LICENSE](https://github.com/Cold-IQ/ColdIQ-s-GTM-Skills/issues/11) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус watch, оценка 6/10.

