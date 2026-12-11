# deanpeters/Product-Manager-Skills

[GitHub](https://github.com/deanpeters/Product-Manager-Skills) · Категория: [Продукт и исследования](../categories/product.md) · [Стратегия и консалтинг](../categories/strategy.md)

**Тир S · 83.5/100 · место 6 из 74** · статус: Кандидат · куратор 9/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 8331 |
| Последний push | 2026-12-11 |
| Лицензия | NOASSERTION |
| Скилов внутри | 235 |
| Формат | marketplace |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Фреймворк из ~100+ PM-скилов (с дублированием в плагинах) по жизненному циклу продукта: стратегия, discovery, PRD, приоритизация, ценообразование, EOL, карьера PM.

## Как использовать

- Написание PRD и user stories
- Подготовка и анализ discovery-интервью
- Конкурентный анализ и battle cards
- Ценообразование на основе финмодели и план вывода продукта из эксплуатации

## Ключевые скилы

`prd-development`, `discovery-interview-prep`, `problem-framing-canvas`, `positioning-statement`, `prioritization-advisor`, `finance-based-pricing-advisor`, `battle-card-builder`, `stakeholder-mapping`

## Установка

```bash
/plugin marketplace add deanpeters/Product-Manager-Skills, затем /plugin install product-manager-skills@pm-skills (или отдельный lifecycle-бандл); Codex — pm-skills-codex.zip из релиза (.agents/skills); claude.ai — загрузка ZIP starter pack
```

## Совместимость

- claude-code: declared
- cowork: declared
- codex: declared
- opencode: declared
- cursor: declared
- claude-ai: declared
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Нет обязательных; опциональное веб-приложение app/ с ключами Anthropic/OpenAI/Ollama
- Риск: лицензия CC BY-NC-SA: только некоммерческое использование
- Безопасность: не замечено (вызовы LLM только в опциональном app/main.py)

## Оценка куратора

9/10, проверено 2026-12-11. Лучший набор по продакт-менеджменту: discovery, стратегия, метрики. Лицензия некоммерческая: для внутренней работы подходит, перепродавать нельзя.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: positive.

Набор PM-скиллов (discovery, PRD, roadmap, метрики) от практика Дина Питерса. Автор и сообщество описывают его как «операционную модель продакта на AI»; SkillCritic — с оговорками: лицензия CC BY-NC-SA ограничивает коммерческое использование, нет eval-тестов.

- Плюс: Глубокая PM-экспертиза, известные фреймворки
- Плюс: Активный автор, подробная документация
- Минус: CC BY-NC-SA — неясность для коммерческого использования (#27)
- Минус: Нет тестов/evals
- Минус: Ошибки логики в отдельных скиллах (LTV, #29)

Источники:

- [Dean Peters: Finally, an AI product operating model](https://deanpeters.substack.com/p/finally-an-ai-product-operating-model) — blog
- [SkillCritic: deanpeters/Product-Manager-Skills — with caveats](https://skillcritic.com/skills/deanpeters/Product-Manager-Skills/) — catalog
- [GitHub issue #27: License clarification for commercial use](https://github.com/deanpeters/Product-Manager-Skills/issues/27) — issue
- [GitHub issue #29: LTV logic](https://github.com/deanpeters/Product-Manager-Skills/issues/29) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 9/10.

