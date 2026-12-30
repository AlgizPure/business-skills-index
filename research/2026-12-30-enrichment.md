# Обогащение индекса бизнес-скилов: исследование от 2026-12-30

Этот файл — полный отчёт для куратора. В PR от 2026-12-30 новые скилы и правки оформлены по правилам репозитория: `catalog/*.yaml`, `data/taxonomy.yaml`, `collections/` и сгенерированные файлы не менялись.

Что сделано при переносе в PR:
- 32 предложения `type: new` в `inbox/proposals/2026-12-30--owner__repo.md`.
- Предложения `type: fix`: новая категория «Дизайн, бренд и сайты» и `frontend-design` у anthropics/skills; список плагинов anthropics/knowledge-work-plugins; пара humanizer-ru ↔ humanizer; семья sergebulaev; пробел видео/skills.sh/проба у категории маркетинга (якорь coreyhaines31/marketingskills).
- Повторная проверка ссылок 2026-12-30: все 32 GitHub-репозитория открываются; выборочно открываются skills.sh, seoskill.dev, cookiy.ai, docs.stripe.com/agents, impeccable.style и несколько постов X (HTTP 200). Страница Metatext открылась через выборку содержимого; curl к metatext.io вернул 403. Скилы не запускались.

Оговорки, которые куратору нельзя пропускать:
- remotion-dev/skills: лицензия GitHub не указана.
- gitroomhq/postiz-agent и cofoundy/brand-skills: лицензия NOASSERTION.
- cookiy-ai/user-research-skill и iannuttall/seo: зависят от сервисов вендоров, возможна оплата.
- stripe/ai: скил stripe-pay двигает деньги, действия только с подтверждением владельца.
- hardikpandya/stop-slop: последний push 2026-03-17.
- Расчётные места и баллы ниже — ориентир; итог считает `scripts/build.py` после решения куратора.

## Исходный текст исследования

