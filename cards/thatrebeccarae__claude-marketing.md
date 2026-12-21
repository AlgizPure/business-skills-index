# thatrebeccarae/claude-marketing

[GitHub](https://github.com/thatrebeccarae/claude-marketing) · Категория: [Маркетинг и контент](../categories/marketing.md) · [Платная реклама](../categories/ads.md) · [SEO и AI-поиск (GEO)](../categories/seo.md)

**Тир A · 78.8/100 · место 13 из 87** · статус: Кандидат · куратор 8/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 269 |
| Последний push | 2026-12-15 |
| Лицензия | MIT |
| Скилов внутри | 57 |
| Формат | marketplace |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

57 маркетинговых скилов, агентов и workflow со скоринговыми аудитами Google Ads, Meta Ads, Klaviyo, GA4, Shopify, SEO и AEO/GEO.

## Как использовать

- Скоринговый аудит рекламных аккаунтов
- Аудит email-маркетинга в Klaviyo
- Анализ пробелов трекинга GA4/GTM
- CRO-аудит лендингов

## Ключевые скилы

`google-ads`, `facebook-ads`, `klaviyo-analyst`, `google-analytics`, `aeo-geo-optimizer`, `cro-auditor`, `ab-testing-framework`, `cross-platform-audit`

## Установка

```bash
/plugin marketplace add thatrebeccarae/claude-marketing, затем /plugin install marketing-all@claude-marketing (или paid-media@claude-marketing); либо npx skills add thatrebeccarae/claude-marketing; для Cursor/Copilot/Gemini — bash scripts/install.sh
```

## Совместимость

- claude-code: declared
- codex: declared
- cursor: declared
- gemini-cli: declared
- antigravity: by-standard
- kimi: by-standard
- opencode: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Опционально Anthropic API-ключ для агентов (api.anthropic.com), uv/Python; промо гайда автора (kit.com, Substack)
- Безопасность: агенты вызывают api.anthropic.com; в инструкции установка uv через curl \| sh

## Оценка куратора

8/10, проверено 2026-12-21. Глубокие скоринговые аудиты и активная поддержка. Активно развивается (v1.9.0), бенчмарки и чек-листы, интеграции для Cursor/Copilot/Gemini; хороший уровень.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: positive.

56 маркетинговых скиллов (Klaviyo, Shopify, GA4, Looker Studio, paid media). Finds.dev: в основном доменные знания и чек-листы, но GA4-пайплайн содержит реальную логику (diff живых событий против JSON-схемы); полезно консультантам и in-house командам. Автор продвигает через Substack.

- Плюс: Реальная логика в GA4-мониторинге
- Плюс: Глубина по e-commerce стеку (Klaviyo/Shopify)
- Минус: Большая часть — текстовые знания
- Минус: Скрипты Klaviyo ломались против API (#2, закрыт)

Источники:

- [finds.dev: thatrebeccarae/claude-marketing review](https://finds.dev/repo/thatrebeccarae/claude-marketing) — blog
- [The marketing expertise layer for Claude Code](https://dgtldept.substack.com/p/the-marketing-expertise-layer-for-claude-code) — blog
- [GitHub issue #2: klaviyo scripts failed vs API](https://github.com/thatrebeccarae/claude-marketing/issues/2) — issue
- [PR #14: Google Ads API version](https://github.com/dgtldept/claude-marketing/pull/14) — issue, 2026-12-14

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 8/10.
- 2026-12-21: репозиторий переехал в dgtldept/claude-marketing (GitHub перенаправляет; в скане 2026-12-21 появился под новым именем, дубликат не заведён). PR #14 (https://github.com/dgtldept/claude-marketing/pull/14) об устаревшей версии Google Ads API закрыт без мержа — проверить интеграцию перед использованием.

