# OneWave-AI/claude-skills

[GitHub](https://github.com/OneWave-AI/claude-skills) · Категория: [Сборники и каталоги](../categories/collections.md) · [Продажи, outbound, GTM](../categories/sales.md) · [Маркетинг и контент](../categories/marketing.md)

**Тир B · 65.5/100 · место 41 из 74** · статус: Наблюдаем · куратор 6/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 470 |
| Последний push | 2026-12-04 |
| Лицензия | MIT |
| Скилов внутри | 233 |
| Формат | marketplace |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

~230 однофайловых скилов агентства OneWave AI: продажи, маркетинг, консалтинг, операции, личные финансы и разработка, плюс оркестрация мультиагентных «армий».

## Как использовать

- Board deck и прогноз cash flow
- Разбор оттока (churn autopsy) и бюджетная оптимизация
- Аудит доступности сайта и бренд-консистентности
- Параллельный запуск множества агентов для больших задач

## Ключевые скилы

`board-deck-generator`, `cash-flow-forecaster`, `bookkeeping-close`, `churn-autopsy`, `brand-voice-analyzer`, `champion-identifier`, `ai-readiness-assessment`, `agent-army`

## Установка

```bash
git clone https://github.com/OneWave-AI/claude-skills.git ~/.claude/skills (или ~/.codex/skills); отдельный скил: claude skill install OneWave-AI/claude-skills/<skill-name>; есть .claude-plugin/marketplace.json с плагинами agent-army, scout-pro
```

## Совместимость

- claude-code: declared
- codex: declared
- cursor: declared
- gemini-cli: declared
- cowork: declared
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Скилы в основном zero-dependency; agent-army потребляет много токенов; промо OneWave AI
- Безопасность: не замечено

## Оценка куратора

6/10, проверено 2026-12-11. Большой, но разношёрстный каталог. Много references, но качество неоднородно и разброс тем (вплоть до bracket-predictor); мало тестов.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: none.

200+ скиллов для продаж, маркетинга, дизайна и инженерии от консалтинга OneWave AI. Найдены листинги (followagents) и собственные страницы компании; независимых отзывов нет. Библиотека служит витриной услуг OneWave по кастомным скиллам (вывод).

- Плюс: Большой охват
- Минус: Нет независимых отзывов

Источники:

- [FollowAgents: OneWave Claude Skills Library](https://followagents.com/en/agents/onewave-ai-claude-skills) — catalog
- [OneWave AI: Custom Claude Skills](https://www.onewave-ai.com/custom-claude-skills) — blog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус watch, оценка 6/10.

