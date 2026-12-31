# hewi333/Mom-n-Pop-Skills

[GitHub](https://github.com/hewi333/Mom-n-Pop-Skills) · Категория: [Обработка лидов и обслуживание клиентов](../categories/operations.md) · [Маркетинг и контент](../categories/marketing.md)

**Тир C · 56.3/100 · место 38 из 46** · статус: Кандидат · куратор 6/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 132 |
| Последний push | 2026-09-11 |
| Лицензия | MIT |
| Скилов внутри | 16 |
| Формат | skill-md |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Референсные скилы для малого сервисного бизнеса (HVAC, стройка, клининг): от лида до оплаты по паттерну «агент готовит — владелец одобряет — агент исполняет».

## Как использовать

- Сметы и коммерческие предложения
- Выставление счетов и приём оплат через Stripe
- Синхронизация с QuickBooks и Outlook
- Лёгкая CRM и маркетинговые кампании Mailchimp

## Ключевые скилы

`lead-to-payment`, `estimator-engine`, `crm-lite`, `quickbooks-online`, `stripe-payments`, `outlook-graph`, `mailchimp-integration`, `marketing-campaign-builder`

## Установка

```bash
git clone https://github.com/hewi333/Mom-n-Pop-Skills.git && cp -r skills/* ~/.hermes/skills/ (формат Hermes Agent; для Claude — копировать в ~/.claude/skills)
```

## Совместимость

- claude-code: by-standard
- codex: by-standard
- cursor: declared

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Stripe, QuickBooks Online, Microsoft Graph, Mailchimp, Grasshopper API-ключи; Hermes Agent
- Безопасность: скрипты работают с платёжными и бухгалтерскими API — требуется аккуратная настройка ключей; явных угроз не замечено

## Оценка куратора

6/10, проверено 2026-12-11. Практичный паттерн для SMB, но сырой и платформо-зависимый. Хакатонные, но реалистичные референсы с references; привязаны к Hermes, тестов нет.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: positive.

Скиллы для малого бизнеса (сервисный бизнес от лида до оплаты). Есть кейс на hermeswatcher и упоминание в X аккаунта Nous Research (Hermes); отзывов пользователей мало.

- Плюс: Нацелен на малый бизнес без технической команды
- Минус: Мало отзывов, небольшое сообщество

Источники:

- [Hermeswatcher case study: service business from lead to payment](https://hermeswatcher.com/case-studies/github-hewi333-service-business) — blog
- [X: NousResearch mention](https://x.com/NousResearch/status/2077517421150118214) — x

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 6/10.

