---
type: new
repo: gohighlevel/mcp
category: highlevel
agent: cursor
session: "https://cursor.com/agents/bc-a6bcad15-06ab-5f16-baf4-6d66aec6c7c8"
date: 2026-12-31
---

## Зачем он нам

Официальный хостовый MCP-сервер HighLevel: «руки» агента в аккаунте, а не скил со стандартами настройки ботов. Подключается через вход в HighLevel, без API-ключа. По документации умеет больше 700 действий в 38 разделах, включая контакты, диалоги, календари, сделки, Voice AI (транскрипты и управление голосовыми агентами), Knowledge Base, workflows и счета. Для Claude указан адрес `https://services.leadconnectorhq.com/mcp/anthropic/v2`, для Codex — `https://services.leadconnectorhq.com/mcp/openai/v2/`. Сборка и публикация workflows требуют включить «Workflows API & MCP» в Settings → Labs. Нужен для Heard & Booked как основной канал действий агента в HighLevel. Направление: HighLevel.

Это не GitHub-репозиторий. Поле `repo` — условный идентификатор официального сервиса; источник — документация маркетплейса.

Флаги: вход через OAuth HighLevel, ключ не нужен; сервер может отправлять SMS, бронировать, выставлять счета и публиковать workflows. Такие действия только с одобрения владельца, сначала на тестовом суб-аккаунте. Workflows — функция Labs.

## Что проверено

Прочитана официальная документация MCP. Сервер не подключался и не запускался. Звёзд нет: это сервис HighLevel, не репозиторий. Лицензия: сервис HighLevel. Документация обновлена, по данным поиска, 18.12.2026. Все ссылки на момент исследования открывались (HTTP 200).

## Ссылки

- https://marketplace.gohighlevel.com/docs/other/mcp
- https://services.leadconnectorhq.com/mcp/anthropic/v2
- https://services.leadconnectorhq.com/mcp/openai/v2/
