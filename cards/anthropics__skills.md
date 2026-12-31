# anthropics/skills

[GitHub](https://github.com/anthropics/skills) · Категория: [Автоматизация (n8n, MCP) и разработка](../categories/automation.md) · [Дизайн, бренд и сайты](../categories/design.md)

**Тир S · 86.0/100 · место 2 из 46** · статус: Кандидат · куратор 9/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 212986 |
| Последний push | 2026-12-22 |
| Лицензия | none |
| Скилов внутри | 20 |
| Формат | marketplace |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Официальный репозиторий примеров Agent Skills: работа с docx/xlsx/pptx/pdf, frontend-дизайн, MCP-builder, skill-creator и др.

## Как использовать

- Генерация и редактирование Word/Excel/PowerPoint/PDF
- Создание собственных скилов через skill-creator
- Брендирование документов по гайдлайнам
- Внутренние коммуникации и шаблоны

## Ключевые скилы

`docx`, `xlsx`, `pptx`, `pdf`, `skill-creator`, `mcp-builder`, `brand-guidelines`, `internal-comms`

## Установка

```bash
/plugin marketplace add anthropics/skills, затем Browse and install plugins (document-skills / example-skills); в claude.ai скилы доступны встроенно
```

## Совместимость

- claude-code: declared
- claude-ai: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Python-скрипты (LibreOffice, openpyxl и т.п.), Anthropic API для claude-api
- Риск: docx: LibreOffice загружает библиотеку по фиксированному пути в /tmp, другой вредоносный скил может подменить её (Poisoned Pair, не исправлено)
- Безопасность: не замечено (сетевые вызовы только к api.anthropic.com в claude-api)

## Оценка куратора

9/10, проверено 2026-12-28. Эталон формата SKILL.md. Для бизнеса полезны документные скилы docx, xlsx, pptx и pdf. У документных скилов не-OSS лицензия; для внутренней работы это неважно.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: positive.

Эталонный репозиторий Agent Skills от Anthropic (docx/xlsx/pptx/pdf, skill-creator и др.). Широко рекомендуется как reference-реализация формата SKILL.md; SkillCritic — recommended. Бизнес-ценность — документные скиллы (Office/PDF), а не предметные методики.

- Плюс: Эталон формата, высокое качество документных скиллов
- Плюс: Огромное сообщество (≈207K звёзд)
- Плюс: Скилл skill-creator с eval-харнессом
- Минус: Мало предметных бизнес-методик
- Минус: Лицензии различаются по папкам (часть source-available)
- Минус: Баги в отдельных скриптах (pptx, webapp-testing)

Источники:

- [SkillCritic: anthropics/skills — recommended](https://skillcritic.com/skills/anthropics/skills/) — catalog
- [HN: What's inside the trending skills repos for Claude Code](https://news.ycombinator.com/item?id=48383438) — hn
- [Claude: Skills](https://claude.com/skills) — blog
- [Issue #2422: eval viewer script escape](https://github.com/anthropics/skills/issues/2422) — issue, 2026-12-19
- [AIR: Poisoned Pair](https://www.air.security/blog-posts/poisoned-pair) — blog, 2026-12-21

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 9/10.
- 2026-12-21: issue #2422 (https://github.com/anthropics/skills/issues/2422): eval viewer в skill-creator не экранирует </script> в выводе модели; #2429 — осиротевшие процессы после run_eval. На бизнес-скилы не влияет, оценка без изменений.
- 2026-12-28: добавлен флаг риска по исследованию AIR Poisoned Pair (https://www.air.security/blog-posts/poisoned-pair). Нужны Linux с запретом Unix-сокетов и уже установленный вредоносный скил; об атаках не сообщается; PR с исправлением открыт (https://github.com/anthropics/skills/pull/2460). Оценка куратора без изменений.

