---
type: fix
repo: anthropics/skills
category: automation
agent: cursor
session: "https://cursor.com/agents/bc-5ef6823b-e1de-5372-b013-1f090dc618cc"
date: 2026-12-30
---

## Зачем он нам

Предложение куратору, карточка руками не правилась.

1. Добавить в `data/taxonomy.yaml` категорию `design` с названием «Дизайн, бренд и сайты», группа `design` («Бренд, дизайн и сайты»). Сейчас дизайн-скилы класть некуда, а в экосистеме это самая заметная группа: nextlevelbuilder/ui-ux-pro-max-skill, Leonxlnx/taste-skill, pbakaus/impeccable, Nutlope/hallmark. Соответствующие новые позиции поданы отдельно в `inbox/proposals/` с `category: design`. Пока категории нет, ближайшая существующая — `marketing`.
2. В карточке `anthropics/skills` добавить дополнительную категорию `design` и включить `frontend-design` в `key_skills`: скил уже есть в репозитории и на skills.sh стоит высоко по установкам, но в карточке его нет среди ключевых.
3. Для видео-скилов (hyperframes, remotion-dev/skills, video-shotcraft, brag) добавить тег или подкатегорию «видео» внутри «Маркетинг и контент» либо отдельную категорию — решение за куратором. Отдельные предложения на эти репозитории поданы как `type: new`.

Сессия не меняет `data/taxonomy.yaml`, `catalog/*.yaml` и сгенерированные файлы.

## Что проверено

Прочитаны `data/taxonomy.yaml`, карточка `cards/anthropics__skills.md` и каталог `catalog/anthropics__skills.yaml`. В `key_skills` сейчас: docx, xlsx, pptx, pdf, skill-creator, mcp-builder, brand-guidelines, internal-comms. Репозиторий anthropics/skills на GitHub открывается. Скилы не запускались. На skills.sh 2026-12-30 `frontend-design` из anthropics/skills стоит на 12-м месте общего рейтинга установок.

## Ссылки

- https://github.com/anthropics/skills
- https://github.com/anthropics/skills/tree/main/skills
- https://www.skills.sh/
- inbox/proposals/2026-12-30--pbakaus__impeccable.md
- research/2026-12-30-enrichment.md
