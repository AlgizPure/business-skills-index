# anthropics/financial-services

[GitHub](https://github.com/anthropics/financial-services) · Категория: [Финансы, учёт, налоги](../categories/finance.md) · [Инвестиции и анализ компаний](../categories/investing.md)

**Тир S · 89.8/100 · место 2 из 94** · статус: Кандидат · куратор 9/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 42329 |
| Последний push | 2026-11-30 |
| Лицензия | Apache-2.0 |
| Скилов внутри | 112 |
| Формат | marketplace |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Официальные референсные агенты, скилы и коннекторы Anthropic для инвестбанкинга, equity research, PE и wealth management (DCF, LBO, comps, KYC, сверки).

## Как использовать

- Построение DCF/LBO/3-statement моделей в Excel
- Earnings preview и разбор отчётности
- Подготовка pitch deck и CIM для сделки
- GL-сверки и KYC-разбор документов

## Ключевые скилы

`dcf-model`, `lbo-model`, `3-statement-model`, `comps-analysis`, `earnings-analysis`, `ic-memo`, `gl-recon`, `kyc-doc-parse`

## Установка

```bash
claude plugin marketplace add anthropics/financial-services, затем claude plugin install financial-analysis@claude-for-financial-services (или pitch-agent, gl-reconciler, equity-research и др.); в Cowork — из каталога плагинов; также как шаблоны Claude Managed Agents
```

## Совместимость

- cowork: declared
- claude-code: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Платные дата-коннекторы MCP (FactSet, S&P, PitchBook и др. по желанию), Microsoft 365 add-in, Claude Managed Agents API
- Риск: kyc-screener 0.1.0 может выдать «clear» при пробелах в проверке (#434); до исправления не использовать для решений
- Безопасность: не замечено; админ-скрипты MS365 работают с Azure-ключами (ожидаемо)

## Оценка куратора

9/10, проверено 2026-12-28. Официальный эталон для финансового анализа: модели, DCF, отчёты, due diligence. Ориентирован на инвестбанкинг и PE. Для МСБ берите отдельные скилы анализа и моделей. Платные дата-провайдеры через MCP нужны только для рыночных данных.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Набор плагинов Anthropic для финансового сектора (IB, PE, equity research, wealth). Обзоры хвалят как стартовую точку, но SkillCritic и consultance.ai отмечают, что это «черновой» инструментарий: часть скиллов дублируется, а данные требуют платных провайдеров.

- Плюс: Официальный, бесплатный, широкий охват финансовых ролей
- Плюс: Хорошие шаблоны для моделей/комп-анализа
- Минус: Коннекторы рассчитаны на платные дата-провайдеры (FactSet, S&P, PitchBook и т.п.)
- Минус: Дублирующиеся скиллы, черновое качество
- Минус: Wealth-management плагин удалён (issue #367)
- Минус: Открытые ошибки в kyc-screener, dcf-model и 3-statement-model

Источники:

- [SkillCritic: anthropics/financial-services — with caveats](https://skillcritic.com/skills/anthropics/financial-services/) — catalog
- [Anthropic Financial Services Plugins Review 2026](https://consultance.ai/blog/anthropic-financial-services-plugins-review-2026) — blog
- [HN discussion: financial-services](https://news.ycombinator.com/item?id=48023533) — hn
- [GitHub issue #367: wealth-management plugin removed](https://github.com/anthropics/financial-services/issues/367) — issue
- [Issue #434: kyc-screener gaps become clear](https://github.com/anthropics/financial-services/issues/434) — issue, 2026-12-24
- [PR #431: dcf-model exit multiple discounting](https://github.com/anthropics/financial-services/pull/431) — issue, 2026-12-23

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 9/10.
- 2026-12-28: добавлен флаг риска: в ~160 синтетических прогонах kyc-screener скилы не загружались, а пробелы превращались в «clear» (https://github.com/anthropics/financial-services/issues/434); открыт PR об ошибке dcf-model, завышение терминальной стоимости на 4,9% в примере (https://github.com/anthropics/financial-services/pull/431). Оценка куратора без изменений.

