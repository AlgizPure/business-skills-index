# Jakeschincariol/closer-skill

[GitHub](https://github.com/Jakeschincariol/closer-skill) · Категория: [Продажи, outbound, GTM](../categories/sales.md)

**Тир B · 68.0/100 · место 39 из 74** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 160 |
| Последний push | 2026-11-01 |
| Лицензия | MIT |
| Скилов внутри | 11 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

11 скилов, заменяющих отдел продаж: лог активностей, поиск лидов, холодный outreach, follow-up, коучинг звонков, предложения, договоры и прогноз пайплайна.

## Как использовать

- Ведение пайплайна сделок без CRM
- Холодные письма и follow-up до назначения звонка
- Подсказки по возражениям во время звонка
- Генерация договора и КП по итогам звонка

## Ключевые скилы

`prospector`, `follow-up`, `sales-coach`, `pipeline`, `contract-writer`, `proposal-writer`, `forecaster`, `win-back`

## Установка

```bash
/plugin marketplace add Jakeschincariol/closer-skill && /plugin install closer-skill@closer-skill; или git clone и cp -r <11 папок> ~/.claude/skills/; либо вставить ссылку в Claude и сказать «install skill»
```

## Совместимость

- claude-code: declared
- claude-ai: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Python 3.8+ (stdlib); лучше с Gmail/Calendar-коннекторами Claude
- Безопасность: не замечено; отправка писем только после подтверждения

## Оценка куратора

7/10, проверено 2026-12-11. Продуманный sales-стек с тестами, но молодой репо. Единый общий модуль deals.py, unit-тесты к скриптам, human-in-the-loop; один большой коммит без истории.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: none.

11 скиллов для отдела продаж: лиды, cold outreach, follow-up, коучинг звонков, договоры. Новый репозиторий (ноябрь 2026); найдены только листинги в каталогах, отзывов нет.

- Минус: Нет внешних отзывов
- Минус: Очень новый, мало звёзд/истории

Источники:

- [skills.sh: jakeschincariol/closer-skill](https://www.skills.sh/jakeschincariol/closer-skill) — catalog
- [SkillsMP: Jakeschincariol/closer-skill](https://skillsmp.com/creators/jakeschincariol/closer-skill) — catalog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 7/10.

