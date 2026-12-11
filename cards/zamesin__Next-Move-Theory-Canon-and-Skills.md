# zamesin/Next-Move-Theory-Canon-and-Skills

[GitHub](https://github.com/zamesin/Next-Move-Theory-Canon-and-Skills) · Категория: [Продукт и исследования](../categories/product.md) · [Стратегия и консалтинг](../categories/strategy.md)

**Тир B · 65.6/100 · место 40 из 74** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 495 |
| Последний push | 2026-09-13 |
| Лицензия | NOASSERTION |
| Скилов внутри | 16 |
| Формат | mixed |
| Язык | en (автор русскоязычный, методология AJTBD) |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Канон методологии Next Move Theory (на базе Advanced JTBD Ивана Замесина) и 8 скилов (×2 для Claude/Codex): анализ интервью, сегментация, value proposition, PRD, GTM и продуктовый советник.

## Как использовать

- Анализ клиентских интервью по AJTBD
- Разработка ценностного предложения
- PRD на основе работ клиента
- GTM-стратегия и диагностика продукта

## Ключевые скилы

`nmt-chat`, `nmt-analyze-interviews`, `nmt-market-research`, `nmt-craft-value-proposition`, `nmt-product-requirements`, `nmt-craft-go-to-market`, `nmt-diagnose`, `nmt-update`

## Установка

```bash
curl -fsSL https://raw.githubusercontent.com/zamesin/Next-Move-Theory-Canon-and-Skills/main/install.sh | bash (или git clone + bash install.sh --target <проект>; Windows — install.ps1); ставит в .claude/skills и .agents/skills проекта
```

## Совместимость

- claude-code: declared
- codex: declared
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: нет внешних API
- Безопасность: установка curl \| bash; скилы проверяют обновления в конце запуска (описана опт-аут политика update checks/telemetry)

## Оценка куратора

7/10, проверено 2026-12-11. Русскоязычная школа Замесина: JTBD, ценностные предложения, PRD и GTM. Связан с платной школой автора, но скилы самодостаточны. Лицензия неясна.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Канон и скиллы «Next Move Theory» Ивана Замесина (продуктовая стратегия, JTBD-подобный подход). Show HN набрал ~19 очков, один из комментаторов назвал сайт «сплошной водой»; в русскоязычной аудитории продвигается через школу и Telegram-канал автора.

- Плюс: Целостная методология от известного продакт-эксперта
- Плюс: Есть русскоязычная база знаний
- Минус: Критика «много воды»
- Минус: Проблемы установки на Windows (#12), отсутствующий файл правил (#5)

Источники:

- [Show HN: Next Move Theory](https://news.ycombinator.com/item?id=48629217) — hn
- [HN comment: website seems like a lot of fluff](https://news.ycombinator.com/item?id=48894908) — hn
- [Zamesin school: NMT skills](https://zamesinschool.ru/knowledge_base/nmt-skills) — blog
- [Telegram @zamesin](https://t.me/s/zamesin/2549) — blog
- [GitHub issue #12: Windows install fail](https://github.com/zamesin/Next-Move-Theory-Canon-and-Skills/issues/12) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 7/10.

