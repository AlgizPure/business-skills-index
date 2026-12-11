# ferdinandobons/startup-skill

[GitHub](https://github.com/ferdinandobons/startup-skill) · Категория: [Проверка идей и стартап](../categories/validation.md) · [Стратегия и консалтинг](../categories/strategy.md)

**Тир A · 73.5/100 · место 23 из 74** · статус: Кандидат · куратор 8/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 1352 |
| Последний push | 2026-07-01 |
| Лицензия | MIT |
| Скилов внутри | 4 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

4 глубоких скила для стартап-стратегии: полный дизайн стартапа (8 фаз, 30+ артефактов), конкурентная разведка, позиционирование и питч.

## Как использовать

- Полный стратегический пакет по новой идее
- Battle cards и ценовой ландшафт конкурентов
- Разработка позиционирования
- Подготовка питча инвесторам

## Ключевые скилы

`startup-design`, `startup-competitors`, `startup-positioning`, `startup-pitch`

## Установка

```bash
claude plugin marketplace add ferdinandobons/startup-skill && claude plugin install startup@startup-skill; или npx skills add ferdinandobons/startup-skill; вручную cp -r startup-design .agents/skills/
```

## Совместимость

- claude-code: declared
- claude-ai: declared
- cursor: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Требует веб-поиска агента; промо startupskill.me
- Безопасность: не замечено

## Оценка куратора

8/10, проверено 2026-12-11. Честная проверка идеи: рынок, конкуренты, позиционирование, финмодель, план на 30 дней. Подходит для Heard & Booked и Deep & Bold.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: positive.

Плагин валидации стартап-идей с 11 параллельными агентами, кросс-проверкой источников и go/no-go. Автор подробно описал архитектуру на Reddit; комментаторы ценят «честную, жёсткую обратную связь» вместо лести. Отзывы в основном от автора и немногих комментаторов.

- Плюс: Структурированный ресёрч с оценкой достоверности источников
- Плюс: Чекпоинты PROGRESS.md, деградация без субагентов
- Плюс: Нацелен «убить» слабую идею
- Минус: Долгие и токен-затратные прогоны
- Минус: Не загружается в Claude.ai (#7)
- Минус: Качество зависит от публичных данных

Источники:

- [I built a Claude skill to validate startup ideas. It killed my first idea in 10 minutes](https://www.reddit.com/r/SaaS/comments/1rn3v5w/) — reddit
- [I built a Claude Code skill that spawns 11 parallel agents](https://www.reddit.com/r/ClaudeAI/comments/1s26cn4/) — reddit
- [Every AI tool tells you your idea is great. Startup Skill tries to kill it first](https://www.reddit.com/r/ClaudeCode/comments/1s2qaqg/) — reddit
- [GitHub issue #7: can't upload to Claude.ai](https://github.com/ferdinandobons/startup-skill/issues/7) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 8/10.

