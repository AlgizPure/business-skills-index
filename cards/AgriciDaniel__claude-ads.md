# AgriciDaniel/claude-ads

[GitHub](https://github.com/AgriciDaniel/claude-ads) · Категория: [Платная реклама](../categories/ads.md)

**Тир S · 81.0/100 · место 9 из 74** · статус: Кандидат · куратор 8/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 11697 |
| Последний push | 2026-12-02 |
| Лицензия | MIT |
| Скилов внутри | 34 |
| Формат | marketplace |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Плагин paid-media операций для 12 рекламных платформ: детерминированные аудиты, диагностика бюджета/MER, скоринг аккаунтов, версионные JSON-отчёты и изменения только с подтверждением.

## Как использовать

- Аудит Google/Meta Ads по экспорту
- Поиск перерасхода бюджета и MER-диагностика
- Планирование и запуск кампаний
- Настройка server-side трекинга и атрибуции

## Ключевые скилы

`ads-audit`, `ads-google`, `ads-meta`, `ads-budget`, `ads-attribution`, `ads-creative`, `ads-plan`, `ads-server-side-tracking`

## Установка

```bash
/plugin install paid-ads --marketplace agricidaniel/claude-ads (или claude plugin marketplace add AgriciDaniel/claude-ads && claude plugin install paid-ads@ai-marketing-hub-claude-ads); standalone: bash install.sh; для claude.ai — ZIP-скил
```

## Совместимость

- claude-code: declared
- codex: declared
- claude-ai: declared
- gemini-cli: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Python CLI claude-ads-core (hash-locked .venv), опционально API рекламных платформ, генерация изображений
- Риск: установка curl\|bash (#31 закрыт)
- Безопасность: read-only по умолчанию, изменения с diff и rollback; fetch_page.py с ограничениями — не замечено

## Оценка куратора

8/10, проверено 2026-12-11. Сильный аудит платной рекламы на 12 площадках. Уязвимости закрыты, но ставить вручную, а не через curl\|bash.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Скилл для аудита и управления рекламой (Google/Meta/TikTok и др.). SkillCritic — recommended (read-only по умолчанию, approval gates), finds.dev даёт обзор; на Reddit пользователи спрашивают о безопасности, т.к. Claude отказывается автоматически ставить «недоверенный» код с доступом к рекламным аккаунтам.

- Плюс: Read-only по умолчанию, шлюзы подтверждения
- Плюс: Полный охват рекламных платформ
- Минус: Python-зависимости, curl-to-bash установщик
- Минус: Ложные находки аудита (#75)
- Минус: Тот же автор, что и claude-seo — риск промо

Источники:

- [AgriciDaniel/claude-ads - is it safe & working good?](https://www.reddit.com/r/ClaudeAI/comments/1v8tkeh/agricidanielclaudeads_is_it_safeworking_good/) — reddit
- [finds.dev: AgriciDaniel/claude-ads](https://finds.dev/repo/AgriciDaniel/claude-ads) — blog
- [SkillCritic: AgriciDaniel/claude-ads — recommended](https://skillcritic.com/skills/AgriciDaniel/claude-ads/) — catalog
- [GitHub issue #31: curl-to-bash supply chain](https://github.com/AgriciDaniel/claude-ads/issues/31) — issue
- [GitHub issue #30: path traversal](https://github.com/AgriciDaniel/claude-ads/issues/30) — issue
- [GitHub issue #88: vulnerable pinned deps](https://github.com/AgriciDaniel/claude-ads/issues/88) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 8/10.

