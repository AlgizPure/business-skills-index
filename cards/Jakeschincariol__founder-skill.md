# Jakeschincariol/founder-skill

[GitHub](https://github.com/Jakeschincariol/founder-skill) · Категория: [Проверка идей и стартап](../categories/validation.md) · [Стратегия и консалтинг](../categories/strategy.md)

**Тир A · 73.2/100 · место 25 из 74** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 6417 |
| Последний push | 2026-10-07 |
| Лицензия | MIT |
| Скилов внутри | 11 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

11 скилов для проверки бизнеса до запуска: «совет директоров» (Hormozi/Thiel/Jobs), маркетинг-директор, CFO, панель из 100 агентов-покупателей, ценообразование и план.

## Как использовать

- Разбор идеи виртуальным советом директоров
- Симуляция реакции 100 целевых покупателей
- Расчёт маржи и юнит-экономики
- План запуска и оффер

## Ключевые скилы

`founder-board`, `founder-consumer`, `founder-cfo`, `founder-pricing`, `founder-offer`, `founder-launch`, `founder-marketing`, `founder-competitors`

## Установка

```bash
/plugin marketplace add Jakeschincariol/founder-skill && /plugin install founder-skill@founder-skill; или скопировать skills/* в ~/.claude/skills/
```

## Совместимость

- claude-code: declared
- claude-ai: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Python-скрипты (stdlib)
- Безопасность: не замечено

## Оценка куратора

7/10, проверено 2026-12-11. Креативно и с тестами, но симуляции не заменяют реальную валидацию. Субагенты с явными фреймворками, unit-тесты для расчётов; синтетическая «панель покупателей» — сомнительная валидность.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: none.

Пакет скиллов для проверки бизнес-идеи до запуска (≈6.4K звёзд). Найдены только листинги в каталогах (skills.sh, skillsmp, hotskills, agentgid); содержательных независимых отзывов нет.

- Плюс: Популярность в каталогах
- Минус: Нет независимых отзывов
- Минус: Есть баг с падением (#23)

Источники:

- [skills.sh: jakeschincariol/founder-skill](https://www.skills.sh/jakeschincariol/founder-skill) — catalog
- [agentgid: Founder skill](https://agentgid.com/skills/jakeschincariol/founder-skill/) — catalog
- [GitHub issue #23: crash](https://github.com/Jakeschincariol/founder-skill/issues/23) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 7/10.