Материал для куратора и для PR. По правилам [AGENTS.md](https://github.com/AlgizPure/business-skills-index/blob/main/AGENTS.md) сессия не меняет `catalog/*.yaml`, оценки и сгенерированные файлы. Поэтому новые позиции оформлены как предложения в `inbox/proposals/` (раздел 6), а правки описаний и категорий — как предложения с `type: fix` или как заметки куратору.

Как собрано:
- Прочитаны через GitHub API: README, AGENTS.md, METHODOLOGY.md, RATING.md, data/rating.csv, data/taxonomy.yaml, карточка coreyhaines31/marketingskills, collections/, inbox/scan/ за 2026-12-11…28, шаблон предложения. Репозиторий не клонировался.
- GitHub: поиск репозиториев по темам (маркетинг, продажи, финансы, право, поддержка, дизайн, SEO, аналитика, n8n), метаданные каждого кандидата (звёзды, лицензия, последний push) на 2026-12-30, README кандидатов.
- X: поиск постов и ответов про лучшие скилы для Claude Code и Codex (маркетинг, продажи, бизнес, дизайн), разбор тредов «favorite Claude skills». Ссылки t.co из постов раскрыты до GitHub.
- Веб: skills.sh (счётчики установок), подборки Metatext, Growth Method, SkillzBench.

Все звёзды, лицензии и даты push ниже взяты из GitHub API 2026-12-30. Ни один скил не запускался: оценки куратора ниже — предложение, а не проверка в работе.

---

## 1. Что сейчас в индексе и чего не хватает

**Сейчас:** 94 позиции, обновлено 2026-12-28, отзывов сессий 0, ни одна позиция не в статусе «Используем» или «В пробе». 17 категорий в 4 группах (Анализ бизнеса, Ведение бизнеса, Рост и заработок, Прочее).

Сильные стороны: хорошо покрыты маркетинг (13 позиций в основной категории, 32 с учётом дополнительных), продажи/GTM (14 / 19), проверка идей (10 / 13), SEO/GEO (5 / 12). В топе официальные наборы Anthropic (knowledge-work-plugins, financial-services, skills) и coreyhaines31/marketingskills.

**Пробелы:**

1. **Дизайн сайтов, бренд и айдентика.** Отдельной категории нет. Самые популярные скилы экосистемы — дизайнерские: nextlevelbuilder/ui-ux-pro-max-skill (★176 367), Leonxlnx/taste-skill (★135 309), pbakaus/impeccable (★133 643), Nutlope/hallmark (★73 770). В индексе дизайн встречается только внутри anthropics/skills (frontend-design). Для задачи «суперсовременный сайт уровня наград» это главный пробел.
2. **Исследование рынка и аудитории по соцсетям в реальном времени.** Есть ScrapeCreators/social-media-research-skills, но нет mvanhorn/last30days-skill (★88 954), который ищет по Reddit, X, YouTube, TikTok, HN и другим источникам за последние 30 дней.
3. **Редактура английского текста.** Есть русский humanizer (smixs/humanizer-ru), но нет английских blader/humanizer (★85 982) и hardikpandya/stop-slop (★19 895), хотя тексты для рынка США пишутся по-английски.
4. **Автоматизация процессов.** Нет скилов для n8n и других оркестраторов, хотя подборка collections/content-autopilot.md опирается на n8n. Кандидат: czlonkowski/n8n-skills (★6 878).
5. **Видео и motion для маркетинга.** Нет скилов для промо-роликов и видеомонтажа: heygen-com/hyperframes (★116 801), remotion-dev/skills (★10 629), latent-spaces/brag (★25 274), Vincentwei1021/video-shotcraft (★29 963).
6. **Платежи и монетизация продукта.** В категории «Заработок и запуск продукта» 4 позиции, но нет официальных скилов Stripe (stripe/ai), хотя проекты близки к запуску и приёму оплат.
7. **Аналитика данных.** Нет скилов, которые проверяют данные и объясняют изменения метрик (nimrodfisher/data-analytics-skills).
8. **Продукт и исследования.** В основной категории всего 2 позиции, при этом phuryn/pm-skills (★29 124) в индексе отсутствует.
9. **Соцсети по площадкам.** sergebulaev/linkedin-skills в индексе есть (№21), а родственные наборы того же автора для Instagram, X, TikTok, Facebook, Threads, YouTube — нет, хотя часть из них уже упомянута в collections/content-autopilot.md.
10. **Публикация в соцсети.** Postiz (postiz-agent, postiz-content-skills) описан в подборке, но не заведён в каталог.

Замечание по сканам: в inbox/scan/ много кандидатов без отметки [x], среди них сильные (например, sergebulaev/instagram-skills, rampstackco/claude-skills, ThomasMoreAI/legal-skills-open). Стоит пройти их повторно вместе с этим списком.

---

## 2. Рекомендуемые новые позиции (32)

Оценка «Куратор (предл.)» — предлагаемая оценка 6–8/10 по README. «Оценка (расч.)» посчитана по формуле из METHODOLOGY.md при отсутствии отзывов (практика = оценка куратора), по звёздам и push на 2026-12-30, с штрафом −4 за отсутствующую или неясную лицензию. «Место (расч.)» — куда позиция встала бы в текущем рейтинге из 94. Это ориентир, итог считает `scripts/build.py`.

Совместимость: если автор не заявляет агента, указано «by-standard» (формат SKILL.md открытый, не проверено).

### Сводная таблица

| # | Репозиторий | ★ | Лицензия | Push | Категория (предл.) | Куратор (предл.) | Оценка (расч.) | Место (расч.) |
|---:|---|---:|---|---|---|---:|---:|---:|
| 1 | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 88 954 | MIT | 2026-12-30 | Проверка идей и стартап (+продажи, маркетинг) | 8 | 86.0 | ≈4 |
| 2 | [blader/humanizer](https://github.com/blader/humanizer) | 85 982 | MIT | 2026-12-30 | Документы и коммуникации (+маркетинг) | 8 | 86.0 | ≈4 |
| 3 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 133 643 | Apache-2.0 | 2026-12-29 | Дизайн и бренд (новая) | 8 | 86.0 | ≈4 |
| 4 | [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 29 124 | MIT | 2026-11-08 | Продукт и исследования | 8 | 82.3 | ≈8 |
| 5 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 176 367 | MIT | 2026-12-29 | Дизайн и бренд (новая) | 7 | 79.0 | ≈12 |
| 6 | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 135 309 | MIT | 2026-12-28 | Дизайн и бренд (новая) | 7 | 79.0 | ≈12 |
| 7 | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 69 365 | MIT | 2026-12-28 | Дизайн и бренд (новая) | 7 | 79.0 | ≈12 |
| 8 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 116 801 | Apache-2.0 | 2026-12-30 | Маркетинг и контент (видео) | 7 | 79.0 | ≈12 |
| 9 | [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | 10 371 | MIT | 2026-12-07 | Дизайн и бренд (новая) | 7 | 76.8 | ≈17 |
| 10 | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | 6 878 | MIT | 2026-12-08 | Операции и управление | 7 | 76.3 | ≈19 |
| 11 | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | 73 770 | MIT | 2026-11-11 | Дизайн и бренд (новая) | 7 | 76.0 | ≈20 |
| 12 | [nowork-studio/notfair-plugin](https://github.com/nowork-studio/notfair-plugin) | 4 462 | MIT | 2026-12-29 | Платная реклама (+SEO) | 7 | 75.7 | ≈20 |
| 13 | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3 336 | Apache-2.0 | 2026-12-30 | Маркетинг и контент | 7 | 75.2 | ≈20 |
| 14 | [everyinfra/seo-skills](https://github.com/everyinfra/seo-skills) | 2 597 | Apache-2.0 | 2026-12-30 | SEO и AI-поиск (GEO) | 7 | 74.9 | ≈21 |
| 15 | [stripe/ai](https://github.com/stripe/ai) | 2 179 | MIT | 2026-12-24 | Заработок и запуск продукта | 7 | 74.7 | ≈21 |
| 16 | [remotion-dev/skills](https://github.com/remotion-dev/skills) | 10 629 | не указана | 2026-12-28 | Маркетинг и контент (видео) | 7 | 72.9 | ≈25 |
| 17 | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills) | 608 | MIT | 2026-12-13 | Операции и управление (аналитика) | 7 | 72.9 | ≈25 |
| 18 | [garrytan/gstack](https://github.com/garrytan/gstack) | 146 516 | MIT | 2026-12-30 | Проверка идей и стартап | 6 | 72.0 | ≈25 |
| 19 | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 29 963 | Apache-2.0 | 2026-12-29 | Маркетинг и контент (видео) | 6 | 71.3 | ≈27 |
| 20 | [latent-spaces/brag](https://github.com/latent-spaces/brag) | 25 274 | MIT | 2026-12-21 | Заработок и запуск продукта | 6 | 71.1 | ≈27 |
| 21 | [rampstackco/claude-skills](https://github.com/rampstackco/claude-skills) | 1 232 | MIT | 2026-11-16 | Дизайн и бренд (новая) (+маркетинг) | 7 | 70.9 | ≈28 |
| 22 | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 19 181 | Apache-2.0 | 2026-12-22 | Дизайн и бренд (новая) | 6 | 70.7 | ≈28 |
| 23 | [sergebulaev/instagram-skills](https://github.com/sergebulaev/instagram-skills) | 1 116 | MIT | 2026-12-30 | Соцсети | 6 | 66.7 | ≈43 |
| 24 | [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) | 19 895 | MIT | 2026-03-17 | Документы и коммуникации | 7 | 66.5 | ≈43 |
| 25 | [blacktwist/social-media-skills](https://github.com/blacktwist/social-media-skills) | 733 | MIT | 2026-12-24 | Соцсети | 6 | 66.1 | ≈46 |
| 26 | [sergebulaev/x-skills](https://github.com/sergebulaev/x-skills) | 253 | MIT | 2026-12-30 | Соцсети | 6 | 64.7 | ≈51 |
| 27 | [cookiy-ai/user-research-skill](https://github.com/cookiy-ai/user-research-skill) | 1 523 | MIT | 2026-12-29 | Продукт и исследования | 6 | 64.2 | ≈51 |
| 28 | [dominikmartn/hue](https://github.com/dominikmartn/hue) | 1 000 | MIT | 2026-11-10 | Дизайн и бренд (новая) | 6 | 63.6 | ≈55 |
| 29 | [iannuttall/seo](https://github.com/iannuttall/seo) | 705 | Apache-2.0 | 2026-12-30 | SEO и AI-поиск (GEO) | 6 | 63.1 | ≈59 |
| 30 | [social-media-skills/skills](https://github.com/social-media-skills/skills) | 734 | MIT | 2026-10-15 | Соцсети | 6 | 63.1 | ≈59 |
| 31 | [gitroomhq/postiz-agent](https://github.com/gitroomhq/postiz-agent) | 634 | NOASSERTION | 2026-12-29 | Соцсети | 6 | 61.9 | ≈61 |
| 32 | [cofoundy/brand-skills](https://github.com/cofoundy/brand-skills) | 132 | NOASSERTION | 2026-12-27 | Дизайн и бренд (новая) | 6 | 59.8 | ≈67 |

### Подробно по каждой позиции

#### 1. mvanhorn/last30days-skill
- **Что делает:** исследует любую тему за последние 30 дней по Reddit, X, YouTube, TikTok, HN, Polymarket, GitHub и другим источникам; ранжирует по вовлечённости. Без настройки работают Reddit, HN, Polymarket и GitHub; X, YouTube и TikTok открываются через мастер настройки.
- **Агенты:** Claude Code (маркетплейс плагинов), Codex, Cursor, Copilot, Gemini CLI и другие хосты Agent Skills через `npx skills add mvanhorn/last30days-skill -g`.
- **Зачем бизнесу:** исследование аудитории и конкурентов, подготовка к звонку с клиентом, поиск болей и тем для контента, проверка спроса.
- **Доказательства:** ★88 954; упомянут пользователем в посте о запуске рекламы через marketingskills ([X, @frontrunjohn](https://x.com/frontrunjohn/status/2133362926920900811)).
- **Риски:** часть источников требует ключей или входа в аккаунт; проверять условия использования площадок.
- **Категория:** validation, также sales и marketing.

#### 2. blader/humanizer
- **Что делает:** переписывает англоязычный текст, который звучит как сгенерированный ИИ, чтобы он читался как написанный человеком.
- **Агенты:** Claude Code, Codex, Cursor, Claude Desktop; `npx skills add blader/humanizer`.
- **Зачем бизнесу:** финальная редактура лендингов, писем, постов и холодных сообщений для рынка США.
- **Доказательства:** ★85 981; в подборке «10 free GitHub skills that help your website sell» стоит первым ([X, @danielkbuilds](https://x.com/danielkbuilds/status/2135407246972522825)).
- **Риски:** в README есть спонсорский баннер (cfo.ai).
- **Категория:** documents, также marketing. Пара к smixs/humanizer-ru.

#### 3. pbakaus/impeccable
- **Что делает:** «словарь дизайна» для агента: команды polish, bolder, critique, audit; убирает типовой «AI-вид» и проверяет результат.
- **Агенты:** Claude Code, Codex CLI, Gemini CLI, OpenCode, Google Antigravity, Grok Build и другие (`npx impeccable install`).
- **Зачем бизнесу:** довести сайт или лендинг до уровня студии, провести аудит существующего сайта.
- **Доказательства:** ★133 643; в списках любимых скилов на X ([@theCaspiansea](https://x.com/theCaspiansea/status/2134280118977667456), [@ParamSiddh, 171 лайк](https://x.com/ParamSiddh/status/2136351897665896716)).
- **Категория:** новая «Дизайн, бренд и сайты».

#### 4. phuryn/pm-skills
- **Что делает:** 72 PM-скила и 42 связанных workflow в 9 плагинах: discovery, стратегия, PRD, запуск, рост, метрики.
- **Агенты:** Claude Code и Cowork; скилы совместимы с другими ассистентами.
- **Зачем бизнесу:** решения по продукту, план запуска, north-star метрики.
- **Доказательства:** ★29 124; скил marketing-ideas из этого набора есть в подборке Metatext ([Metatext](https://metatext.io/tools/skills/for/marketing)).
- **Категория:** product. Пересекается с deanpeters/Product-Manager-Skills — сравнить при разборе.

#### 5. nextlevelbuilder/ui-ux-pro-max-skill
- **Что делает:** дизайн-интеллект для UI/UX на разных платформах; v2 генерирует дизайн-систему под проект (паттерн, стиль, палитра).
- **Агенты:** Claude Code и другие; установка через `npm i -g ui-ux-pro-max-cli`, затем `uipro init --ai claude` (по посту [X, @louis_raille](https://x.com/louis_raille/status/2135728080933068857)).
- **Зачем бизнесу:** быстрый профессиональный дизайн сайтов и приложений.
- **Доказательства:** ★176 367, самый популярный кандидат; в списке из 20 репозиториев ([X, @maestrooth, 413 лайков](https://x.com/maestrooth/status/2136198120895586556)) и в списке «20 GitHub repos» ([X, @r0ktech](https://x.com/r0ktech/status/2131562183175647300)).
- **Категория:** новая «Дизайн, бренд и сайты».

#### 6. Leonxlnx/taste-skill
- **Что делает:** даёт агенту «вкус»: арт-дирекшн, референсные изображения, проверка в браузере вместо типовых AI-страниц; отдельный скил taste-copywriting.
- **Агенты:** `npx skills add Leonxlnx/taste-skill --skill design-taste-frontend`; by-standard для остальных.
- **Зачем бизнесу:** сайты, портфолио и дашборды без шаблонного вида.
- **Доказательства:** ★135 309; design-taste-frontend на 47-м месте общего рейтинга skills.sh ([skills.sh](https://www.skills.sh/)).
- **Риски:** в README блок спонсоров.
- **Категория:** новая «Дизайн, бренд и сайты».

#### 7. emilkowalski/skills
- **Что делает:** скилы для дизайнеров и инженеров: решения по анимации и дизайну интерфейсов, на опыте автора (Vercel, Linear).
- **Агенты:** `npx skills@latest add emilkowalski/skills` или плагин Claude Code.
- **Зачем бизнесу:** полировка анимаций и микровзаимодействий на сайте.
- **Доказательства:** ★69 365.
- **Категория:** новая «Дизайн, бренд и сайты».

#### 8. heygen-com/hyperframes
- **Что делает:** открытый AI-видеоредактор: видео из HTML/CSS/JS, монтаж своего материала, пересоздание понравившегося ролика; детерминированный рендер MP4.
- **Агенты:** Claude Code, Codex, Cursor через скилы.
- **Зачем бизнесу:** промо-ролики, рекламные креативы, видео для соцсетей.
- **Доказательства:** ★116 801; hyperframes-cli и hyperframes на 3–4 местах общего рейтинга skills.sh по установкам ([skills.sh](https://www.skills.sh/)); в списке любимых скилов ([X, @theCaspiansea](https://x.com/theCaspiansea/status/2134280118977667456)).
- **Категория:** marketing (видео).

#### 9. kaankiziltug/logo-design-skill
- **Что делает:** процесс разработки логотипа от брифа до SVG и гайдлайнов; библиотека 1 400+ реальных SVG-логотипов для изучения и проверки на сходство.
- **Агенты:** Claude, Gemini CLI, Codex CLI, Cursor, GitHub Copilot.
- **Зачем бизнесу:** айдентика нового бренда или агентства без дизайнера на первом этапе.
- **Доказательства:** ★10 371.
- **Категория:** новая «Дизайн, бренд и сайты».

#### 10. czlonkowski/n8n-skills
- **Что делает:** 14 скилов плюс роутер и hooks, которые учат агента строить рабочие процессы n8n через MCP-сервер n8n-mcp и разворачивать self-hosted n8n.
- **Агенты:** Claude Code (заявлено); by-standard для остальных.
- **Зачем бизнесу:** автоматизации: лиды, CRM, публикации, отчёты.
- **Доказательства:** ★6 878; в списке «20 GitHub repos that make Claude 10x» ([X, @r0ktech](https://x.com/r0ktech/status/2131562183175647300)).
- **Риски:** нужен n8n-mcp; в README реклама услуг автора (AiAdvisors).
- **Категория:** operations.

#### 11. Nutlope/hallmark
- **Что делает:** дизайн-скил «против AI-вида»: 50 тем, проверка страницы в браузере на признаки машинной вёрстки, отдельный ревьюер.
- **Агенты:** Claude Code, Codex, Cursor, OpenCode. Автор — Together AI.
- **Зачем бизнесу:** контроль качества лендингов перед публикацией.
- **Доказательства:** ★73 770; в списке любимых скилов ([X, @theCaspiansea](https://x.com/theCaspiansea/status/2134280118977667456)).
- **Категория:** новая «Дизайн, бренд и сайты».

#### 12. nowork-studio/notfair-plugin
- **Что делает:** скилы SEO, GEO и рекламы: аудит сайта, падение трафика, GA4 и Search Console, поиск слитого бюджета в Google, Microsoft, Meta, X, LinkedIn, Reddit, TikTok и ChatGPT Ads; Google Business Profile, WordPress, GoHighLevel.
- **Агенты:** Claude Code, Codex, Hermes и другие.
- **Зачем бизнесу:** аудит рекламы и SEO в одном наборе.
- **Доказательства:** ★4 462; скилы google-ads-audit, google-ads-copy, google-ads-landing в подборке Metatext ([Metatext](https://metatext.io/tools/skills/for/marketing)).
- **Риски:** часть функций через NotFair MCP (OAuth).
- **Категория:** ads, также seo.

#### 13. aaron-he-zhu/aaron-marketing-skills
- **Что делает:** 120 маркетинговых скилов по 7 направлениям (narrative, SEO/GEO, social и др.), как плагин, переносимые скилы или команда из 8 ботов; у каждого направления свой бенчмарк и проверка.
- **Агенты:** 70+ хостов; есть вариант «8-bot AI Staff» для Grok Bot.
- **Зачем бизнесу:** единый маркетинговый отдел для агентов.
- **Доказательства:** ★3 336; в списке «20 GitHub repos» как «email marketing skills» ([X, @r0ktech](https://x.com/r0ktech/status/2131562183175647300)).
- **Категория:** marketing.

#### 14. everyinfra/seo-skills
- **Что делает:** SEO/GEO: 18 языковых рынков, 56 скриптов на стандартной библиотеке, 672 теста, мониторинг изменений с оповещениями, CI-проверки SEO.
- **Агенты:** Claude Code, Codex и другие хосты.
- **Зачем бизнесу:** регулярный SEO-мониторинг, а не разовый аудит.
- **Доказательства:** ★2 597.
- **Риски:** установщик через `curl | bash`; живые данные — через опциональный платный API EveryInfra.
- **Категория:** seo.

#### 15. stripe/ai
- **Что делает:** официальные скилы Stripe: stripe-best-practices, stripe-implementation-planner, stripe-pay, Connect, Apps и др.; плюс Stripe MCP.
- **Агенты:** плагины для Claude Code, Codex, Cursor, Grok Build, Antigravity, Gemini; `npx skills add https://docs.stripe.com`.
- **Зачем бизнесу:** правильно спланировать и подключить приём оплат при запуске продукта.
- **Доказательства:** ★2 179, официальный источник.
- **Риски:** stripe-pay умеет переводить деньги между бизнесами в Stripe — действия с деньгами только с подтверждением владельца.
- **Категория:** monetization.

#### 16. remotion-dev/skills
- **Что делает:** официальные скилы Remotion: видео как код, пакетный рендер, дизайн-системы анимированных ассетов.
- **Агенты:** Claude Code, Codex, Grok Build, Kimi Code, OpenCode.
- **Зачем бизнесу:** серийное производство роликов и анимированных креативов.
- **Доказательства:** ★10 629; remotion-best-practices на 17-м месте skills.sh ([skills.sh](https://www.skills.sh/)).
- **Риски:** лицензия репозитория не определена GitHub — проверить перед использованием; у Remotion своя лицензия для компаний.
- **Категория:** marketing (видео).

#### 17. nimrodfisher/data-analytics-skills
- **Что делает:** 26 скилов аналитики: проверка данных, объяснение изменений метрик, поиск SQL, который выполняется, но считает неверно, ревьюер результата.
- **Агенты:** Claude Code (плагин), Codex.
- **Зачем бизнесу:** достоверные отчёты по продажам, воронке и рекламе.
- **Доказательства:** ★608.
- **Категория:** operations.

#### 18. garrytan/gstack
- **Что делает:** набор команд для агента; для бизнеса интересен `/office-hours`: задаёт вопросы об идее по одному, предлагает варианты и пишет дизайн-документ, код не пишет. Остальное — ревью, QA, PR.
- **Агенты:** Claude Code, Codex CLI и другие.
- **Зачем бизнесу:** проверка идеи «как партнёр YC» до разработки.
- **Доказательства:** ★146 516; пост о /office-hours ([X, @spectnfa](https://x.com/spectnfa/status/2134200971181863225)).
- **Примечание:** в основном инженерный набор, поэтому предложена оценка 6.
- **Категория:** validation.

#### 19. Vincentwei1021/video-shotcraft
- **Что делает:** промо-ролики продукта на Remotion: снимает реальные страницы продукта, собирает раскадровку из библиотеки кадров, монтирует под бит, добавляет звук.
- **Агенты:** Claude Code и Codex.
- **Зачем бизнесу:** демо-видео продукта для сайта и рекламы.
- **Доказательства:** ★29 963.
- **Категория:** marketing (видео).

#### 20. latent-spaces/brag
- **Что делает:** одной командой делает короткий ролик о запуске проекта: музыка, motion, текст для публикации. Работает на HyperFrames.
- **Агенты:** by-standard.
- **Зачем бизнесу:** анонс запуска продукта в соцсетях.
- **Доказательства:** ★25 274.
- **Категория:** monetization.

#### 21. rampstackco/claude-skills
- **Что делает:** 110 скилов на весь жизненный цикл бренда и сайта: бренд, дизайн, контент, SEO, разработка, ops, рост, исследования; SEO-аудит через Ahrefs MCP.
- **Агенты:** Claude Code (маркетплейс плагинов).
- **Зачем бизнесу:** сквозной процесс «бренд → сайт → запуск → рост».
- **Доказательства:** ★1 232; был в скане 2026-12-11 без отметки.
- **Категория:** новая «Дизайн, бренд и сайты», также marketing.

#### 22. google-labs-code/stitch-skills
- **Что делает:** скилы для Google Stitch (генерация дизайна интерфейсов).
- **Агенты:** Antigravity, Claude Code, Codex, Cursor, Copilot, OpenCode.
- **Зачем бизнесу:** быстрые дизайн-макеты экранов.
- **Доказательства:** ★19 181.
- **Риски:** нужен Stitch MCP и API-ключ.
- **Категория:** новая «Дизайн, бренд и сайты».

#### 23. sergebulaev/instagram-skills
- **Что делает:** 9 скилов для Instagram: подписи, хуки Reels, хэштеги, карусели, недельный план; убирает признаки ИИ, ничего не публикует без одобрения.
- **Агенты:** Claude Code и Codex.
- **Зачем бизнесу:** ведение Instagram в своём голосе.
- **Доказательства:** ★1 116; из той же семьи, что sergebulaev/linkedin-skills (№21 индекса).
- **Риски:** публикация через Publora (сторонний сервис).
- **Категория:** social.

#### 24. hardikpandya/stop-slop
- **Что делает:** убирает признаки ИИ из прозы: запрещённые фразы, структурные клише, правила на уровне предложений, оценка текста.
- **Агенты:** Claude Code, Claude Projects, любой LLM.
- **Зачем бизнесу:** редактура маркетинговых текстов.
- **Доказательства:** ★19 895; в подборке «10 free GitHub skills that help your website sell» ([X, @danielkbuilds](https://x.com/danielkbuilds/status/2135407246972522825)).
- **Риски:** push 2026-03-17, проект давно не обновлялся (поэтому оценка ниже). Правила жёсткие (например, запрет всех наречий).
- **Категория:** documents.

#### 25. blacktwist/social-media-skills
- **Что делает:** скилы стратегии, создания и анализа контента для текстовых и визуальных соцсетей; общий контекст бренда для всех скилов.
- **Агенты:** by-standard.
- **Доказательства:** ★733; в списке «20 GitHub repos» ([X, @r0ktech](https://x.com/r0ktech/status/2131562183175647300)).
- **Категория:** social.

#### 26. sergebulaev/x-skills
- **Что делает:** твиты, треды и ответы в своём голосе, удаление признаков ИИ, публикация через Publora.
- **Агенты:** Claude Code и Codex.
- **Зачем бизнесу:** маркетинг в X, важный канал для поиска клиентов и лидов.
- **Доказательства:** ★253.
- **Категория:** social.

#### 27. cookiy-ai/user-research-skill
- **Что делает:** пользовательские исследования: AI-интервью, синтетические пользователи, опросы, подбор участников; библиотека интервью 1M Voices.
- **Агенты:** Claude, Codex, Cursor, OpenClaw.
- **Зачем бизнесу:** проверка спроса и интервью с клиентами.
- **Доказательства:** ★1 523.
- **Риски:** сервис вендора Cookiy; рекрут и интервью, вероятно, платные — проверить тарифы. Предложен флаг риска.
- **Категория:** product.

#### 28. dominikmartn/hue
- **Что делает:** изучает бренд по URL, названию или скриншоту и делает из него дизайн-систему (токены, типографика, компоненты, светлая и тёмная темы).
- **Агенты:** Claude Code и Codex.
- **Зачем бизнесу:** единый фирменный стиль на всех страницах.
- **Доказательства:** ★1 000.
- **Категория:** новая «Дизайн, бренд и сайты».

#### 29. iannuttall/seo
- **Что делает:** находит по данным Search Console, где Google и ChatGPT отправляют покупателей к конкурентам, и исправляет страницы; каждое изменение одобряет человек.
- **Агенты:** Claude Code, Codex, Cursor, Claude Desktop через MCP seoskill.dev.
- **Доказательства:** ★705.
- **Риски:** нужен аккаунт seoskill.dev («free to start» — дальше может быть платно). Предложен флаг риска.
- **Категория:** seo.

#### 30. social-media-skills/skills
- **Что делает:** 106 скилов для соцсетей: стратегия, тексты, видео, дизайн, рост, публикация после одобрения.
- **Агенты:** Claude, Cursor и другие.
- **Доказательства:** ★734; в списке «20 GitHub repos» ([X, @r0ktech](https://x.com/r0ktech/status/2131562183175647300)).
- **Категория:** social.

#### 31. gitroomhq/postiz-agent
- **Что делает:** CLI и скил для планирования публикаций в Postiz из Claude и других агентов.
- **Зачем бизнесу:** автопубликация контента по расписанию.
- **Доказательства:** ★634; уже описан в collections/content-autopilot.md.
- **Риски:** лицензия NOASSERTION.
- **Категория:** social.

#### 32. cofoundy/brand-skills
- **Что делает:** 26 скилов брендинга: исследование, нейминг с проверкой домена, стратегия, логотип, визуальная система, брендбук, запуск.
- **Агенты:** Claude Code, Cursor, Windsurf и другие.
- **Доказательства:** ★132; в списке «20 GitHub repos» как «Brand strategy» ([X, @r0ktech](https://x.com/r0ktech/status/2131562183175647300)).
- **Риски:** лицензия NOASSERTION.
- **Категория:** новая «Дизайн, бренд и сайты».

### Наблюдать (не предлагаются к добавлению сейчас)

| Репозиторий | ★ | Почему пока нет |
|---|---:|---|
| [nexu-io/open-design](https://github.com/nexu-io/open-design) | 114 119 | Это дизайн-приложение/воркспейс, а не набор скилов; в README много рекламы платных планов |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | 50 954 | Каталог плагинов, а не бизнес-набор; полезен как источник официальных плагинов (например, Stripe) |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42 562 | Общий каталог; скил gtm-0-to-1-launch отмечен Metatext — можно добавить как отдельную ссылку |
| [heydamir/unslop](https://github.com/heydamir/unslop) | 35 487 | Дизайн против AI-вида, лицензия CC-BY-4.0; дублирует hallmark/impeccable |
| [browserbase/skills](https://github.com/browserbase/skills) | 3 775 | Браузерная автоматизация, лицензия не указана; инфраструктура, а не бизнес-скил |
| [AlphaGBM/skills](https://github.com/AlphaGBM/skills) | 3 629 | Анализ акций и опционов; рядом уже есть tradermonty/claude-trading-skills |
| [ThomasMoreAI/legal-skills-open](https://github.com/ThomasMoreAI/legal-skills-open) | 167 | Большая юридическая библиотека (Apache-2.0), в скане 2026-12-28 без отметки; стоит разобрать куратору |
| [TomGranot/hubspot-admin-skills](https://github.com/TomGranot/hubspot-admin-skills) | 82 | Администрирование HubSpot CRM; мало звёзд |
| [NEON-Rutger/B2B-revops-skills](https://github.com/NEON-Rutger/B2B-revops-skills) | 70 | 45 скилов RevOps; мало звёзд |
| [mia-ppp/PMM-Skills](https://github.com/mia-ppp/PMM-Skills) | 59 | Продуктовый маркетинг; мало звёзд |
| [AgriciDaniel/claude-repurpose](https://github.com/AgriciDaniel/claude-repurpose) | 187 | Репурпозинг контента, push 2026-04-10; упомянут в подборке |

---

## 3. Что улучшить в описаниях и категориях

1. **Новая категория «Дизайн, бренд и сайты»** (группа «Рост и заработок», ключ, например, `design`) в `data/taxonomy.yaml`. Сейчас дизайн-скилы некуда положить, а это самая популярная группа скилов в экосистеме. Добавить туда и frontend-design из anthropics/skills как дополнительную категорию.
2. **Подкатегория или тег «видео»** внутри «Маркетинг и контент» либо отдельная категория «Видео и motion»: hyperframes, remotion, brag, video-shotcraft.
3. **Подсветить плагины внутри anthropics/knowledge-work-plugins.** В репозитории есть отдельные плагины customer-support, human-resources, small-business, design, data, productivity. В карточке стоит перечислить их в `key_skills` или отдельным списком, чтобы поддержка клиентов и HR находились поиском.
4. **Пара humanizer-ru ↔ humanizer.** В карточке smixs/humanizer-ru добавить ссылку на английский аналог blader/humanizer (и наоборот), если он будет принят.
5. **Семья sergebulaev.** В карточке sergebulaev/linkedin-skills указать родственные наборы для Instagram, X, TikTok, Facebook, Threads, YouTube.
6. **Счётчики установок skills.sh** как дополнительный сигнал популярности рядом со звёздами (не меняя формулу без решения куратора).
7. **Отзывы сессий = 0.** Рейтинг пока отражает мнение куратора. Предлагается поставить 3–5 позиций в статус «В пробе» и записать отзывы после реального применения (см. топ-10 ниже).
8. **Повторный разбор сканов.** Пройти неотмеченные строки inbox/scan/2026-12-11…28 и отметить решение по каждой.

---

## 4. Топ-10: что поставить первым для стартапа в США с автоматизациями и маркетингом

| # | Скил | В индексе? | Зачем |
|---:|---|---|---|
| 1 | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) (small-business, sales, marketing, customer-support) | да, №1 | Базовые роли для ведения бизнеса |
| 2 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (cro, copywriting, launch, cold-email) | да, №6 | Лендинги, тексты, запуск, холодные письма |
| 3 | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | нет | Исследование рынка, аудитории и лидов по соцсетям |
| 4 | [blader/humanizer](https://github.com/blader/humanizer) | нет | Английские тексты без «AI-звучания» |
| 5 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | нет | Сайт и лендинги уровня студии, аудит дизайна |
| 6 | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) или [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | нет | Дизайн-система и арт-дирекшн сайта |
| 7 | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | нет | Сборка автоматизаций в n8n |
| 8 | [stripe/ai](https://github.com/stripe/ai) | нет | Подключение оплат при запуске |
| 9 | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) или [nowork-studio/notfair-plugin](https://github.com/nowork-studio/notfair-plugin) | нет | Маркетинговый отдел / аудит рекламы и SEO |
| 10 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | нет | Промо- и рекламные видео |

Ставить по одному-два скила под задачу, а не весь набор (правило AGENTS.md). Скилы с флагами риска — только с согласия владельца.

---

## 5. Сигналы из X (кратко)

- [@maestrooth, 413 лайков](https://x.com/maestrooth/status/2136198120895586556): 20 репозиториев скилов; среди них anthropics/skills, knowledge-work-plugins, marketingskills, claude-trading-skills, alirezarezvani/claude-skills, ui-ux-pro-max-skill.
- [@r0ktech](https://x.com/r0ktech/status/2131562183175647300): 20 бизнес-репозиториев: marketingskills, cofoundy/brand-skills, wondelai/skills, blacktwist/social-media-skills, social-media-skills/skills, ui-ux-pro-max-skill, czlonkowski/n8n-skills, aaron-he-zhu/aaron-marketing-skills и др.
- [@PaulKlayVC, 303 лайка](https://x.com/PaulKlayVC/status/2128853595013492774): 5 скилов, превращающих Claude Code в маркетолога: marketingskills, knowledge-work-plugins, claude-seo, geo-seo-claude, claude-ads — все уже в индексе.
- [@ParamSiddh, 171 лайк](https://x.com/ParamSiddh/status/2136351897665896716) и [@theCaspiansea](https://x.com/theCaspiansea/status/2134280118977667456): любимые скилы — Impeccable, Hallmark, UI UX Pro Max, Hyperframes. В ответах советуют простые чек-листы проверки перед публикацией.
- [@danielkbuilds](https://x.com/danielkbuilds/status/2135407246972522825): 10 скилов, которые помогают сайту продавать: Humanizer, marketingskills, Claude SEO, Stop Slop, GEO SEO, Founder skill.
- [@shannholmberg, 437 лайков](https://x.com/shannholmberg/status/2137966786452599075): маркетинг-инженерия с агентами; подчёркивает важность контекста бизнеса и классических моделей (позиционирование по Эйприл Данфорд).

Вывод: в X чаще всего хвалят marketingskills и официальные наборы Anthropic (уже в индексе), а из отсутствующих — дизайнерские скилы (Impeccable, Hallmark, UI UX Pro Max, Taste), Humanizer и n8n-skills.

---

## 6. Как перенести в PR

По AGENTS.md новые скилы подаются файлами `inbox/proposals/ГГГГ-ММ-ДД--owner__repo.md`. Для PR предлагается:

1. Добавить этот файл как `research/2026-12-30-enrichment.md` (или положить предложения из пункта 2 ниже).
2. Создать по одному предложению на каждую из 32 позиций. Шаблон:

```markdown
---
type: new
repo: mvanhorn/last30days-skill
category: validation
agent: other
session: ""
date: 2026-12-30
---

## Зачем он нам

Исследование рынка, аудитории и конкурентов за последние 30 дней по Reddit, X, YouTube и другим источникам.

## Что проверено

Прочитан README через GitHub API 2026-12-30 (★88 954, MIT, push 2026-12-30). Не запускался.

## Ссылки

- https://github.com/mvanhorn/last30days-skill
- https://x.com/frontrunjohn/status/2133362926920900811
```

3. Предложения по категориям и описаниям (раздел 3) — файлы с `type: fix`.
4. `catalog/*.yaml` создаёт куратор после разбора; рейтинг пересоберёт CI.

Имена файлов предложений: `2026-12-30--mvanhorn__last30days-skill.md`, `2026-12-30--blader__humanizer.md`, `2026-12-30--pbakaus__impeccable.md`, `2026-12-30--phuryn__pm-skills.md`, `2026-12-30--nextlevelbuilder__ui-ux-pro-max-skill.md`, `2026-12-30--Leonxlnx__taste-skill.md`, `2026-12-30--emilkowalski__skills.md`, `2026-12-30--heygen-com__hyperframes.md`, `2026-12-30--kaankiziltug__logo-design-skill.md`, `2026-12-30--czlonkowski__n8n-skills.md`, `2026-12-30--Nutlope__hallmark.md`, `2026-12-30--nowork-studio__notfair-plugin.md`, `2026-12-30--aaron-he-zhu__aaron-marketing-skills.md`, `2026-12-30--everyinfra__seo-skills.md`, `2026-12-30--stripe__ai.md`, `2026-12-30--remotion-dev__skills.md`, `2026-12-30--nimrodfisher__data-analytics-skills.md`, `2026-12-30--garrytan__gstack.md`, `2026-12-30--Vincentwei1021__video-shotcraft.md`, `2026-12-30--latent-spaces__brag.md`, `2026-12-30--rampstackco__claude-skills.md`, `2026-12-30--google-labs-code__stitch-skills.md`, `2026-12-30--sergebulaev__instagram-skills.md`, `2026-12-30--hardikpandya__stop-slop.md`, `2026-12-30--blacktwist__social-media-skills.md`, `2026-12-30--sergebulaev__x-skills.md`, `2026-12-30--cookiy-ai__user-research-skill.md`, `2026-12-30--dominikmartn__hue.md`, `2026-12-30--iannuttall__seo.md`, `2026-12-30--social-media-skills__skills.md`, `2026-12-30--gitroomhq__postiz-agent.md`, `2026-12-30--cofoundy__brand-skills.md`.
