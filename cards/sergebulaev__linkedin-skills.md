# sergebulaev/linkedin-skills

[GitHub](https://github.com/sergebulaev/linkedin-skills) · Категория: [Соцсети](../categories/social.md) · [Маркетинг и контент](../categories/marketing.md)

**Тир A · 73.5/100 · место 21 из 94** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 8318 |
| Последний push | 2026-12-23 |
| Лицензия | MIT |
| Скилов внутри | 12 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

12 скилов для LinkedIn «вашим голосом»: посты, комментарии, ответы, профиль, аналитика вовлечения, employee advocacy; снимают признаки AI и ждут одобрения перед публикацией.

## Как использовать

- Посты LinkedIn для эксперта или основателя
- Ответы и комментарии
- Оптимизация профиля
- План недели

## Ключевые скилы

`linkedin-reply-handler`, `linkedin-profile-optimizer`, `linkedin-engager-analytics`, `linkedin-employee-advocacy`, `linkedin-thread-monitor`

## Установка

```bash
/plugin marketplace add sergebulaev/linkedin-skills; Codex: codex plugin marketplace add sergebulaev/linkedin-skills
```

## Совместимость

- claude-code: declared
- claude-ai: by-standard
- codex: declared
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: опционально Publora для автопубликации
- Риск: после тайм-аута комментарий может опубликоваться дважды (PR #110, не исправлено): публиковать вручную
- Безопасность: curl\|sh нет; публикация только через опциональный сервис Publora; README соседнего набора называет «400+ звёзд» при 6,5k на GitHub — следить за динамикой

## Оценка куратора

7/10, проверено 2026-12-28. Аккуратный набор с одобрением перед публикацией и семейством под X, Instagram, TikTok. Сравнить с linkedin-agent-skill Jake Schincariol.

Основание: Прочитаны README и список SKILL.md через git clone. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Внешних отзывов нет; есть сигналы из issues и PR.


Источники:

- [PR #110: do not resend comments](https://github.com/sergebulaev/linkedin-skills/pull/110) — issue, 2026-12-26

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-14: добавлен в индекс (из подборки collections/content-autopilot.md), статус candidate, оценка 7/10.
- 2026-12-28: добавлен флаг риска: повторная отправка комментариев и неверный статус черновиков (https://github.com/sergebulaev/linkedin-skills/pull/110). Оценка куратора без изменений.

