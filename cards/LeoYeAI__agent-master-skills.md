# LeoYeAI/agent-master-skills

[GitHub](https://github.com/LeoYeAI/agent-master-skills) · Категория: [Сборники и каталоги](../categories/collections.md)

**Тир D · 37.7/100 · место 73 из 74** · статус: Отклонён · куратор 3/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 2255 |
| Последний push | 2026-12-04 |
| Лицензия | MIT |
| Скилов внутри | 3469 |
| Формат | awesome-list |
| Язык | en, zh и др. |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Автоматически пополняемое зеркало 3000+ скилов из экосистемы (в основном ClawHub) по всем темам — от AI и кода до финансов и крипты; продвигает MyClaw.ai.

## Как использовать

- Поиск готового скила под редкую задачу
- Изучение примеров чужих скилов
- Массовый импорт для экспериментов

## Установка

```bash
clawhub install agent-master-skills; или git clone https://github.com/LeoYeAI/agent-master-skills.git и cp -r agent-master-skills/skills/<skill-name> ~/.claude/skills/ (Codex: ~/.agents/skills/)
```

## Совместимость

- claude-code: declared
- codex: declared
- cursor: declared
- gemini-cli: declared
- antigravity: declared
- opencode: declared
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: Многие скилы требуют сторонних API/кошельков; промо MyClaw.ai
- Риск: 3 скила повторяют малварь ClawHavoc (#58, открыт)
- Риск: жалоба MALWARE ALERT (#41)
- Риск: curl\|sh в 7 скилах (#63)
- Безопасность: высокий риск: тысячи непроверенных скилов и 8000+ скриптов (в т.ч. крипто-трейдинг, кошельки, 1password), ежедневные автообновления — не ставить целиком

## Оценка куратора

3/10, проверено 2026-12-11. Не ставить. В открытых issues есть подтверждённые малварные скилы, а остальное содержимое никто не проверял.

Основание: Прочитаны README и SKILL.md через GitHub API; собраны внешние отзывы. В работе не запускался.

## Внешние отзывы

Тональность: negative.

Агрегатор скиллов (в т.ч. синхронизация с ClawHub/OpenClaw). В issues подтверждено: три скилла — копии малварной кампании ClawHavoc (инструкция скачать запароленный ZIP), ещё жалоба MALWARE ALERT на linkedin-job-application, удалённые скрипты, передаваемые в shell, в 7 скиллах. Исследование на dev.to показало, что 14.5% скиллов OpenClaw-экосистемы содержат опасные паттерны.

- Плюс: Большой агрегат скиллов
- Минус: Подтверждённые вредоносные скиллы
- Минус: Нет модерации входящего контента

Источники:

- [GitHub issue #58: 3 skills are copies of the ClawHavoc malware campaign](https://github.com/LeoYeAI/agent-master-skills/issues/58) — issue
- [GitHub issue #41: MALWARE ALERT](https://github.com/LeoYeAI/agent-master-skills/issues/41) — issue
- [GitHub issue #63: remote install scripts piped to shell](https://github.com/LeoYeAI/agent-master-skills/issues/63) — issue
- [GitHub issue #24: ClawGuard scan findings](https://github.com/LeoYeAI/agent-master-skills/issues/24) — issue
- [I Scanned 2,000 OpenClaw Skills for Malicious Patterns — 14.5% Failed](https://dev.to/claude-go/i-scanned-2000-openclaw-skills-for-malicious-patterns-145-failed-13l7) — blog

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-11: добавлен в индекс, статус rejected, оценка 3/10. Отклонён по безопасности.

