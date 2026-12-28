# tradermonty/claude-trading-skills

[GitHub](https://github.com/tradermonty/claude-trading-skills) · Категория: [Инвестиции и анализ компаний](../categories/investing.md)

**Тир S · 83.9/100 · место 4 из 94** · статус: Кандидат · куратор 8/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 11333 |
| Последний push | 2026-12-28 |
| Лицензия | MIT |
| Скилов внутри | 177 |
| Формат | marketplace |
| Язык | en, ja |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

~80 скилов (с дублями в плагинах) для частного инвестора и свинг-трейдера: анализ рынка, ширина рынка, скринеры (CANSLIM, дивиденды), бэктест, риск-менеджмент и журнал сделок.

## Как использовать

- Ежедневный обзор рынка и дашборд
- Скрининг акций по CANSLIM/дивидендному росту
- Планирование сделки с риск-лимитами
- Бэктест и разработка стратегий

## Ключевые скилы

`breadth-chart-analyst`, `canslim-screener`, `dividend-growth-ranker`, `backtest-expert`, `breakout-trade-planner`, `drawdown-circuit-breaker`, `earnings-calendar`, `economic-calendar-fetcher`

## Установка

```bash
claude plugin marketplace add tradermonty/claude-trading-skills && claude plugin install trading-skills-analysis@claude-trading-skills; Codex: codex plugin marketplace add tradermonty/claude-trading-skills; или скопировать папку скила в ~/.claude/skills/
```

## Совместимость

- claude-code: declared
- claude-ai: declared
- codex: declared
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Опционально платные API рыночных данных (FMP, FINVIZ и др.), есть режим без платных API; ~1700 Python-скриптов
- Безопасность: есть SECURITY.md и privacy policy; большой объём скриптов с сетевыми запросами к дата-провайдерам — проверять ключи

## Оценка куратора

8/10, проверено 2026-12-28. Лучший набор для частного инвестора, но для бизнес-задач вторичен. Нужны платные FMP и FINVIZ.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: positive.

74–77 трейдинговых скиллов (режим рынка, скринеры VCP/CANSLIM, position sizing, журнал сделок). Подробный честный обзор MoneyFlock: «мастерская, а не робот», активно поддерживается (1500 коммитов, 41 контрибьютор), индекс честно показывает непроверенные скиллы. SkillCritic: требует платных FMP/FINVIZ, Alpaca.

- Плюс: Активное сопровождение, процессный подход
- Плюс: Честный индекс статусов проверки
- Плюс: Журнал и пост-трейд ревью
- Минус: Нужны платные данные (FMP, FINVIZ Elite)
- Минус: Не для автотрейдинга и скальпинга
- Минус: Часть скиллов beta

Источники:

- [Tradermonty Claude Trading Skills: An Honest Review](https://www.moneyflock.com/contents/articles/tradermonty-claude-trading-skills-review) — blog, 2026-11-29
- [SkillCritic: tradermonty/claude-trading-skills — with caveats](https://skillcritic.com/skills/tradermonty/claude-trading-skills/) — catalog
- [Issue #1285: total loss dropped from win rate](https://github.com/tradermonty/claude-trading-skills/issues/1285) — issue, 2026-12-25

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 8/10.
- 2026-12-28: исправлено завышение доли прибыльных сделок при полной потере (https://github.com/tradermonty/claude-trading-skills/pull/1286); открыт баг перезаписи пакетных разборов (https://github.com/tradermonty/claude-trading-skills/issues/1347). Оценка без изменений.

