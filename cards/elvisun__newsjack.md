# elvisun/newsjack

[GitHub](https://github.com/elvisun/newsjack) · Категория: [Маркетинг и контент](../categories/marketing.md)

**Тир B · 68.4/100 · место 39 из 82** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 1754 |
| Последний push | 2026-12-12 |
| Лицензия | MIT |
| Скилов внутри | 71 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

35 PR-скилов (продублированы в plugins/): мониторинг инфоповодов для newsjacking, поиск журналистов, питчи, fact-check, кризисные заявления и AI-видимость бренда.

## Как использовать

- Ежедневный мониторинг инфоповодов с доставкой в Slack
- Поиск журналистов и проверка fit
- Подготовка комментария или кризисного holding statement
- Аудит упоминаний бренда в ответах AI

## Ключевые скилы

`newsjack-detector`, `find-journalists`, `angle-generator`, `pr-strategist`, `fact-check`, `crisis-holding`, `reactive-comment`, `ai-answer-audit`

## Установка

```bash
curl -fsSL newsjack.sh | bash (рекомендуют сначала прочитать install.sh); либо Claude Code plugin через .claude-plugin/marketplace.json; затем newsjack login
```

## Совместимость

- claude-code: declared
- codex: declared
- cowork: declared
- claude-ai: declared
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Go CLI newsjack с OAuth-логином в сервис newsjack.sh (часть функций — облачные), Slack
- Риск: установщик шлёт телеметрию установок
- Риск: AI-visibility скилы в первую очередь ведут на платный Medialyst автора (PR #110)
- Безопасность: установка через curl \| bash; на сайте есть install-телеметрия; CLI с авторизацией в облако автора

## Оценка куратора

7/10, проверено 2026-12-14. Мощный PR-стек, но curl\|bash и облачная привязка. Серьёзная инженерия (Go-тесты, evals, релизы), но тяжёлый монорепо (4400 файлов).

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

PR-инструмент: Claude как PR-ассистент 24/7 (newsjacking, питчинг журналистам, утренние брифы). Автор активно продвигает в LinkedIn (180K просмотров, 313 PR-команд), есть Show HN; в issues — баги с загрузкой профиля и синхронизацией маркетплейса.

- Плюс: Нишевая и полезная PR-автоматизация
- Минус: Баг: monitor не загружает профиль (#71)
- Минус: Сбой синхронизации маркетплейса (#55)
- Минус: Отзывы в основном от автора

Источники:

- [HN: newsjack](https://news.ycombinator.com/item?id=48461894) — hn
- [LinkedIn: Newsjack Open Source PR Tool Gains 180k Views](https://www.linkedin.com/posts/elvissun_180k-views-9000-visits-313-pr-teams-119-activity-7470852628940513280-oKBS) — blog
- [GitHub issue #71: monitor never loads profile](https://github.com/elvisun/newsjack/issues/71) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 7/10.
- 2026-12-14: добавлен флаг риска — PR #110 (https://github.com/elvisun/newsjack/pull/110) закрепил Medialyst первым способом сбора AI-ответов во всех AI-visibility скилах; PR #111 вернул просьбу о звезде. Оценка куратора без изменений.

