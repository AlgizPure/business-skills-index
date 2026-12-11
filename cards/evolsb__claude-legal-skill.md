# evolsb/claude-legal-skill

[GitHub](https://github.com/evolsb/claude-legal-skill) · Категория: [Право и комплаенс](../categories/legal.md)

**Тир B · 65.2/100 · место 42 из 74** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 533 |
| Последний push | 2026-07-23 |
| Лицензия | MIT |
| Скилов внутри | 1 |
| Формат | skill-md |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Один скил ревью договоров с детекцией рисков по таксономии CUAD (41 категория), сравнением с рыночными стандартами и redline-правками для юристов.

## Как использовать

- Ревью NDA с позиции получающей стороны
- Анализ SaaS- и merchant-договоров
- Due diligence договоров при M&A
- Подготовка redlines к переговорам

## Ключевые скилы

`contract-review`

## Установка

```bash
git clone https://github.com/evolsb/claude-legal-skill ~/.claude/skills/contract-review (Codex: ~/.codex/skills/contract-review); опционально pip install git+https://github.com/evolsb/legal-redline-tools.git для redline-документов
```

## Совместимость

- claude-code: declared
- codex: declared
- cursor: declared
- gemini-cli: declared
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Опционально Python-пакет legal-redline-tools автора
- Безопасность: не замечено

## Оценка куратора

7/10, проверено 2026-12-11. Методически сильный юридический скил. Хорошо обоснованная методика (CUAD, бенчмарки), файл назван skill.md в нижнем регистре; тестов нет.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Скилл ревью договоров (NDA, SaaS/MSA, merchant) с учётом позиции стороны, рыночными бенчмарками и конкретными редлайнами на базе CUAD. Авторский пост на r/ClaudeAI подробен; независимых отзывов мало. Баг: файл skill.md в нижнем регистре не определяется на Linux.

- Плюс: Учёт позиции стороны, конкретные редлайны
- Плюс: Основан на датасете CUAD
- Минус: Не юридическая консультация
- Минус: Баг регистра имени файла (#13)

Источники:

- [I built a free contract review skill for Claude Code](https://www.reddit.com/r/ClaudeAI/comments/1r6tse1/i_built_a_free_contract_review_skill_for_claude/) — reddit
- [GitHub issue #13: skill.md lowercase not detected on Linux](https://github.com/evolsb/claude-legal-skill/issues/13) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 7/10.

