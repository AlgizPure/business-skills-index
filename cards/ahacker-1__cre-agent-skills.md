# ahacker-1/cre-agent-skills

[GitHub](https://github.com/ahacker-1/cre-agent-skills) · Категория: [Недвижимость](../categories/realestate.md)

**Тир A · 78.1/100 · место 15 из 94** · статус: Кандидат · куратор 8/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 168 |
| Последний push | 2026-12-24 |
| Лицензия | Apache-2.0 |
| Скилов внутри | 14 |
| Формат | marketplace |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

14 пакетов (~90 саб-скилов) для коммерческой недвижимости: андеррайтинг, due diligence, финансирование, брокеридж, юридика, закрытие сделок, asset management и кредитный анализ.

## Как использовать

- Разбор rent roll и T-12
- Андеррайтинг и IC-memo по объекту
- Сравнение предложений кредиторов
- Квартальные отчёты LP и стресс-тесты портфеля

## Ключевые скилы

`cre-underwriting`, `cre-due-diligence`, `cre-document-ingestion`, `cre-financing`, `cre-lender-credit`, `cre-asset-management`, `cre-closing`, `cre-legal`

## Установка

```bash
/plugin install aicn-cre-acquisitions --marketplace ahacker-1/cre-agent-skills (а также aicn-cre-financing-legal-closing, aicn-cre-asset-management, aicn-cre-development, aicn-cre-lender-credit и др.); или копировать пакет в ~/.claude/skills; отдельные .md можно вставлять в любой LLM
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

- Зависимость: нет; промо The AI Consulting Network
- Безопасность: не замечено

## Оценка куратора

8/10, проверено 2026-12-28. Редкая глубокая CRE-экспертиза. Глубокая доменная экспертиза (автор J.D.), research-файлы, human-review гейты; тестов нет.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: positive.

Скиллы для коммерческой недвижимости (андеррайтинг, due diligence, финансирование, закрытие сделок) от практика Avi Hacker. Автор раздаёт фреймворк в Substack и LinkedIn; независимых отзывов немного, каталоги (aiteamguide) описывают как пригодный для андеррайтинга.

- Плюс: Редкая ниша CRE с практической экспертизой
- Минус: Мало независимых отзывов
- Минус: Нет встроенных данных по объектам (#4)

Источники:

- [I'm giving away my CRE AI framework](https://avihacker.substack.com/p/im-giving-away-my-cre-ai-framework) — blog
- [aiteamguide: CRE Agent Skills](https://aiteamguide.com/hub/skills/ahacker-1-cre-agent-skills/) — catalog
- [LinkedIn: CRE Agent Skills: 25 AI Tools](https://www.linkedin.com/posts/avi-hacker_github-ahacker-1cre-agent-skills-25-standalone-activity-7444741199246036992-k_) — blog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 8/10.
- 2026-12-28: v1.9.1 (https://github.com/ahacker-1/cre-agent-skills/releases/tag/v1.9.1) — исправлен пример, где кредит ниже минимума агентства проходил проверку; минимальный DSCR поднят с 1,20 до 1,25. Старые версии обновить. Оценка без изменений.

