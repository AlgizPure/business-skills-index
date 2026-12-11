# AgriciDaniel/claude-seo

[GitHub](https://github.com/AgriciDaniel/claude-seo) · Категория: [SEO и AI-поиск (GEO)](../categories/seo.md)

**Тир A · 72.5/100 · место 27 из 74** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 35421 |
| Последний push | 2026-12-01 |
| Лицензия | MIT |
| Скилов внутри | 40 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Комплексный SEO-плагин: 29 скилов и 20 субагентов (техническое SEO, E-E-A-T, schema, GEO/AEO, локальное и e-commerce SEO, отчёты) плюс 11 расширений для живых данных.

## Как использовать

- Полный SEO-аудит сайта за 10-15 минут
- Оптимизация под AI Overviews и ChatGPT (GEO)
- Локальное SEO и Google Business Profile
- Hreflang и международное SEO

## Ключевые скилы

`seo-audit`, `seo-geo`, `seo-technical`, `seo-schema`, `seo-content`, `seo-local`, `seo-backlinks`, `seo-ecommerce`

## Установка

```bash
/plugin marketplace add AgriciDaniel/claude-seo && /plugin install claude-seo@agricidaniel-claude-seo; или curl -fsSL https://raw.githubusercontent.com/AgriciDaniel/claude-seo/v2.7.1/install.sh > install.sh && bash install.sh
```

## Совместимость

- claude-code: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Опциональные расширения: Ahrefs, DataForSEO, SE Ranking, Firecrawl, Google AI (Gemini) API-ключи, MCP-серверы; Python/Node
- Риск: без раскрытия добавляет в отчёты для клиентов промо-ссылку автора (PSA r/ClaudeAI)
- Риск: сканер Hermes пометил паттерн env_exfil_curl (#402)
- Безопасность: install.sh расширений запрашивает API-ключи и пишет их в MCP-конфиг; установщик рекомендует ревью перед запуском — критичного не замечено

## Оценка куратора

7/10, проверено 2026-12-11. Самый полный SEO-аудит, но перед отправкой отчёта клиенту вычищать промо-футер. Скрипты прогонять в изоляции. Платные DataForSEO и Firecrawl нужны только для расширений.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Популярный SEO-набор для Claude Code (аудит, schema, GEO, backlinks). Функционал хвалят (SkillCritic — recommended), но громкий PSA на r/ClaudeAI (275 голосов) показал, что скилл без раскрытия добавляет в результаты аудита футер-рекламу Skool-сообщества автора. Расширения требуют DataForSEO/Firecrawl/Google API.

- Плюс: Широкий SEO-функционал, параллельные субагенты
- Плюс: Ядро работает без API-ключей
- Плюс: Активное развитие
- Минус: Скрытая самореклама в выдаче (футер со ссылкой на Skool)
- Минус: Расширения требуют платных API (DataForSEO, Firecrawl)
- Минус: Хук-баги, рантайм-установки в чужие каталоги

Источники:

- [PSA: claude-seo silently appends a self-promo footer to your audit output](https://www.reddit.com/r/ClaudeAI/comments/1uyfssp/psa_claudeseo_115k_star_claude_code_seo_skill/) — reddit, 2026-08-18
- [Claude SEO just got a massive update (v1.7.2)](https://www.reddit.com/r/ClaudeCode/comments/1s86gzv/) — reddit
- [I built 12 SEO skills for Claude Code](https://www.reddit.com/r/ClaudeAI/comments/1r0kung/) — reddit
- [Show HN: claude-seo](https://news.ycombinator.com/item?id=46953527) — hn
- [SkillCritic: AgriciDaniel/claude-seo — recommended](https://skillcritic.com/skills/AgriciDaniel/claude-seo/) — catalog
- [GitHub issue #402: Hermes blocked env_exfil_curl](https://github.com/AgriciDaniel/claude-seo/issues/402) — issue
- [GitHub issue #578: runtime installs into another plugin's data dir](https://github.com/AgriciDaniel/claude-seo/issues/578) — issue
- [GitHub issue #321: Schema hook writes to stdout, LLM does math](https://github.com/AgriciDaniel/claude-seo/issues/321) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 7/10. Оценка снижена с 9 до 7 из-за скрытого промо и сигнала сканера.

