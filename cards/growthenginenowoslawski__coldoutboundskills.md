# growthenginenowoslawski/coldoutboundskills

[GitHub](https://github.com/growthenginenowoslawski/coldoutboundskills) · Категория: [Продажи, outbound, GTM](../categories/sales.md)

**Тир A · 73.4/100 · место 24 из 74** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 880 |
| Последний push | 2026-11-24 |
| Лицензия | MIT |
| Скилов внутри | 52 |
| Формат | skill-md |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

~31 скил и 19 signal-плейбуков для холодного email: ICP, лид-магниты, стратегия, сбор лидов (Prospeo, Google Maps, Clay), копирайтинг, доставляемость и операции.

## Как использовать

- Запуск outbound-кампании с нуля
- Сбор и обогащение списков лидов
- Аудит доставляемости и spam-тесты
- Еженедельный ритм оптимизации кампаний

## Ключевые скилы

`cold-email-kickoff`, `icp-onboarding`, `campaign-strategy`, `campaign-copywriting`, `list-builder`, `email-deliverability-audit`, `google-maps-list-builder`, `clay-playbooks`

## Установка

```bash
git clone <repo> ~/cold-email-ai-skills, npm install -g tsx, задать API-ключи (npx tsx skills/cold-email-starter-kit/scripts/verify-credentials.ts) и открыть в Claude Code; старт: /cold-email-kickoff
```

## Совместимость

- claude-code: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Платные API: Prospeo, MillionVerifier, Clay, Smartlead/Instantly и др.; TypeScript-скрипты (tsx)
- Безопасность: скрипты ходят во внешние API с ключами из env и собирают данные с сайтов/Google Maps — проверить соответствие ToS и законам о рассылках

## Оценка куратора

7/10, проверено 2026-12-11. Хороший outbound-плейбук. Платные инструменты (Smartlead, Prospeo и др., около $130 в месяц) и требования к рассылкам (CAN-SPAM) — это цена метода, а не скрытый риск. Подходит для Heard & Booked после демо.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: positive.

30 скиллов + 19 сигнальных плейбуков для полного цикла B2B cold email (ICP, домены, инбоксы, warmup, списки, копирайтинг). 10xGTM оценивает как сильный, MIT-набор из опыта 1000+ кампаний, но предупреждает: инструменты стоят ~$130/мес, а Clay-плейбуки автор вживую не запускал. На Reddit упоминаются бесплатные списки Google Maps-компаний из репо.

- Плюс: Полный цикл cold outbound, MIT
- Плюс: Основан на реальных кампаниях
- Плюс: Бесплатные outbound-листы
- Минус: Нужны свои платные инструменты (~$130/мес)
- Минус: Часть плейбуков не протестирована
- Минус: Битая ссылка на сайт (#4)

Источники:

- [10xGTM: Cold Outbound Skills review](https://10xgtm.ai/oss/cold-outbound-skills) — blog
- [Reddit r/gtmengineering: lead lists discussion (упоминание репо)](https://www.reddit.com/r/gtmengineering/comments/1rzzlf5/) — reddit

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 7/10.

