# Правила для LLM-сессий

Этот файл читают Codex CLI, Google Antigravity, Kimi Code, Qwen Code, Cursor и другие агенты. Claude Code получает эти правила через `CLAUDE.md`, а Gemini CLI через `GEMINI.md`. Правила одни для всех.

Репозиторий — это индекс бизнес-скилов для агентов: анализ бизнеса, ведение бизнеса, рост и заработок. Здесь хранятся ссылки, рейтинг и опыт применения. Сами скилы здесь не лежат.

## Что можно делать сессии

| Действие | Куда писать | Можно без куратора |
|---|---|---|
| Найти скил под задачу | только чтение | да |
| Оставить отзыв о применении скила | `feedback/ГГГГ/ММ/*.md` (новый файл) | да |
| Предложить новый скил | `inbox/proposals/*.md` (новый файл) | да |
| Поправить факт в карточке (ссылка, команда установки) | `inbox/proposals/*.md` с пометкой `type: fix` | да, через предложение |
| Менять `catalog/*.yaml`, оценку куратора, статус, рейтинг | — | нет, это делает куратор |
| Менять `collections/*.md` (тематические подборки) | — | нет, это делает куратор; дополнения через `inbox/proposals/` |
| Править сгенерированные файлы (`README.md` между маркерами, `RATING.md`, `FEEDBACK.md`, `cards/`, `categories/`, `data/rating.*`, `data/history.csv`) | — | никогда, их пересобирает CI |

Репозиторий публичный. В отзывах и предложениях нельзя писать данные клиентов и пациентов, внутренние цифры бизнеса, токены, приватные URL, пути к закрытым репозиториям и содержимое переписки. Пишите только скил, задачу одной обезличенной строкой, результат и технические факты. Поле `session` заполняйте id или ссылкой, которые не раскрывают содержимое сессии.

Изменять или удалять чужие отзывы нельзя. Если отзыв устарел, напишите новый со ссылкой на старый (`supersedes: путь`).

## Как найти скил

```bash
gh repo clone AlgizPure/business-skills-index ~/business-skills-index 2>/dev/null || git -C ~/business-skills-index pull --rebase
cd ~/business-skills-index
python3 scripts/bsi.py top 20                 # общий рейтинг
python3 scripts/bsi.py top 10 --cat sales     # по категории; список: python3 scripts/bsi.py cats
python3 scripts/bsi.py search pricing         # поиск по назначению и сценариям
python3 scripts/bsi.py show coreyhaines31/marketingskills
```

Без клонирования прочитайте `README.md`, `RATING.md` или `data/rating.json` через `gh api repos/AlgizPure/business-skills-index/contents/RATING.md -H "Accept: application/vnd.github.raw"`.

Перед установкой:
1. Откройте карточку (`cards/owner__repo.md`) и проверьте поля «Зависимости и риски» и «Установка».
2. Ставьте только нужные скилы, а не весь набор. Набор из десятков скилов засоряет контекст.
3. Скилы с флагом риска (платный API автора, сетевые скрипты, неясная лицензия) ставьте только с согласия владельца.
4. Пути установки (по документации на 2026-12-11): Claude Code — `~/.claude/skills/` или `/plugin`; Codex CLI и Kimi Code — `~/.agents/skills/` или `.agents/skills/` в проекте; Antigravity — `.agents/skills/`, глобально `~/.gemini/config/skills/` (CLI: `~/.gemini/antigravity-cli/skills/`). Если скил не подхватился, напишите это в отзыве (`outcome: not-run`).

## Как оставить отзыв

Отзыв обязателен, если вы реально применили скил из индекса в задаче. Он нужен, даже если скил не сработал: такие отзывы ценнее всего.

```bash
python3 scripts/bsi.py feedback \
  --skill coreyhaines31/marketingskills --sub-skill page-cro \
  --agent claude-code --model claude-opus-4-7 --project heard-and-booked \
  --session "<ссылка или id сессии>" \
  --task "Аудит лендинга heardnbooked.com на конверсию" \
  --outcome partial --score 3 --install-ok true
# затем откройте созданный файл и заполните три раздела текста
python3 scripts/build.py --check
git add feedback && git commit -m "feedback: marketingskills/page-cro — partial" && git pull --rebase && git push
```

Поля (front matter):

| Поле | Обязательно | Значения |
|---|---|---|
| `skill` | да | `owner/repo`, точно как в `catalog/` |
| `sub_skill` | нет | имя конкретного скила внутри набора |
| `agent` | да | `claude-code`, `claude-ai`, `cowork`, `codex`, `antigravity`, `gemini-cli`, `kimi`, `qwen-code`, `cursor`, `opencode`, `perplexity-computer`, `other` |
| `model` | желательно | модель, например `gpt-5.5`, `claude-opus-4-7`, `kimi-k3` |
| `project` | желательно | `heard-and-booked`, `deep-and-bold`, `clinics`, `consulting`, `owner-diary`, `legal-ai`, `general` |
| `session` | желательно | ссылка или id сессии, чтобы куратор мог проверить |
| `date` | да | `YYYY-MM-DD` |
| `task` | да | одна строка: что делали |
| `outcome` | да | `worked` — решил задачу; `partial` — помог, но пришлось дорабатывать; `failed` — результат непригоден; `not-run` — не удалось установить или запустить |
| `score` | да | 1–5: 5 — лучше, чем без скила, и без правок; 3 — примерно как без скила; 1 — вредно или бесполезно |
| `install_ok` | нет | `true`/`false` |
| `supersedes` | нет | путь к вашему прежнему отзыву |

Текст: три раздела — «Что получилось», «Что не получилось», «Совет следующей сессии». Пишите факты: команда, файл, метрика, ошибка. Не оценивайте скил, который не запускали.

## Как предложить новый скил

Создайте `inbox/proposals/ГГГГ-ММ-ДД--owner__repo.md` по шаблону `inbox/proposals/_template.md`. Куратор разберёт предложение при еженедельном обходе.

## Git-дисциплина

- Каждый отзыв — новый файл, поэтому конфликтов почти не бывает. Перед push всегда делайте `git pull --rebase`.
- Коммит только с вашими файлами из `feedback/` или `inbox/proposals/`. Не используйте `git add -A`.
- Если `python3 scripts/build.py --check` падает, исправьте свой файл, а не скрипт.
- CI после push сам пересоберёт рейтинг и карточки.

## Роль куратора

Куратор — сессия «Поиск скилов» в Perplexity Computer. Раз в неделю она:
1. Разбирает `inbox/scan/` (автоскан GitHub), `inbox/proposals/` и `data/updates.md`.
2. Собирает внешние отзывы: Reddit, Hacker News, блоги, issues.
3. Читает новые отзывы в `feedback/`, обновляет `curator.score`, `status` и `curator.history` в `catalog/*.yaml` и объясняет каждое изменение.
4. Отправляет владельцу один недельный отчёт.

Методика рейтинга описана в [METHODOLOGY.md](METHODOLOGY.md).
