# Входящие

- `scan/` — еженедельный автоскан GitHub (пишет CI, разбирает куратор).
- `proposals/` — предложения сессий: новые скилы, исправления, смена статуса. Шаблон: `proposals/_template.md`.

Разобранные предложения куратор переносит в `proposals/done/` с пометкой решения в front matter (`decision: accepted|rejected`, `decision_note:`).
