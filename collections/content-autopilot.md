# Подборка: автономный контент и автопубликация

Подборка для изучения, а не для запуска. Задача: из одного исходника (статья, видео, заметка) агент делает версии под TikTok, Instagram, Facebook, LinkedIn, X, YouTube и блог, а затем ставит их в публикацию.

Собрано 2026-12-12 куратором индекса. Звёзды, даты последнего push и лицензии взяты через GitHub API в тот же день. Ни одно решение мы ещё не запускали, поэтому отзывов практики нет. Это не часть рейтинга: позиции отсюда попадут в `catalog/` только после обычного разбора куратором.

## Как устроен процесс

1. **Исходник.** URL, видео, подкаст или черновик.
2. **Создание.** Статья для блога и короткое видео (сценарий, аватар, монтаж).
3. **Адаптация.** Отдельный текст под каждую площадку: хук, длина, формат, хэштеги.
4. **Одобрение.** Человек смотрит черновики. Все серьёзные наборы ниже оставляют этот шаг.
5. **Публикация.** Слой публикации (Postiz, Blotato или Ayrshare) отправляет посты по расписанию.
6. **Оркестрация.** Расписание, повторы и логи держит n8n на сервере. У Postiz есть узел для n8n.

## Первая очередь: ядро процесса

| Решение | Что делает | Факты | Почему в первой очереди |
|---|---|---|---|
| [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app) | Планировщик и публикация в 30+ сетей, включая X, LinkedIn, Instagram, Facebook, Threads, YouTube, TikTok, Pinterest, Reddit, Medium, Dev.to и WordPress ([список Postiz](https://postiz.com/chatgpt)) | ★43,6k · push 2026-12-11 · AGPL-3.0 · 224 открытых issue | Единая точка публикации. Можно поставить на свой сервер (см. [docker-compose](https://github.com/gitroomhq/postiz-docker-compose)). Есть [MCP](https://postiz.com/mcp) для Claude, Codex и Kimi, а также [узел n8n](https://github.com/gitroomhq/postiz-n8n) |
| [gitroomhq/postiz-agent](https://github.com/gitroomhq/postiz-agent) | CLI и скил, через которые агент ставит посты в Postiz | ★614 · push 2026-12-11 · лицензия NOASSERTION · 2 скила | Официальный способ подключить Postiz к Claude Code и Codex. Лицензия не указана, это нужно уточнить |
| [gitroomhq/postiz-content-skills](https://github.com/gitroomhq/postiz-content-skills) | Готовый сквозной пайплайн: URL → SEO-статья в WordPress и 30-секундный Short (HeyGen-аватар, Remotion, ffmpeg, музыка ElevenLabs) → расписание в Postiz. По README есть точки одобрения | ★96 · создан и обновлён 2026-11-24 · MIT · 7 скилов | Ближайший аналог нужного процесса целиком. Работает в WSL и использует Remotion и ElevenLabs. Риски: репозиторий молодой, обновлялся один раз, много платных API (HeyGen, DataForSEO, Seedance, GPT Image) |
| [AgriciDaniel/claude-blog](https://github.com/AgriciDaniel/claude-blog) | Профессиональные статьи: исследование по свежим источникам, текст, проверка SEO и GEO, оценка поста независимым ревьюером, пять проверок перед выдачей | ★3,1k · push 2026-12-12 · MIT · 33 скила | Самый живой открытый набор для статей. Осторожно: у этого же автора набор `claude-seo` мы понизили в индексе из-за скрытого промо-футера. В `claude-blog` при беглом поиске такого не нашли, но готовые тексты нужно проверять перед публикацией |

## Вторая очередь: качество под каждую площадку

| Решение | Что делает | Факты | Почему во второй очереди |
|---|---|---|---|
| [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills) | Посты, комментарии и ответы в LinkedIn «вашим голосом», убирает признаки AI, публикует только после одобрения | ★6,5k · push 2026-12-08 · MIT · 26 SKILL.md | Сильный набор для LinkedIn. Того же автора: [tiktok-skills](https://github.com/sergebulaev/tiktok-skills) (★172), [instagram-skills](https://github.com/sergebulaev/instagram-skills) (★1,0k), [x-skills](https://github.com/sergebulaev/x-skills) (★216). Вопрос: README TikTok-набора называет у LinkedIn-набора «400+ звёзд», а GitHub показывает 6,5k. Динамику звёзд стоит проверить |
| [AgriciDaniel/claude-repurpose](https://github.com/AgriciDaniel/claude-repurpose) | Один исходник → посты для 15+ площадок: X, Threads, LinkedIn, Instagram, TikTok, Pinterest, Facebook, YouTube, Reddit, Medium, рассылка | ★185 · push 2026-04-10 · MIT · 21 скил | Шаг адаптации в чистом виде, но сам не публикует, а с апреля не обновлялся. Тот же автор, что у claude-blog |
| [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) и [linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill) | Instagram: Reels по hook-формулам, подписи, сторис. LinkedIn: посты, комментарии, план недели | ★13,1k и ★4,4k · после сентября 2026 не обновлялись · MIT | Уже есть в индексе как кандидаты. Удобно сравнить с наборами sergebulaev. У Instagram-набора 91 открытый issue, их нужно прочитать до установки |
| [TheCraigHewitt/seomachine](https://github.com/TheCraigHewitt/seomachine) | Рабочее пространство Claude Code для длинных SEO-статей: исследование, текст, оптимизация, отчёт по эффективности, интеграции GA4, Search Console и DataForSEO | ★7,7k · push 2026-10-23 · MIT · 26 скилов | Альтернатива claude-blog для статей. Нужен аккаунт DataForSEO |
| [Blotato](https://www.blotato.com/social-media-api) | Облачный API и MCP для публикации в 12 площадок с суточными лимитами по каждой | Коммерческий, от $29 в месяц по [их сравнению](https://www.blotato.com/mcp) | Альтернатива Postiz, если не хочется держать свой сервер. Код закрыт |

## Третья очередь: наблюдать или взять по частям

| Решение | Что делает | Факты | Замечание |
|---|---|---|---|
| [ScrapeAtlas/social-media-agent-skills](https://github.com/ScrapeAtlas/social-media-agent-skills) | Исследование перед созданием: посты-выбросы, разбор комментариев, библиотека хуков, реклама конкурентов | ★103 · push 2026-12-05 · MIT · 17 скилов | Данные берёт из платного сервиса автора. Сбор данных с площадок может противоречить их правилам. Только для анализа |
| [Ayrshare](https://www.ayrshare.com/docs/apis/overview) | Единый REST API для 14 сетей, включая Snapchat, Telegram и WhatsApp | Коммерческий | Подходит, если публикация будет частью собственного продукта для клиентов |
| [Ryze-AI-Adgent/social-media-claude-skills](https://github.com/Ryze-AI-Adgent/social-media-claude-skills) | Редакционный календарь, посты, перепаковка, проверка ссылок с метками | ★92 · создан 2026-12-03 · MIT · 5 скилов | Слишком свежий. Ждём обновлений |
| [Abilityai/ruby](https://github.com/Abilityai/ruby) | Агент-контент-менеджер для Claude Code: публикация в несколько площадок, видео, стратегия | ★5 · push 2026-12-09 · MIT · 31 скил | Активно развивается, но почти без внешней проверки |
| [JeffLi1993/content-repurposing-skills](https://github.com/JeffLi1993/content-repurposing-skills) | Из статьи блога → посты для соцсетей | ★60 · push 2026-07-25 · лицензия не указана | Без лицензии. Читать как пример, не ставить |

## Не рекомендуем

- `athcagithub/postiz-leaked`: по описанию «утёкший» код Postiz. Юридический риск, есть официальный открытый репозиторий.
- `SamurAIGPT/postiz-cheap`: называет себя альтернативой Postiz, но репозиторий создан в 2023 году. Видимо, его переделали из другого проекта, происхождение неясно.

## Ограничения автономности (подтверждено)

- **TikTok.** Без аудита приложения все посты через Content Posting API видны только автору ([TikTok for Developers](https://developers.tiktok.com/doc/content-posting-api-get-started)). Сервисы-посредники решают это своим прошедшим аудит приложением. Текстовых постов в TikTok нет, нужно видео или фото ([README tiktok-skills](https://github.com/sergebulaev/tiktok-skills)).
- **Суточные лимиты площадок.** Пример по Blotato: Instagram — 50 постов на аккаунт в сутки, Facebook — 25 на страницу, TikTok — 25, YouTube — 10–25 ([Blotato](https://www.blotato.com/social-media-api)).
- **Аккаунты Meta.** Для публикации в Facebook нужна страница (поле `pageId` в [API Blotato](https://help.blotato.com/start-with-an-ai-agent/llm/publishing)). Требования к типу аккаунта Instagram с документацией Meta ещё не сверены.
- **Одобрение человеком.** postiz-content-skills, linkedin-skills и tiktok-skills по README ждут вашего одобрения перед публикацией. Отключать этот шаг для бренда и клиентов не советуем.

## Что ещё не проверено

- Отзывы практиков на Reddit и в профессиональных сообществах по этим наборам ещё не собраны.
- Ни один пайплайн не запускался в нашей среде (WSL, n8n на сервере).
- Себестоимость одного ролика и одной статьи с учётом платных API не посчитана.
