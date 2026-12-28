# OpenClaudia/openclaudia-skills

[GitHub](https://github.com/OpenClaudia/openclaudia-skills) · Категория: [Маркетинг и контент](../categories/marketing.md) · [SEO и AI-поиск (GEO)](../categories/seo.md)

**Тир B · 63.2/100 · место 58 из 94** · статус: Кандидат · куратор 6/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 782 |
| Последний push | 2026-12-27 |
| Лицензия | MIT |
| Скилов внутри | 78 |
| Формат | skill-md |
| Язык | en (есть i18n) |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

78 маркетинговых скилов: SEO, GEO, контент, email, реклама, аналитика, соцсети и интеграции (HubSpot, Apollo, Ahrefs, GSC).

## Как использовать

- SEO/GEO-аудит и поиск запросов для AI-поиска
- Контент-календарь и репурпосинг
- Отчёт по трафику конкурентов
- Outreach через Apollo и HubSpot

## Ключевые скилы

`seo-audit`, `geo-analysis`, `content-strategy`, `competitor-traffic-report`, `gsc-portfolio-audit`, `email-sequence`, `google-ads-report`, `brand-monitor`

## Установка

```bash
npx openclaudia install --all (или выборочно); npx skills add OpenClaudia/openclaudia-skills; вручную cp -r skills/<name> ~/.claude/skills/
```

## Совместимость

- claude-code: declared
- codex: declared
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: API-ключи Ahrefs, Brand.dev, Google (GSC/GA), Apollo, HubSpot и др. в .env
- Риск: многие скилы требуют предоплаченный аккаунт glasser-research
- Безопасность: скрипты делают сетевые вызовы к API с ключами из .env (ожидаемо); иначе не замечено

## Оценка куратора

6/10, проверено 2026-12-28. Широко, но неравномерно по глубине. Широкий охват, часть скилов — тонкие обёртки над API; без тестов и релизов.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Маркетинговые скиллы OpenClaudia (SEO, контент, email, ads, аналитика). Обзор hysenlabs указывает на путаницу с числом скиллов (34/57/78) и на то, что многие скиллы требуют платных API-ключей (DataForSEO, Google Ads, YouTube, предоплаченный аккаунт glasser-research); seoagent даёт оценку C, aigrowthrank — предупреждения по разрешениям.

- Плюс: MIT, широкий набор маркетинговых задач
- Минус: Несогласованное количество скиллов
- Минус: Много платных API-зависимостей
- Минус: Средняя оценка качества (C)

Источники:

- [OpenClaudia Skills: 34 or 78, and the API Key Bill](https://hysenlabs.com/projects/openclaudia-openclaudia-skills) — blog
- [seoagent skill-grader: openclaudia-skills graded C](https://seoagent.com/skill-grader/OpenClaudia/openclaudia-skills) — catalog
- [aigrowthrank: OpenClaudia Skills security review](https://aigrowthrank.com/en/skills/openclaudia-skills/) — catalog
- [MOIC: We Tested Five Popular Marketing Skills for Claude](https://www.moicdigital.com/blog/claude-marketing-skills-test) — blog, 2026-12-22

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 6/10.
- 2026-12-28: маркетинговый пак вошёл в слепой тест MOIC (https://www.moicdigital.com/blog/claude-marketing-skills-test): явного выигрыша перед Claude без скилов нет. Вывод общий по пяти пакам, оценка без изменений.

