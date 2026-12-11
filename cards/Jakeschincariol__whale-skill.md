# Jakeschincariol/whale-skill

[GitHub](https://github.com/Jakeschincariol/whale-skill) · Категория: [Продажи, outbound, GTM](../categories/sales.md) · [Проверка идей и стартап](../categories/validation.md)

**Тир B · 68.2/100 · место 38 из 74** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 182 |
| Последний push | 2026-11-06 |
| Лицензия | MIT |
| Скилов внутри | 11 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

11 скилов для B2B-предпродаж до запуска: исследование болей, демо, поиск ЛПР, оффер, цена, предоплата, работа с возражениями и кейсы.

## Как использовать

- Найти проблему, за которую бизнес уже платит
- Собрать демо и питч для крупного клиента
- Получить предоплату до разработки
- Оформить кейс после первого клиента

## Ключевые скилы

`market-researcher`, `whale-hunter`, `pre-sale`, `demo-builder`, `offer-builder`, `pricing`, `objection-handler`, `case-study`

## Установка

```bash
/plugin marketplace add Jakeschincariol/whale-skill && /plugin install whale-skill@whale-skill; или git clone и cp -r <папки> ~/.claude/skills/
```

## Совместимость

- claude-code: declared
- claude-ai: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Python (stdlib); Gmail и Stripe-коннекторы
- Безопасность: не замечено

## Оценка куратора

7/10, проверено 2026-12-11. Хорошая методика pre-sale с тестами. Unit-тесты к скриптам, понятная связка через board.py; репо молодой.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: none.

11 скиллов для получения платящих клиентов до запуска (research, demo, pre-sale). Новый репозиторий (ноябрь 2026); найдены только листинги в каталогах, отзывов нет.

- Минус: Нет внешних отзывов
- Минус: Очень новый, мало звёзд/истории

Источники:

- [Whale: paying customers before you build (setup PDF)](https://scaleus.in/downloads/ADVANCE-Whale-Setup.pdf) — blog
- [skills.sh: jakeschincariol/whale-skill](https://www.skills.sh/jakeschincariol/whale-skill) — catalog
- [SkillsMP: Jakeschincariol/whale-skill](https://skillsmp.com/creators/jakeschincariol/whale-skill) — catalog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 7/10.

