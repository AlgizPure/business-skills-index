# gmapsscraper/google-maps-agent-skills

[GitHub](https://github.com/gmapsscraper/google-maps-agent-skills) · Категория: [Продажи, outbound, GTM](../categories/sales.md)

**Тир D · 32.6/100 · место 74 из 74** · статус: Отклонён · куратор 4/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 134 |
| Последний push | 2026-05-31 |
| Лицензия | MIT |
| Скилов внутри | 8 |
| Формат | skill-md |
| Язык | en (+README на 8 языках) |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

8 скилов для лидогенерации по Google Maps: выгрузка компаний, извлечение email, анализ отзывов и конкурентов, холодные письма — через платный API gmapsscraper.io.

## Как использовать

- Сбор базы локальных бизнесов по категории и городу
- Поиск контактных email для холодного outreach
- Анализ конкурентов по отзывам
- Экспорт лидов в HubSpot/Pipedrive

## Ключевые скилы

`google-maps-scraper`, `google-maps-leads`, `business-email-extractor`, `local-business-finder`, `google-maps-export`, `cold-email-local-business`, `competitor-analysis-local`, `google-maps-reviews-scraper`

## Установка

```bash
npx clawhub@latest install gmapsscraper/google-maps-scraper или npx skills add gmapsscraper/google-maps-agent-skills/google-maps-scraper (или cp -r google-maps-scraper/ ~/.claude/skills/)
```

## Совместимость

- claude-code: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Платный API gmapsscraper.io (GMAPS_SCRAPER_API_KEY, кредиты), curl
- Риск: требует платный API gmapsscraper.io
- Риск: сбор email с Google Maps: риски ToS Google и GDPR
- Безопасность: запросы к API автора через curl с ключом; юридические риски сбора персональных данных/email (GDPR, ToS Google)

## Оценка куратора

4/10, проверено 2026-12-11. Не рекомендую для Heard & Booked: правовые риски сбора контактов. Лиды лучше брать из легальных B2B-баз.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

8 скиллов для сбора данных о компаниях из Google Maps (лидогенерация). Есть страница на Product Hunt; скиллы работают через платный API gmapsscraper.io. Независимых отзывов нет.

- Плюс: Простая лидогенерация по локальному бизнесу
- Минус: Зависимость от платного API
- Минус: Нет отзывов

Источники:

- [Product Hunt: Google Maps Agent Skills](https://www.producthunt.com/products/google-maps-agent-skills) — ph
- [gmapsscraper.io](https://gmapsscraper.io/) — blog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус rejected, оценка 4/10. Отклонён по правовым рискам.

