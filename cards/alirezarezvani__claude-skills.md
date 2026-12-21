# alirezarezvani/claude-skills

[GitHub](https://github.com/alirezarezvani/claude-skills) · Категория: [Сборники и каталоги](../categories/collections.md) · [Стратегия и консалтинг](../categories/strategy.md) · [Маркетинг и контент](../categories/marketing.md)

**Тир S · 82.4/100 · место 7 из 87** · статус: Кандидат · куратор 8/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 31502 |
| Последний push | 2026-12-05 |
| Лицензия | MIT |
| Скилов внутри | 502 |
| Формат | marketplace |
| Язык | en (часть pt-BR) |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Крупнейшая сборка (~435 уникальных скилов, дубли под .gemini/.codex) для инженерии, продукта, маркетинга, комплаенса, финансов и C-level-советников, с агентами и командами.

## Как использовать

- Виртуальный совет директоров (CEO/CFO/CISO-advisor) для разбора решений
- Подготовка board deck и board meeting
- Комплаенс: AI Act readiness, ISO 27001/SOC2-аудиты
- Инженерные ревью, changelog, архитектура облака

## Ключевые скилы

`ceo-advisor`, `cfo-advisor`, `board-deck-builder`, `chief-of-staff`, `ai-act-readiness`, `change-management`, `capacity-planner`, `ciso-advisor`

## Установка

```bash
/plugin marketplace add alirezarezvani/claude-skills затем /plugin install engineering-skills@claude-code-skills; для других агентов: npx skills add alirezarezvani/claude-skills
```

## Совместимость

- claude-code: declared
- codex: declared
- gemini-cli: declared
- cursor: declared
- opencode: declared
- antigravity: declared
- kimi: by-standard
- claude-ai: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: ~960 Python/JS-скриптов (в основном stdlib), часть скилов под внешние сервисы (BrowserStack, AWS/Azure); промо getskillcheck.com
- Риск: скилы могут выдумывать отзывы и кейсы (#1207/#1208)
- Безопасность: явных curl\|bash не найдено в выборке; большой объём скриптов — проверять выборочно перед запуском

## Оценка куратора

8/10, проверено 2026-12-21. Большой сборник ролей C-level, маркетинга и продукта. Брать точечно; тексты с отзывами клиентов и цифрами проверять вручную.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Огромная библиотека (сотни скиллов для маркетинга, C-level, PM, compliance и т.д.). SkillCritic: «широко, но неглубоко», много пересечений, установщик curl\|sh и zip-бинарники. В issues — скиллы, которые выдумывают отзывы/кейсы, и поломки на Windows.

- Плюс: Огромный охват ролей
- Плюс: Активные обновления, плагины для разных агентов
- Минус: Качество неравномерное, много дублирования
- Минус: Скиллы могут фабриковать отзывы и утверждения (#1207/#1208)
- Минус: Windows: symlink-и ломают пути скриптов (#1196)

Источники:

- [SkillCritic: alirezarezvani/claude-skills — with caveats](https://skillcritic.com/skills/alirezarezvani/claude-skills/) — catalog
- [Reddit: alirezarezvani/claude-skills — comprehensive collection](https://www.reddit.com/r/ClaudeAI/comments/1oc692f/) — reddit
- [HN: claude-skills](https://news.ycombinator.com/item?id=47321892) — hn
- [GitHub issue #1207: skills fabricate testimonials](https://github.com/alirezarezvani/claude-skills/issues/1207) — issue
- [GitHub issue #1196: Windows symlinks break script paths](https://github.com/alirezarezvani/claude-skills/issues/1196) — issue
- [GitHub issue #1001: AI Skill Shield scan report](https://github.com/alirezarezvani/claude-skills/issues/1001) — issue
- [Issue #1218: GPU cost underestimated](https://github.com/alirezarezvani/claude-skills/issues/1218) — issue, 2026-12-15

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 8/10.
- 2026-12-21: issue #1218 (https://github.com/alirezarezvani/claude-skills/issues/1218): chief-ai-officer-advisor занижал стоимость self-hosted GPU до 4 раз, фикс в PR #1224. Оценка без изменений.

