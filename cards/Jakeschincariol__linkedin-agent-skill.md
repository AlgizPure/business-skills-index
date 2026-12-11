# Jakeschincariol/linkedin-agent-skill

[GitHub](https://github.com/Jakeschincariol/linkedin-agent-skill) · Категория: [Соцсети](../categories/social.md)

**Тир A · 72.6/100 · место 27 из 74** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 4382 |
| Последний push | 2026-09-17 |
| Лицензия | MIT |
| Скилов внутри | 11 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

11 скилов для LinkedIn: посты по 21 hook-формуле, комментарии, ответы, DM, оценка профиля, план недели и хьюманайзер.

## Как использовать

- Личный бренд основателя в LinkedIn
- Контент-план и карусели
- Комментирование для охвата
- Аудит профиля

## Ключевые скилы

`li-post`, `li-comment`, `li-reply`, `li-profile`, `li-plan`, `li-carousel`, `li-human`, `li-dm`

## Установка

```bash
git clone https://github.com/Jakeschincariol/linkedin-agent-skill.git && cp -r linkedin-agent-skill/skills/li-* ~/.claude/skills/; или /plugin marketplace add Jakeschincariol/linkedin-agent-skill && /plugin install linkedin-agent
```

## Совместимость

- claude-code: declared
- claude-ai: declared
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: нет
- Безопасность: не замечено

## Оценка куратора

7/10, проверено 2026-12-11. Конкретный и применимый B2B-SMM-набор. Аналог Instagram-набора, хорошо структурирован, без тестов; одна версия v1.0.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: positive.

Скиллы для ведения LinkedIn (посты, хуки, ghostwriting). Обзор на Substack (BlurredAI) описывает, как превратить Claude в LinkedIn-гострайтера, тон положительный; в issues — отдельные баги и устаревшие советы.

- Плюс: Готовые форматы постов и хуков
- Плюс: Простая установка
- Минус: Баг с подстановкой $ (#41)
- Минус: Часть советов устарела (#11)

Источники:

- [Turn Claude into your LinkedIn ghostwriter](https://blurredai.substack.com/p/turn-claude-into-your-linkedin-ghostwriter) — blog
- [GitHub issue #41: $ substitution bug](https://github.com/Jakeschincariol/linkedin-agent-skill/issues/41) — issue
- [GitHub issue #11: outdated advice](https://github.com/Jakeschincariol/linkedin-agent-skill/issues/11) — issue

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус candidate, оценка 7/10.

