---
type: new
repo: uxieee/uxie-ghl-factory
category: highlevel
agent: cursor
session: "https://cursor.com/agents/bc-a6bcad15-06ab-5f16-baf4-6d66aec6c7c8"
date: 2026-12-31
---

## Зачем он нам

Плагин для Claude Code и Codex, который помогает настраивать HighLevel для Heard & Booked: аудит суб-аккаунта, проектирование и сборка workflows, pipelines, календари, snapshots и Knowledge Base. Внутри отдельные скилы `ghl-conversation-ai`, `ghl-voice-ai`, `ghl-workflow-specialist`, `create-ghl-workflow`, `ghl-calendars`, `ghl-snapshots`, `ghl-pipeline-specialist`, `ghl-knowledge-base`. Есть паттерны speed-to-lead, missed-call text-back, no-show recovery и реактивации базы, черновики workflow по умолчанию и подтверждение человеком перед любой отправкой. Направление персональной библиотеки: HighLevel, главный приоритет.

Флаги: нужен Private Integration Token; внутренний «rail» использует сессию браузера и недокументированный API; плагин может менять CRM, собирать workflows и включать исходящие SMS ботом. Такие действия только с одобрения владельца, сначала на тестовом суб-аккаунте. Нужен Node ≥ 18.

## Что проверено

Исследование 2026-12-31 прочитало README и SKILL.md из клона. Сам плагин не запускался, установка не выполнялась. По GitHub API на 2026-12-31: ★16, MIT, последний коммит 30.12.2026. Автор указывает, что 778 из 892 внутренних эндпоинтов описаны только по исходникам, 89 проверены вживую; из исходящих триггеров вживую сработал только `contact_tag`; аудит аккаунта выведен из плагина в архив. Независимых отзывов со ссылками на эти скилы не найдено.

## Ссылки

- https://github.com/uxieee/uxie-ghl-factory
