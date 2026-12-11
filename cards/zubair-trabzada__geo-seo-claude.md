# zubair-trabzada/geo-seo-claude

[GitHub](https://github.com/zubair-trabzada/geo-seo-claude) · Категория: [SEO и AI-поиск (GEO)](../categories/seo.md)

**Тир B · 64.0/100 · место 45 из 74** · статус: Кандидат · куратор 6/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 12242 |
| Последний push | 2026-12-11 |
| Лицензия | MIT |
| Скилов внутри | 16 |
| Формат | skill-md |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

GEO-first SEO: оптимизация сайта под AI-поиск (ChatGPT, Perplexity, AI Overviews) — citability, AI-краулеры, llms.txt, бренд-упоминания, schema и PDF-отчёты.

## Как использовать

- GEO-аудит сайта под AI-поиск
- Генерация llms.txt и schema-разметки
- Проверка доступа AI-краулеров в robots.txt
- GEO-предложение клиенту агентства

## Ключевые скилы

`geo-audit`, `geo-citability`, `geo-crawlers`, `geo-llmstxt`, `geo-schema`, `geo-brand-mentions`, `geo-platform-optimizer`, `geo-report-pdf`

## Установка

```bash
curl -fsSL https://raw.githubusercontent.com/zubair-trabzada/geo-seo-claude/main/install.sh | bash (Windows: install-win.sh из Git Bash); ставит в ~/.claude/skills/geo с отдельным .venv
```

## Совместимость

- claude-code: declared

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Python в изолированном .venv (fetch, reportlab); промо Skool-сообщества
- Риск: открыт issue CSRF/SSRF в fetch_page.py (#97)
- Риск: установка curl\|sh
- Безопасность: установка через curl \| bash; скрипты загружают страницы сайтов (ожидаемо)

## Оценка куратора

6/10, проверено 2026-12-11. Полезен для GEO, то есть видимости в AI-поиске. Ждать фикса #97; веб-часть не запускать.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

GEO/SEO-аудит для AI-поиска (llms.txt, AI-краулеры, PDF-отчёты для клиентов). На Reddit — в основном репосты-анонсы без отзывов о реальном использовании; SkillCritic — с оговорками: curl\|sh установка, предодобренные shell-команды, ориентир на агентские продажи. Автор продвигает свой Skool-курс.

- Плюс: Готовые клиентские PDF-отчёты
- Плюс: Проверка доступа AI-краулеров, llms.txt
- Минус: Ложные находки (#81/#100)
- Минус: Ориентир на продажу агентских услуг
- Минус: Мало реальных отзывов

Источники:

- [GEO-SEO Claude Skills. OpenSource](https://www.reddit.com/r/MicroSEO/comments/1sli9cb/) — reddit
- [Someone just open-sourced a tool that optimizes your website for AI search engines](https://www.reddit.com/r/StartupMind/comments/1rq6drs/) — reddit
- [SkillCritic: zubair-trabzada/geo-seo-claude — with caveats](https://skillcritic.com/skills/zubair-trabzada/geo-seo-claude/) — catalog
- [GitHub issue #97: CSRF/SSRF in fetch_page.py](https://github.com/zubair-trabzada/geo-seo-claude/issues/97) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 6/10.

