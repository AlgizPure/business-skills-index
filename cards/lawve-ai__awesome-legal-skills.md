# lawve-ai/awesome-legal-skills

[GitHub](https://github.com/lawve-ai/awesome-legal-skills) · Категория: [Сборники и каталоги](../categories/collections.md) · [Право и комплаенс](../categories/legal.md)

**Тир C · 46.7/100 · место 87 из 94** · статус: Кандидат · куратор 5/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 1054 |
| Последний push | 2026-12-27 |
| Лицензия | NOASSERTION |
| Скилов внутри | 649 |
| Формат | mixed |
| Язык | en, fr, fi, de и др. |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Курируемая коллекция ~650 юридических скилов от практикующих юристов и legaltech-команд по отраслям права и юрисдикциям; синхронизируется с lawve.ai.

## Как использовать

- Поиск готового юридического скила под задачу
- Примеры структуры legal-скилов для своего проекта

## Ключевые скилы

`skill-security-auditor-lawve`

## Установка

```bash
брать отдельные скилы из plugins/*/skills вручную
```

## Совместимость

- claude-code: by-standard
- claude-ai: by-standard
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: зависят от конкретного скила
- Риск: смешанные лицензии авторов, общий LICENSE не распознан
- Риск: часть скилов ведёт на сервисы авторов (gibcheck.com, legaled.ai)
- Риск: Bloom Security: скил ktzr-polskie-umowy-gospodarcze ссылается на незанятый PyPI-пакет legal-cite (rotsquatting)
- Безопасность: Есть собственный скил-аудитор безопасности; качество отдельных скилов неоднородно

## Оценка куратора

5/10, проверено 2026-12-28. Лучшая точка входа в открытые legal-скилы, но это сборник с разной лицензией и качеством. Для legal-ai проекта — как источник образцов.

Основание: Прочитаны README и структура plugins/ через git clone. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Внешних отзывов нет; есть сигналы из issues и отчётов по безопасности.


Источники:

- [Bloom affected-skills.csv](https://github.com/bloom-security/project-dibs/blob/main/skill-rotsquatting/affected-skills.csv) — blog, 2026-12-15
- [PR #51: OFSI sanctions source outdated](https://github.com/lawve-ai/awesome-legal-skills/pull/51) — issue, 2026-12-14

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-14: добавлен в индекс (из скана 2026-12-14), статус candidate, оценка 5/10.
- 2026-12-21: добавлен флаг риска по датасету Bloom Security (https://github.com/bloom-security/project-dibs/blob/main/skill-rotsquatting/affected-skills.csv); PR #51 (https://github.com/lawve-ai/awesome-legal-skills/pull/51) — источник санкционного списка OFSI устарел. Оценка без изменений.
- 2026-12-28: риск legal-cite подтверждён: SKILL.md ktzr прописывает запуск uvx legal-cite, а пакета с таким именем на PyPI на 2026-12-28 нет (https://pypi.org/pypi/legal-cite/json отвечает 404). Этот скил не ставить. Оценка без изменений.

