# Библиотека бизнес-скилов для AI-агентов

Витрина с фильтрами и поиском: **[algizpure.github.io/business-skills-index](https://algizpure.github.io/business-skills-index/)**

Здесь собраны отобранные наборы скилов (SKILL.md, плагины) для Claude Code, Codex CLI, Google Antigravity, Kimi Code и других агентов. Все они про бизнес: анализ, ведение дел, рост и заработок. По каждому набору есть рейтинг, назначение, команда установки, риски и отзывы сессий, которые его реально применяли.

Как пользоваться:
- Человеку: удобнее всего [витрина](https://algizpure.github.io/business-skills-index/). Тот же рейтинг есть в таблицах ниже, [полный рейтинг](RATING.md), разделы в `categories/` и карточки в `cards/`. Таблицу с поиском и сортировкой показывает [data/rating.csv](data/rating.csv). Отзывы сессий собраны в [журнале](FEEDBACK.md), а изменения у авторов скилов — в [обновлениях](data/updates.md).
- LLM-сессии: правила в [AGENTS.md](AGENTS.md). Поиск: `python3 scripts/bsi.py search <слово>`. Отзыв: `python3 scripts/bsi.py feedback ...`. Поставьте себе [скил-указатель](agent-skill/README.md), чтобы агент сам вспоминал про индекс.
- Методика рейтинга описана в [METHODOLOGY.md](METHODOLOGY.md).

Пока у набора нет отзывов сессий, его оценка — это мнение куратора: он прочитал README и SKILL.md и собрал внешние отзывы. Это не проверка в работе. Колонка «Практика» заполняется только из отзывов сессий.

<!-- BEGIN:GENERATED -->
Обновлено: 2026-12-12 · позиций в индексе: 74 · отзывов сессий: 0
### Используем и пробуем
Пока ничего не переведено в статус «Используем» или «В пробе».

### Топ-20 общего рейтинга

| # | Репозиторий | Тир | Балл | Куратор | Практика | Отзывы | Статус | Категория | Назначение |
|---:|---|:---:|---:|---:|---:|---:|---|---|---|
| 1 | [coreyhaines31/marketingskills](cards/coreyhaines31__marketingskills.md) | **S** | 93.0 | 9 | — | — | Кандидат | Маркетинг и контент | Популярная коллекция из 53 маркетинговых скилов: CRO, копирайтинг, SEO, аналитика, ценообразование, email, за… |
| 2 | [anthropics/financial-services](cards/anthropics__financial-services.md) | **S** | 92.8 | 9 | — | — | Кандидат | Финансы, учёт, налоги | Официальные референсные агенты, скилы и коннекторы Anthropic для инвестбанкинга, equity research, PE и wealth… |
| 3 | [anthropics/knowledge-work-plugins](cards/anthropics__knowledge-work-plugins.md) | **S** | 92.6 | 9 | — | — | Кандидат | Операции и управление | Официальные плагины Anthropic по ролям (sales, finance, legal, HR, marketing, data, ops, engineering) плюс па… |
| 4 | [anthropics/skills](cards/anthropics__skills.md) | **S** | 89.0 | 9 | — | — | Кандидат | Документы и коммуникации | Официальный репозиторий примеров Agent Skills: работа с docx/xlsx/pptx/pdf, frontend-дизайн, MCP-builder, ski… |
| 5 | [tradermonty/claude-trading-skills](cards/tradermonty__claude-trading-skills.md) | **S** | 83.8 | 8 | — | — | Кандидат | Инвестиции и анализ компаний | ~80 скилов (с дублями в плагинах) для частного инвестора и свинг-трейдера: анализ рынка, ширина рынка, скрине… |
| 6 | [deanpeters/Product-Manager-Skills](cards/deanpeters__Product-Manager-Skills.md) | **S** | 83.5 | 9 | — | — | Кандидат | Продукт и исследования | Фреймворк из ~100+ PM-скилов (с дублированием в плагинах) по жизненному циклу продукта: стратегия, discovery,… |
| 7 | [alirezarezvani/claude-skills](cards/alirezarezvani__claude-skills.md) | **S** | 82.3 | 8 | — | — | Кандидат | Сборники и каталоги | Крупнейшая сборка (~435 уникальных скилов, дубли под .gemini/.codex) для инженерии, продукта, маркетинга, ком… |
| 8 | [wondelai/skills](cards/wondelai__skills.md) | **S** | 82.2 | 8 | — | — | Кандидат | Стратегия и консалтинг | 52 фреймворка из бестселлеров (JTBD, Mom Test, StoryBrand, Blue Ocean, $100M Offers, Clean Code, DDD) и 14 ме… |
| 9 | [AgriciDaniel/claude-ads](cards/AgriciDaniel__claude-ads.md) | **S** | 81.0 | 8 | — | — | Кандидат | Платная реклама | Плагин paid-media операций для 12 рекламных платформ: детерминированные аудиты, диагностика бюджета/MER, скор… |
| 10 | [boringmarketer/boring-marketing-skills](cards/boringmarketer__boring-marketing-skills.md) | **S** | 80.6 | 8 | — | — | Кандидат | Маркетинг и контент | 32 маркетинговых скила из реальных кампаний: исследование, позиционирование, копирайтинг, лендинги, SEO, AI-п… |
| 11 | [emotixco/claude-skills-founder](cards/emotixco__claude-skills-founder.md) | **S** | 80.6 | 8 | — | — | Кандидат | Проверка идей и стартап | 14 скилов для основателя: валидация идеи, бриф продукта, конкурентная матрица, персоны, ценообразование, питч… |
| 12 | [CosmoBlk/email-marketing-bible](cards/CosmoBlk__email-marketing-bible.md) | **A** | 79.3 | 8 | — | — | Кандидат | Маркетинг и контент | Операционный мануал по email-маркетингу от основателя SmartrMail: планирование, написание, дизайн, аудит и от… |
| 13 | [AIDevGTM/gtm-cofounder](cards/AIDevGTM__gtm-cofounder.md) | **A** | 79.1 | 8 | — | — | Кандидат | Продажи, outbound, GTM | 20 последовательных GTM-скилов для devtools и AI-продуктов: ICP, позиционирование, value prop, первая сотня п… |
| 14 | [JoelLewis/finance_skills](cards/JoelLewis__finance_skills.md) | **A** | 78.9 | 8 | — | — | Кандидат | Финансы, учёт, налоги | 91 скил в 7 плагинах для финансовых услуг (США): математика доходности, управление активами, комплаенс (AML,… |
| 15 | [VoltAgent/awesome-agent-skills](cards/VoltAgent__awesome-agent-skills.md) | **A** | 78.6 | 7 | — | — | Кандидат | Сборники и каталоги | Курируемый awesome-список из 1000+ скилов от официальных команд разработчиков и сообщества с таблицей путей у… |
| 16 | [thatrebeccarae/claude-marketing](cards/thatrebeccarae__claude-marketing.md) | **A** | 78.6 | 8 | — | — | Кандидат | Маркетинг и контент | 57 маркетинговых скилов, агентов и workflow со скоринговыми аудитами Google Ads, Meta Ads, Klaviyo, GA4, Shop… |
| 17 | [ahacker-1/cre-agent-skills](cards/ahacker-1__cre-agent-skills.md) | **A** | 78.0 | 8 | — | — | Кандидат | Недвижимость | 14 пакетов (~90 саб-скилов) для коммерческой недвижимости: андеррайтинг, due diligence, финансирование, броке… |
| 18 | [openaccountants/openaccountants](cards/openaccountants__openaccountants.md) | **A** | 76.7 | 8 | — | — | Кандидат | Финансы, учёт, налоги | Более 2000 налоговых скилов по 190+ странам и штатам, каждая цифра со ссылкой на закон; часть одобрена лиценз… |
| 19 | [smixs/humanizer-ru](cards/smixs__humanizer-ru.md) | **A** | 75.6 | 8 | — | — | Кандидат | Документы и коммуникации | Редактор русского текста, убирающий 38 паттернов AI-генерации (канцелярит, штампы, длинные тире) с детерминир… |
| 20 | [anildash/better-documents](cards/anildash__better-documents.md) | **A** | 75.2 | 8 | — | — | Кандидат | Документы и коммуникации | Скил Анила Дэша, применяющий принципы деловой коммуникации к генерации и ревью документов, презентаций и писе… |

Полный список — [RATING.md](RATING.md).

### По разделам

**Анализ бизнеса**

- [Стратегия и консалтинг](categories/strategy.md) — 12; лидер: [deanpeters/Product-Manager-Skills](cards/deanpeters__Product-Manager-Skills.md) (S 83.5)
- [Проверка идей и стартап](categories/validation.md) — 10; лидер: [emotixco/claude-skills-founder](cards/emotixco__claude-skills-founder.md) (S 80.6)
- [Продукт и исследования](categories/product.md) — 3; лидер: [deanpeters/Product-Manager-Skills](cards/deanpeters__Product-Manager-Skills.md) (S 83.5)
- [Инвестиции и анализ компаний](categories/investing.md) — 3; лидер: [anthropics/financial-services](cards/anthropics__financial-services.md) (S 92.8)

**Ведение бизнеса**

- [Операции и управление](categories/operations.md) — 8; лидер: [anthropics/knowledge-work-plugins](cards/anthropics__knowledge-work-plugins.md) (S 92.6)
- [Финансы, учёт, налоги](categories/finance.md) — 6; лидер: [anthropics/financial-services](cards/anthropics__financial-services.md) (S 92.8)
- [Право и комплаенс](categories/legal.md) — 4; лидер: [anthropics/knowledge-work-plugins](cards/anthropics__knowledge-work-plugins.md) (S 92.6)
- [Документы и коммуникации](categories/documents.md) — 4; лидер: [anthropics/skills](cards/anthropics__skills.md) (S 89.0)

**Рост и заработок**

- [Маркетинг и контент](categories/marketing.md) — 21; лидер: [coreyhaines31/marketingskills](cards/coreyhaines31__marketingskills.md) (S 93.0)
- [SEO и AI-поиск (GEO)](categories/seo.md) — 8; лидер: [coreyhaines31/marketingskills](cards/coreyhaines31__marketingskills.md) (S 93.0)
- [Платная реклама](categories/ads.md) — 3; лидер: [AgriciDaniel/claude-ads](cards/AgriciDaniel__claude-ads.md) (S 81.0)
- [Соцсети](categories/social.md) — 3; лидер: [Jakeschincariol/instagram-agent-skill](cards/Jakeschincariol__instagram-agent-skill.md) (A 74.1)
- [Продажи, outbound, GTM](categories/sales.md) — 16; лидер: [anthropics/knowledge-work-plugins](cards/anthropics__knowledge-work-plugins.md) (S 92.6)
- [E-commerce и маркетплейсы](categories/ecommerce.md) — 3; лидер: [appeeky/aso-skills](cards/appeeky__aso-skills.md) (A 71.8)
- [Заработок и запуск продукта](categories/monetization.md) — 4; лидер: [iamzifei/show-me-the-money](cards/iamzifei__show-me-the-money.md) (B 69.8)

**Прочее**

- [Недвижимость](categories/realestate.md) — 2; лидер: [ahacker-1/cre-agent-skills](cards/ahacker-1__cre-agent-skills.md) (A 78.0)
- [Сборники и каталоги](categories/collections.md) — 10; лидер: [anthropics/skills](cards/anthropics__skills.md) (S 89.0)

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
