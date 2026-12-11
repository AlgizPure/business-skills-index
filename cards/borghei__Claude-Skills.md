# borghei/Claude-Skills

[GitHub](https://github.com/borghei/Claude-Skills) · Категория: [Сборники и каталоги](../categories/collections.md)

**Тир B · 64.0/100 · место 48 из 74** · статус: Наблюдаем · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 1328 |
| Последний push | 2026-12-03 |
| Лицензия | NOASSERTION |
| Скилов внутри | 420 |
| Формат | marketplace |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

411 скилов, 16 агентов и ~1100 stdlib-Python-инструментов для всех функций: инженерия, дизайн, PM, маркетинг, C-level, комплаенс, бизнес-операции, юр. и финансы.

## Как использовать

- Подготовка board deck и board meeting
- Экономика каналов и партнёрских программ
- Комплаенс-аудиты
- Бизнес-аналитика и инвест-советник

## Ключевые скилы

`board-deck-builder`, `ceo-advisor`, `cfo-advisor`, `channel-economics`, `business-investment-advisor`, `change-management`, `business-intelligence`, `capacity-planner`

## Установка

```bash
/plugin marketplace add borghei/Claude-Skills, затем /plugin install c-level-skills@claude-code-skills (или другой бандл); для Cursor/Codex/Gemini/Copilot: npx @borghei/claude-skills add <skill>; в Claude desktop — Browse plugins → borghei/Claude-Skills
```

## Совместимость

- claude-code: declared
- claude-ai: declared
- codex: declared
- cursor: declared
- gemini-cli: declared
- antigravity: by-standard
- kimi: by-standard
- opencode: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Node 18+ для npx-установщика, Python stdlib; есть MCP-сервер
- Риск: Commons Clause: ограничение коммерческого использования
- Риск: почти дублирует alirezarezvani/claude-skills
- Безопасность: большой объём скриптов (1300+) — рекомендуется выборочная проверка; явных угроз не замечено

## Оценка куратора

7/10, проверено 2026-12-11. Огромный охват с инструментами, но пересекается с другим репо и неоднороден. Похож по структуре на alirezarezvani/claude-skills (вероятно форк/параллельная ветка); много references и релизов, но объём ведёт к неоднородности.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Огромная мультидоменная библиотека (368–411 скиллов, 1000+ stdlib Python-инструментов). Hysenlabs описывает как широкую библиотеку промптов и тулинга; SkillCritic предупреждает, что Commons Clause ограничивает коммерческое использование. В issues — ошибки в скоринговых скриптах.

- Плюс: Огромный охват команд
- Плюс: Python-инструменты без внешних зависимостей
- Минус: Commons Clause — коммерческие ограничения
- Минус: Ошибки в расчётах скриптов (#68/#70)
- Минус: Устаревшие данные о ценах (#33)

Источники:

- [hysenlabs: Claude-Skills review](https://hysenlabs.com/projects/borghei-claude-skills) — blog
- [SkillCritic: borghei/Claude-Skills — with caveats](https://skillcritic.com/skills/borghei/Claude-Skills/) — catalog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус watch, оценка 7/10.

