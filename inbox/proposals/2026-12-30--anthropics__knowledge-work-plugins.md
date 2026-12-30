---
type: fix
repo: anthropics/knowledge-work-plugins
category: operations
agent: cursor
session: "https://cursor.com/agents/bc-5ef6823b-e1de-5372-b013-1f090dc618cc"
date: 2026-12-30
---

## Зачем он нам

В карточке `key_skills` перечислены отдельные скилы (account-research, call-prep и др.), но не видны плагины верхнего уровня. Из-за этого поддержка клиентов, HR, малый бизнес, дизайн, данные и продуктивность плохо находятся поиском. Предлагается перечислить в `key_skills` или отдельным списком плагины: `customer-support`, `human-resources`, `small-business`, `design`, `data`, `productivity`, а также уже упомянутые в вердикте `sales`, `finance`, `marketing`, `operations`, `legal`, `product-management`. Если куратор примет категорию `design`, плагин design можно добавить как дополнительную категорию.

Карточка и `catalog/*.yaml` руками не менялись.

## Что проверено

Прочитаны `catalog/anthropics__knowledge-work-plugins.yaml` и карточка. Через GitHub API 2026-12-30 в корне репозитория есть каталоги: bio-research, cowork-plugin-management, customer-support, data, design, engineering, enterprise-search, finance, human-resources, legal, marketing, operations, partner-built, pdf-viewer, product-management, productivity, sales, small-business. Скилы не запускались.

## Ссылки

- https://github.com/anthropics/knowledge-work-plugins
- https://github.com/anthropics/knowledge-work-plugins/tree/main/customer-support
- https://github.com/anthropics/knowledge-work-plugins/tree/main/human-resources
- https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business
- https://github.com/anthropics/knowledge-work-plugins/tree/main/design
