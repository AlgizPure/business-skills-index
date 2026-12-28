# coreyhaines31/marketingskills

[GitHub](https://github.com/coreyhaines31/marketingskills) · Категория: [Маркетинг и контент](../categories/marketing.md) · [SEO и AI-поиск (GEO)](../categories/seo.md)

**Тир S · 83.0/100 · место 6 из 94** · статус: Кандидат · куратор 8/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 68952 |
| Последний push | 2026-12-25 |
| Лицензия | MIT |
| Скилов внутри | 53 |
| Формат | marketplace |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Популярная коллекция из 53 маркетинговых скилов: CRO, копирайтинг, SEO, аналитика, ценообразование, email, запуски.

## Как использовать

- Аудит и оптимизация конверсии лендинга
- Написание копирайта и email-цепочек
- Программатик SEO и AI-SEO
- Планирование запуска продукта и ценообразования

## Ключевые скилы

`cro`, `copywriting`, `programmatic-seo`, `ai-seo`, `pricing`, `launch`, `cold-email`, `analytics`

## Установка

```bash
npx skills add coreyhaines31/marketingskills (опц. --skill cro copywriting, -a claude-code) или /plugin marketplace add coreyhaines31/marketingskills
```

## Совместимость

- claude-code: declared
- codex: declared
- cursor: declared
- antigravity: by-standard
- kimi: by-standard
- opencode: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Опционально CLI/API маркетинговых инструментов; промо агентства Conversion Factory, Swipe Files, Magister
- Риск: партнёрские интеграции вендоров внутри скилов (AdPlug, PR #1223) и поток промо-PR
- Безопасность: не замечено; есть собственный сканер скрытого контента (check-hidden-content.mjs)

## Оценка куратора

8/10, проверено 2026-12-28. Эталон маркетинговых скилов: 53 скила, частые релизы, регрессионные evals. Для Heard & Booked и Deep & Bold подходят cro, copywriting, pricing, launch и cold-email. В README есть партнёрские ссылки; уязвимость SSRF в teardown.mjs закрыта (#1094).

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Самый популярный маркетинговый набор (≈66K звёзд): CRO, копирайтинг, SEO, email, paid, pricing и т.д. Независимый обзор aiparabellum после теста называет скиллы конкретными, короткими и честными о пробелах; на Reddit его рекомендуют маркетологам как первый выбор. SkillCritic — recommended с оговоркой прочитать раскрытие партнёрств. В декабре 2026 два небольших слепых теста (PPC.io и MOIC) не нашли явного выигрыша перед Claude без скилов.

- Плюс: Конкретные, хорошо структурированные скиллы под маркетинг SaaS
- Плюс: Активное сопровождение, CI с проверкой скрытого контента
- Плюс: Широкое признание сообщества
- Плюс: PPC.io советует ставить 5 из 10 проверенных: ai-seo, cold-email, content-strategy, copywriting, programmatic-seo
- Минус: Есть партнёрские/реферальные упоминания сервисов
- Минус: Отдельные скрипты имели уязвимости (SSRF в teardown.mjs, исправлено)
- Минус: Ориентирован на SaaS/B2B
- Минус: Вендорские партнёрства внутри скилов
- Минус: В двух небольших слепых тестах нет явного выигрыша перед Claude без скилов

Источники:

- [Corey Haines Marketing Skills for Claude Code (review)](https://aiparabellum.com/corey-haines-marketing-skills-for-claude-code/) — blog, 2026-12-09
- [What are the Must-Have Claude Skills for marketers in 2026?](https://www.reddit.com/r/ClaudeAI/comments/1qi080n/what_are_the_musthave_claude_skills_for_marketers/) — reddit
- [X: PaulKlayVC about marketingskills](https://x.com/PaulKlayVC/status/2128853595013492774) — x
- [SkillCritic: coreyhaines31/marketingskills — recommended](https://skillcritic.com/skills/coreyhaines31/marketingskills/) — catalog
- [GitHub issue #1094: teardown.mjs SSRF](https://github.com/coreyhaines31/marketingskills/issues/1094) — issue
- [GitHub issue #931: CI: fail on hidden content in skill files](https://github.com/coreyhaines31/marketingskills/issues/931) — issue
- [PR #1223: AdPlug partner](https://github.com/coreyhaines31/marketingskills/pull/1223) — issue, 2026-12-17
- [Issue #1227: role-address guardrail conflict](https://github.com/coreyhaines31/marketingskills/issues/1227) — issue, 2026-12-18
- [PPC.io: I Tested 10 Claude Marketing Skills](https://ppc.io/blog/claude-marketing-skills) — blog, 2026-12-25
- [MOIC: We Tested Five Popular Marketing Skills for Claude](https://www.moicdigital.com/blog/claude-marketing-skills-test) — blog, 2026-12-22
- [PR #1100: SSRF guard closed unmerged](https://github.com/coreyhaines31/marketingskills/pull/1100) — issue, 2026-12-22

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 9/10.
- 2026-12-21: добавлен флаг: смёржен PR #1223 (https://github.com/coreyhaines31/marketingskills/pull/1223) с партнёром AdPlug, продолжается поток вендорских PR (#1205); противоречие guardrail по role-адресам в prospecting (#1227). Оценка без изменений.
- 2026-12-28: оценка 9 → 8: два слепых теста не показали явного выигрыша от скилов — PPC.io, 18 из 40 побед со скилом (https://ppc.io/blog/claude-marketing-skills), и MOIC, 5 паков, 120 текстов (https://www.moicdigital.com/blog/claude-marketing-skills-test); защита от SSRF закрыта без слияния (https://github.com/coreyhaines31/marketingskills/pull/1100), смёржено продолжение платного партнёрства AdPlug (PR #1245). Тесты маленькие, PPC.io раздаёт свои скилы.

