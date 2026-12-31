# ComposioHQ/awesome-claude-skills

[GitHub](https://github.com/ComposioHQ/awesome-claude-skills) · Категория: [Автоматизация (n8n, MCP) и разработка](../categories/automation.md)

**Тир C · 57.5/100 · место 37 из 46** · статус: Наблюдаем · куратор 6/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 82389 |
| Последний push | 2026-09-18 |
| Лицензия | none |
| Скилов внутри | 864 |
| Формат | mixed |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Awesome-список 1000+ скилов плюс ~860 собственных SKILL.md, большинство из которых — автогенерированные «<app>-automation» обёртки над MCP-шлюзом Composio, и плагин connect-apps.

## Как использовать

- Автоматизация действий в SaaS (CRM, почта, Slack) через Composio
- Поиск скилов по категориям
- Создание документов и артефактов (копии document-skills)

## Ключевые скилы

`connect-apps`, `artifacts-builder`, `competitive-ads-extractor`, `changelog-generator`, `canvas-design`, `brand-guidelines`, `document-skills/pdf`, `hubspot-automation`

## Установка

```bash
Плагин: claude --plugin-dir ./connect-apps-plugin, затем /connect-apps:setup (ввести API-ключ Composio); отдельные скилы — копировать папку в ~/.claude/skills/
```

## Совместимость

- claude-code: declared
- claude-ai: declared
- codex: declared
- cursor: declared
- gemini-cli: declared
- antigravity: declared
- kimi: by-standard
- opencode: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Composio API-ключ и MCP Gateway (freemium) — основная воронка в сервис автора
- Риск: большинство скилов — шаблоны под Composio Rube MCP
- Безопасность: данные и токены приложений проходят через облако Composio; внешних curl\|bash не замечено

## Оценка куратора

6/10, проверено 2026-12-11. Полезный каталог, но массовые шаблонные скилы-воронки в Composio. Очень популярный каталог, но собственные скилы шаблонные (по одному на приложение) и продвигают Composio; часть — копии скилов Anthropic.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Очень популярный (≈81K звёзд) awesome-список скиллов от Composio. Hysenlabs и SkillCritic отмечают вендорский уклон: многие собственные скиллы — шаблонные обёртки, зависящие от хостингового Rube MCP Composio, нет лицензии и сигналов сопровождения; как альтернативу рекомендуют официальный anthropics/skills.

- Плюс: Большой каталог, хорошая отправная точка для поиска
- Минус: Вендорский уклон к Composio
- Минус: Шаблонные обёртки, нет лицензии

Источники:

- [Awesome Claude Skills Review: Curated List With Composio MCP Gateway Tie-In](https://hysenlabs.com/projects/composiohq-awesome-claude-skills) — blog
- [SkillCritic: ComposioHQ/awesome-claude-skills — with caveats (depth 1)](https://skillcritic.com/skills/ComposioHQ/awesome-claude-skills/) — catalog
- [aidaegis: ComposioHQ/awesome-claude-skills — review & caveats](https://aidaegis.com/en/skill/composiohq-awesome-claude-skills/) — catalog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус watch, оценка 6/10.

