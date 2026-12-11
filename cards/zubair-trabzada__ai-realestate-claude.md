# zubair-trabzada/ai-realestate-claude

[GitHub](https://github.com/zubair-trabzada/ai-realestate-claude) · Категория: [Недвижимость](../categories/realestate.md)

**Тир D · 43.3/100 · место 69 из 74** · статус: Наблюдаем · куратор 5/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 223 |
| Последний push | 2026-04-29 |
| Лицензия | MIT |
| Скилов внутри | 15 |
| Формат | skill-md |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

15 скилов и 5 агентов для анализа недвижимости (США): comps, арендный доход, район, инвестсценарии (BRRRR, flip), коммерческая недвижимость и PDF-отчёты.

## Как использовать

- Оценка объекта и сравнимых продаж
- Расчёт cash flow, cap rate и cash-on-cash
- Сценарии fix-and-flip и BRRRR
- Тексты листингов для агентов

## Ключевые скилы

`realestate-analyze`, `realestate-comps`, `realestate-rental`, `realestate-invest`, `realestate-flip`, `realestate-commercial`, `realestate-mortgage`, `realestate-report-pdf`

## Установка

```bash
curl -fsSL https://raw.githubusercontent.com/zubair-trabzada/ai-realestate-claude/main/install.sh | bash (или git clone && ./install.sh)
```

## Совместимость

- claude-code: declared

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Python reportlab; данные — из веб-поиска агента
- Риск: установка curl\|sh
- Безопасность: установка через curl \| bash

## Оценка куратора

5/10, проверено 2026-12-11. Нишевый шаблонный набор без верифицируемых данных. Шаблон автора, без frontmatter у оркестратора, без тестов; ориентирован на рынок США.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: none.

Исследовательский движок по недвижимости (comps, аренда, район, инвест-анализ). Найдены только каталоги; отзывов нет. Автор продвигает своё Skool-сообщество.

- Минус: Нет отзывов
- Минус: Данные из веб-поиска, не из MLS

Источники:

- [skills.rest: ai-realestate-claude](https://skills.rest/repo/zubair-trabzada/ai-realestate-claude) — catalog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус watch, оценка 5/10.

