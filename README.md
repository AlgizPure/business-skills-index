# Персональная библиотека скилов Альгиза для AI-агентов

Витрина с фильтрами и поиском: **[algizpure.github.io/business-skills-index](https://algizpure.github.io/business-skills-index/)**

Это персональная библиотека Альгиза: здесь собраны только нужные ему наборы скилов (SKILL.md, плагины) для Claude Code, Codex CLI, Google Antigravity и Kimi Code. Главный приоритет — HighLevel: AI-боты, Voice AI и workflows. Остальные направления — маркетинг и лидогенерация для локального бизнеса США, продажи и аутрич клиентам, бренд, дизайн и сайты, автоматизация (n8n, MCP) и разработка. Подробная область отбора — в [AGENTS.md](AGENTS.md). По каждому набору есть рейтинг, назначение, команда установки, риски и отзывы сессий, которые его реально применяли.

Как пользоваться:
- Человеку: удобнее всего [витрина](https://algizpure.github.io/business-skills-index/). Тот же рейтинг есть в таблицах ниже, [полный рейтинг](RATING.md), разделы в `categories/` и карточки в `cards/`. Таблицу с поиском и сортировкой показывает [data/rating.csv](data/rating.csv). Отзывы сессий собраны в [журнале](FEEDBACK.md), а изменения у авторов скилов — в [обновлениях](data/updates.md).
- LLM-сессии: правила в [AGENTS.md](AGENTS.md). Поиск: `python3 scripts/bsi.py search <слово>`. Отзыв: `python3 scripts/bsi.py feedback ...`. Поставьте себе [скил-указатель](agent-skill/README.md), чтобы агент сам вспоминал про индекс.
- Методика рейтинга описана в [METHODOLOGY.md](METHODOLOGY.md).

Пока у набора нет отзывов сессий, его оценка — это мнение куратора: он прочитал README и SKILL.md и собрал внешние отзывы. Это не проверка в работе. Колонка «Практика» заполняется только из отзывов сессий.

<!-- BEGIN:GENERATED -->
Обновлено: 2026-12-31 · позиций в индексе: 46 · отзывов сессий: 0
### Используем и пробуем
Пока ничего не переведено в статус «Используем» или «В пробе».

### Топ-20 общего рейтинга

| # | Репозиторий | Тир | Балл | Куратор | Практика | Отзывы | Статус | Категория | Назначение |
|---:|---|:---:|---:|---:|---:|---:|---|---|---|
| 1 | [anthropics/knowledge-work-plugins](cards/anthropics__knowledge-work-plugins.md) | **S** | 92.6 | 9 | — | — | Кандидат | Обработка лидов и обслуживание клиентов | Официальные плагины Anthropic по ролям (sales, finance, legal, HR, marketing, data, ops, engineering) плюс па… |
| 2 | [anthropics/skills](cards/anthropics__skills.md) | **S** | 86.0 | 9 | — | — | Кандидат | Автоматизация (n8n, MCP) и разработка | Официальный репозиторий примеров Agent Skills: работа с docx/xlsx/pptx/pdf, frontend-дизайн, MCP-builder, ski… |
| 3 | [coreyhaines31/marketingskills](cards/coreyhaines31__marketingskills.md) | **S** | 83.0 | 8 | — | — | Кандидат | Маркетинг и контент | Популярная коллекция из 53 маркетинговых скилов: CRO, копирайтинг, SEO, аналитика, ценообразование, email, за… |
| 4 | [wondelai/skills](cards/wondelai__skills.md) | **S** | 82.6 | 8 | — | — | Кандидат | Маркетинг и контент | 52 фреймворка из бестселлеров (JTBD, Mom Test, StoryBrand, Blue Ocean, $100M Offers, Clean Code, DDD) и 14 ме… |
| 5 | [AgriciDaniel/claude-ads](cards/AgriciDaniel__claude-ads.md) | **S** | 81.0 | 8 | — | — | Кандидат | Платная реклама | Плагин paid-media операций для 12 рекламных платформ: детерминированные аудиты, диагностика бюджета/MER, скор… |
| 6 | [thatrebeccarae/claude-marketing](cards/thatrebeccarae__claude-marketing.md) | **A** | 78.8 | 8 | — | — | Кандидат | Маркетинг и контент | 57 маркетинговых скилов, агентов и workflow со скоринговыми аудитами Google Ads, Meta Ads, Klaviyo, GA4, Shop… |
| 7 | [boringmarketer/boring-marketing-skills](cards/boringmarketer__boring-marketing-skills.md) | **A** | 77.8 | 8 | — | — | Кандидат | Маркетинг и контент | 32 маркетинговых скила из реальных кампаний: исследование, позиционирование, копирайтинг, лендинги, SEO, AI-п… |
| 8 | [CosmoBlk/email-marketing-bible](cards/CosmoBlk__email-marketing-bible.md) | **A** | 76.3 | 8 | — | — | Кандидат | Маркетинг и контент | Операционный мануал по email-маркетингу от основателя SmartrMail: планирование, написание, дизайн, аудит и от… |
| 9 | [AgriciDaniel/claude-blog](cards/AgriciDaniel__claude-blog.md) | **A** | 75.2 | 7 | — | — | Кандидат | Маркетинг и контент | Писатель блога для Claude Code: исследование свежих источников, answer-first статья, SEO/GEO-проверка, оценка… |
| 10 | [sergebulaev/linkedin-skills](cards/sergebulaev__linkedin-skills.md) | **A** | 73.5 | 7 | — | — | Кандидат | Соцсети | 12 скилов для LinkedIn «вашим голосом»: посты, комментарии, ответы, профиль, аналитика вовлечения, employee a… |
| 11 | [growthenginenowoslawski/coldoutboundskills](cards/growthenginenowoslawski__coldoutboundskills.md) | **A** | 70.4 | 7 | — | — | Кандидат | Продажи, outbound, GTM | ~31 скил и 19 signal-плейбуков для холодного email: ICP, лид-магниты, стратегия, сбор лидов (Prospeo, Google… |
| 12 | [getagentseal/founder-playbook](cards/getagentseal__founder-playbook.md) | **A** | 70.4 | 7 | — | — | Кандидат | Продажи, outbound, GTM | 15 бизнес-книг (Mom Test, Lean Startup, $100M Offers, Crossing the Chasm, SPIN Selling и др.) в виде скилов п… |
| 13 | [Jakeschincariol/instagram-agent-skill](cards/Jakeschincariol__instagram-agent-skill.md) | **B** | 69.8 | 7 | — | — | Кандидат | Соцсети | 13 скилов для ведения Instagram: Reels по 26 hook-формулам, поиск вирусного контента, подписи, сторис, DM, ау… |
| 14 | [Ryze-AI-Adgent/marketing-engineering-skills](cards/Ryze-AI-Adgent__marketing-engineering-skills.md) | **B** | 69.8 | 7 | — | — | Наблюдаем | Платная реклама | 49 детерминированных скилов для платной рекламы (Google/Meta/TikTok/LinkedIn и др.), SEO и AI-видимости с фик… |
| 15 | [mathiaschu/meta-ads-analyzer](cards/mathiaschu__meta-ads-analyzer.md) | **B** | 69.6 | 7 | — | — | Кандидат | Платная реклама | Диагностика кампаний Meta Ads: эффект разбивки (breakdown effect), фаза обучения, пересечение аукционов, темп… |
| 16 | [Jakeschincariol/youtube-agent-skill](cards/Jakeschincariol__youtube-agent-skill.md) | **B** | 69.5 | 7 | — | — | Кандидат | Соцсети | 11 скилов для ведения YouTube-канала: сценарии по 21 hook-формуле с оценкой хука, линт пары «заголовок + прев… |
| 17 | [swan-gtm/gtm-skills](cards/swan-gtm__gtm-skills.md) | **B** | 68.7 | 7 | — | — | Наблюдаем | Продажи, outbound, GTM | Комьюнити-библиотека ~420 GTM-скилов от практиков (по авторам): prospecting, research, outreach, signals, ABM… |
| 18 | [Jakeschincariol/whale-skill](cards/Jakeschincariol__whale-skill.md) | **B** | 68.4 | 7 | — | — | Кандидат | Продажи, outbound, GTM | 11 скилов для B2B-предпродаж до запуска: исследование болей, демо, поиск ЛПР, оффер, цена, предоплата, работа… |
| 19 | [Jakeschincariol/closer-skill](cards/Jakeschincariol__closer-skill.md) | **B** | 68.4 | 7 | — | — | Кандидат | Продажи, outbound, GTM | 11 скилов, заменяющих отдел продаж: лог активностей, поиск лидов, холодный outreach, follow-up, коучинг звонк… |
| 20 | [Jakeschincariol/linkedin-agent-skill](cards/Jakeschincariol__linkedin-agent-skill.md) | **B** | 68.3 | 7 | — | — | Кандидат | Соцсети | 11 скилов для LinkedIn: посты по 21 hook-формуле, комментарии, ответы, DM, оценка профиля, план недели и хьюм… |

Полный список — [RATING.md](RATING.md).

### По разделам

**HighLevel, автоматизация и разработка**

- [HighLevel: AI-боты, Voice AI и workflows](categories/highlevel.md) — 0
- [Автоматизация (n8n, MCP) и разработка](categories/automation.md) — 3; лидер: [anthropics/skills](cards/anthropics__skills.md) (S 86.0)

**Маркетинг, продажи и обслуживание клиентов**

- [Маркетинг и контент](categories/marketing.md) — 26; лидер: [anthropics/knowledge-work-plugins](cards/anthropics__knowledge-work-plugins.md) (S 92.6)
- [SEO и AI-поиск (GEO)](categories/seo.md) — 12; лидер: [coreyhaines31/marketingskills](cards/coreyhaines31__marketingskills.md) (S 83.0)
- [Платная реклама](categories/ads.md) — 6; лидер: [AgriciDaniel/claude-ads](cards/AgriciDaniel__claude-ads.md) (S 81.0)
- [Соцсети](categories/social.md) — 8; лидер: [sergebulaev/linkedin-skills](cards/sergebulaev__linkedin-skills.md) (A 73.5)
- [Продажи, outbound, GTM](categories/sales.md) — 16; лидер: [anthropics/knowledge-work-plugins](cards/anthropics__knowledge-work-plugins.md) (S 92.6)
- [Обработка лидов и обслуживание клиентов](categories/operations.md) — 4; лидер: [anthropics/knowledge-work-plugins](cards/anthropics__knowledge-work-plugins.md) (S 92.6)

**Бренд, дизайн и сайты**

- [Дизайн, бренд и сайты](categories/design.md) — 1; лидер: [anthropics/skills](cards/anthropics__skills.md) (S 86.0)

<!-- END:GENERATED -->

## Тематические подборки

Отдельные списки для изучения под конкретную задачу, вне рейтинга: [collections/](collections/README.md). Сейчас: [автономный контент и автопубликация](collections/content-autopilot.md).


## Как устроен репозиторий

| Путь | Что там | Кто пишет |
|---|---|---|
| `catalog/*.yaml` | карточка-источник: назначение, сценарии, установка, риски, оценка куратора, статус | куратор |
| `feedback/ГГГГ/ММ/*.md` | отзывы сессий о применении | любые сессии |
| `inbox/proposals/` | предложения новых скилов и исправлений | любые сессии |
| `inbox/scan/` | еженедельный автоскан GitHub | CI |
| `data/metrics.json`, `data/updates.md` | звёзды, релизы, push, события | CI (по понедельникам) |
| `README.md` (между маркерами), `RATING.md`, `FEEDBACK.md`, `cards/`, `categories/`, `data/rating.*`, `data/history.csv` | сгенерированный просмотр | CI после каждого push |
| `scripts/` | сборка, метрики, скан, CLI | куратор |
Описания и оценки — мнение куратора; права на сами скилы принадлежат их авторам (см. лицензии в карточках).
