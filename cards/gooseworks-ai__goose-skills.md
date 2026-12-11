# gooseworks-ai/goose-skills

[GitHub](https://github.com/gooseworks-ai/goose-skills) · Категория: [Продажи, outbound, GTM](../categories/sales.md) · [Маркетинг и контент](../categories/marketing.md)

**Тир B · 64.0/100 · место 46 из 74** · статус: Наблюдаем · куратор 6/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 1394 |
| Последний push | 2026-11-28 |
| Лицензия | MIT |
| Скилов внутри | 185 |
| Формат | mixed |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Каталог ~185 growth/GTM-скилов: 14 маркетинговых плейбуков, видео-реклама (рендер, мокапы, озвучка), лидоген, SEO и сбор данных через API GooseWorks.

## Как использовать

- Генерация видео- и статичной рекламы
- Анализ рекламных кампаний и углов
- Поиск контактов компаний
- Исследование бренда и конкурентов

## Ключевые скилы

`gooseworks`, `goose-ads`, `goose-video`, `ad-angle-miner`, `ad-campaign-analyzer`, `competitor-ad-intelligence`, `brand-research`, `company-contact-finder`

## Установка

```bash
npx gooseworks@latest install --claude --mcp (или --cursor/--codex, --all); либо попросить агента: «Install gooseworks: https://gooseworks.ai/creative-agent/install.md»
```

## Совместимость

- claude-code: declared
- codex: declared
- cursor: declared
- cowork: declared
- claude-ai: declared
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: GooseWorks MCP и API с кредитами (платно), Apify, ScrapeCreators, Apollo, Meta, Ahrefs, fal.ai
- Риск: часть скилов работает через data API Gooseworks
- Безопасность: многие скилы ходят во внешние API с токенами, логин хранит ключ в ~/.gooseworks/credentials.json

## Оценка куратора

6/10, проверено 2026-12-11. Богатый, но вендор-центричный и захламлённый. Масштабный, с evals и шаблоном скилов, но много legacy/retired-скилов и сильная привязка к платформе.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Библиотека 100+ GTM-скиллов (ads, соцсети, лидогенерация, SEO, сбор данных) от Gooseworks. Hysenlabs даёт нейтрально-позитивный обзор; основатель признаёт, что часть скиллов требует внешних API (Apollo, Apify) и собственных data API Gooseworks. Программа $100 за каждый принятый PR стимулирует поток контрибуций.

- Плюс: Широкий GTM-охват, установка одной командой
- Плюс: Регулярные обновления
- Минус: Многие скиллы требуют платных API
- Минус: Качество контрибуций под вопросом из-за баунти

Источники:

- [hysenlabs: goose-skills review](https://hysenlabs.com/projects/gooseworks-ai-goose-skills) — blog
- [100+ Skills to teach Claude how to do GTM](https://www.reddit.com/r/ClaudeGTM/comments/1s8brat/) — reddit
- [GitHub issue #212: Builder Program — $100 per merged skill PR?](https://github.com/gooseworks-ai/goose-skills/issues/212) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус watch, оценка 6/10.

