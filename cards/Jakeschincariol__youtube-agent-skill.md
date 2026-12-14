# Jakeschincariol/youtube-agent-skill

[GitHub](https://github.com/Jakeschincariol/youtube-agent-skill) · Категория: [Соцсети](../categories/social.md) · [Маркетинг и контент](../categories/marketing.md)

**Тир A · 73.8/100 · место 23 из 82** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 10069 |
| Последний push | 2026-09-16 |
| Лицензия | MIT |
| Скилов внутри | 11 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

11 скилов для ведения YouTube-канала: сценарии по 21 hook-формуле с оценкой хука, линт пары «заголовок + превью», разбор удержания из экспорта, монтажный лист, поиск Shorts в длинном видео, ниша по выбросам относительно канала.

## Как использовать

- Сценарий и хук ролика
- Проверка заголовка и превью
- Разбор удержания по экспорту YouTube Studio
- Нарезка Shorts из длинного видео

## Ключевые скилы

`yt-script`, `yt-package`, `yt-retention`, `yt-shorts`, `yt-viral`, `yt-seo`, `yt-plan`, `yt-edit`

## Установка

```bash
/plugin marketplace add Jakeschincariol/youtube-agent-skill && /plugin install youtube-agent; или скопировать skills/* в ~/.claude/skills/
```

## Совместимость

- claude-code: declared
- claude-ai: by-standard
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: без API-ключей и внешних сервисов (по README)
- Безопасность: Сетевых вызовов и установщиков не замечено; 169 открытых issues в основном мусорные

## Оценка куратора

7/10, проверено 2026-12-14. Сильный набор того же автора, что instagram/linkedin-agent-skill: пишет, но не публикует. После создания не обновлялся, issues засорены спамом.

Основание: Прочитаны README и список SKILL.md через git clone; проверены открытые issues. В работе не запускался.

## Внешние отзывы

Тональность: positive.

Обсуждался на r/AI_Agents как находка для YouTube-авторов; независимых разборов качества нет.

- Плюс: Без ключей и подписок
- Плюс: Ничего не публикует без человека
- Минус: Один коммит
- Минус: Спам в issues

Источники:

- [r/AI_Agents: 11 agent skills for YouTube creators](https://www.reddit.com/r/AI_Agents/comments/1xgsy20/a_github_find_11_agent_skills_for_youtube_creators/) — reddit

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-14: добавлен в индекс (из предложения сессии 2026-12-11), статус candidate, оценка 7/10.

