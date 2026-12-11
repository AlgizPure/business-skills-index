# Jakeschincariol/seed-skill

[GitHub](https://github.com/Jakeschincariol/seed-skill) · Категория: [Проверка идей и стартап](../categories/validation.md) · [Финансы, учёт, налоги](../categories/finance.md)

**Тир B · 69.3/100 · место 34 из 74** · статус: Наблюдаем · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 391 |
| Последний push | 2026-11-01 |
| Лицензия | MIT |
| Скилов внутри | 11 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

11 скилов для привлечения seed-раунда: конкурентный анализ по отзывам, подбор инвесторов из публичных данных, бизнес-план, финмодель, дек, data room, term sheet и outreach.

## Как использовать

- Список инвесторов с ранжированием по fit
- Бизнес-план и питч-дек
- Outreach инвесторам с follow-up
- Разбор term sheet и инвесторские апдейты

## Ключевые скилы

`seed-investors`, `seed-deck`, `seed-plan`, `seed-model`, `seed-closer`, `seed-dataroom`, `seed-terms`, `seed-market`

## Установка

```bash
/plugin marketplace add Jakeschincariol/seed-skill && /plugin install seed-skill@seed-skill; или cp -r папок в ~/.claude/skills/
```

## Совместимость

- claude-code: declared
- claude-ai: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Python (stdlib), публичные App Store feeds и SEC EDGAR; Gmail-коннектор для отправки
- Безопасность: сетевые запросы к App Store и SEC EDGAR (ожидаемо); массовые рассылки — с лимитом и подтверждением

## Оценка куратора

7/10, проверено 2026-12-11. Сквозной fundraising-воркфлоу с тестами. Тесты с фикстурами, общее состояние в seed/; продуманная этика рассылок.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: none.

11 скиллов для привлечения инвестиций: конкуренты, подбор инвесторов, бизнес-план. Новый репозиторий (ноябрь 2026); найдены только листинги в каталогах, отзывов нет.

- Минус: Нет внешних отзывов
- Минус: Очень новый, мало звёзд/истории

Источники:

- [skills.sh: jakeschincariol/seed-skill](https://www.skills.sh/jakeschincariol/seed-skill) — catalog
- [SkillsMP: Jakeschincariol/seed-skill](https://skillsmp.com/creators/jakeschincariol/seed-skill) — catalog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус watch, оценка 7/10.

