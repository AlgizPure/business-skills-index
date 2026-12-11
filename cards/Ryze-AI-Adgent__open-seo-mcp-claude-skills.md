# Ryze-AI-Adgent/open-seo-mcp-claude-skills

[GitHub](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills) · Категория: [SEO и AI-поиск (GEO)](../categories/seo.md)

**Тир B · 60.0/100 · место 54 из 74** · статус: Наблюдаем · куратор 5/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 11780 |
| Последний push | 2026-12-03 |
| Лицензия | MIT |
| Скилов внутри | 8 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

8 SEO-скилов (аудит, ключи, позиции, бэклинки, контент-брифы, AI-видимость) поверх данных Search Console/GA4 через Ryze MCP.

## Как использовать

- SEO-аудит сайта по реальным данным GSC
- Подбор ключевых слов и контент-брифы
- Мониторинг позиций
- Анализ трафика из ChatGPT/Perplexity

## Ключевые скилы

`seo-audit`, `keyword-research`, `rank-tracking`, `backlink-check`, `competitor-gap`, `content-brief`, `ai-visibility`, `seo-vs-ads`

## Установка

```bash
claude mcp add ryze --transport http https://connector.get-ryze.ai/mcp; claude plugin marketplace add Ryze-AI-Adgent/ryze-open-seo-mcp-claude-skills && claude plugin install open-seo-mcp-skills@ryze-open-seo; или bash install.sh
```

## Совместимость

- claude-code: declared
- cursor: declared
- claude-ai: by-standard
- codex: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Ryze MCP (живые функции требуют платного плана/триала), DataForSEO через Ryze
- Риск: требует Ryze AI MCP
- Безопасность: доступ к GSC/GA4 через сторонний hosted MCP; иначе не замечено

## Оценка куратора

5/10, проверено 2026-12-11. Мало скилов, основная ценность — в платном сервисе. Короткие аккуратные скилы, работают и на экспортах; фактически лид-магнит Ryze.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

SEO-скиллы, работающие через MCP Ryze AI. Встречается в каталогах (mcp-vetted); независимых отзывов нет, issues — в основном промо-спам.

- Плюс: Готовая интеграция SEO через MCP
- Минус: Зависимость от сервиса Ryze AI
- Минус: Нет независимых отзывов

Источники:

- [mcp-vetted: Ryze open-seo-mcp-claude-skills](https://mcp-vetted.com/servers/ryze-ai-adgent-open-seo-mcp-claude-skills/) — catalog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус watch, оценка 5/10.

