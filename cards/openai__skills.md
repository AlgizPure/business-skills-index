# openai/skills

[GitHub](https://github.com/openai/skills) · Категория: [Сборники и каталоги](../categories/collections.md) · [Документы и коммуникации](../categories/documents.md)

**Тир D · 40/100 · место 72 из 74** · статус: Отклонён · куратор 4/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 29441 |
| Последний push | 2026-10-28 |
| Лицензия | none |
| Скилов внутри | 44 |
| Формат | skill-md |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Официальный каталог скилов OpenAI для Codex (44 скила): Figma, Notion, Linear, деплой, PDF, Playwright, безопасность; сейчас помечен как deprecated.

## Как использовать

- Сбор знаний и заметок встреч в Notion
- Перевод спеки в задачи и реализацию
- Работа с PDF и Jupyter
- Аудит безопасности кода

## Ключевые скилы

`notion-knowledge-capture`, `notion-meeting-intelligence`, `notion-spec-to-implementation`, `pdf`, `figma-implement-design`, `linear`, `security-best-practices`, `jupyter-notebook`

## Установка

```bash
В Codex: $skill-installer <имя-скила> (curated устанавливаются по имени; .system ставятся автоматически). Репозиторий объявлен устаревшим — актуальное в github.com/openai/plugins
```

## Совместимость

- codex: declared
- claude-code: by-standard
- antigravity: by-standard
- kimi: by-standard
- gemini-cli: by-standard
- opencode: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Многие скилы требуют MCP/аккаунтов Figma, Notion, Linear, Cloudflare/Netlify/Render
- Риск: нет LICENSE
- Риск: устарел: заменён на openai/plugins
- Безопасность: не замечено; деплой-скилы работают с облачными аккаунтами

## Оценка куратора

4/10, проверено 2026-12-11. Устарел: OpenAI перенесла каталог в openai/plugins. Оставлен для истории.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Каталог скиллов для Codex от OpenAI. SkillCritic рекомендует пропустить: репозиторий устарел в пользу openai/plugins. В issues — отсутствие LICENSE и уязвимость symlink escape.

- Плюс: Официальный каталог Codex
- Плюс: Хорошие примеры структуры
- Минус: Устарел (заменён openai/plugins)
- Минус: Нет LICENSE

Источники:

- [SkillCritic: openai/skills — skip (deprecated)](https://skillcritic.com/skills/openai/skills/) — catalog
- [GitHub issue #559: No LICENSE](https://github.com/openai/skills/issues/559) — issue
- [GitHub issue #534: symlink escape](https://github.com/openai/skills/issues/534) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус rejected, оценка 4/10. Отклонён как устаревший.

