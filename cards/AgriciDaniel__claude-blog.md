# AgriciDaniel/claude-blog

[GitHub](https://github.com/AgriciDaniel/claude-blog) · Категория: [Маркетинг и контент](../categories/marketing.md) · [SEO и AI-поиск (GEO)](../categories/seo.md)

**Тир A · 75.2/100 · место 20 из 87** · статус: Кандидат · куратор 7/10 · практика —/10 · отзывов сессий: 0 (нет отзывов)

| Параметр | Значение |
|---|---|
| Звёзды | 3167 |
| Последний push | 2026-12-15 |
| Лицензия | MIT |
| Скилов внутри | 33 |
| Формат | claude-plugin |
| Язык | en |
| Где используем | — |
| Агенты, где сработало | — |

## Назначение

Писатель блога для Claude Code: исследование свежих источников, answer-first статья, SEO/GEO-проверка, оценка независимым ревьюером из 100 и пять проверок перед выдачей; HTML/PDF, обложка, локализация, аудио.

## Как использовать

- Профессиональная статья для блога клиента
- Рерайт и обновление старых постов
- Факт-чек и проверка каннибализации
- Мультиязычная публикация

## Ключевые скилы

`blog-write`, `blog-brief`, `blog-outline`, `blog-factcheck`, `blog-rewrite`, `blog-localize`, `blog-cannibalization`, `blog-brand`

## Установка

```bash
/plugin marketplace add AgriciDaniel/claude-blog; см. README
```

## Совместимость

- claude-code: declared
- claude-ai: by-standard
- codex: by-standard
- antigravity: by-standard
- kimi: by-standard

declared — заявлено автором; by-standard — по открытому стандарту SKILL.md, не проверено; tested — подтверждено отзывом сессии.

## Зависимости и риски

- Зависимость: опционально Google AI Studio/Gemini (изображения)
- Зависимость: claude-seo для части проверок
- Безопасность: Исходный curl\|bash-установщик в blog-multilingual удалён (SKILL.md, стр. 40); скрытого промо при беглом поиске не найдено, но автор тот же, что у claude-seo с промо-ссылкой — проверять готовые тексты

## Оценка куратора

7/10, проверено 2026-12-21. Самый живой открытый набор для статей с проверками качества. Тот же автор, что claude-seo, поэтому выход проверять на чужие ссылки.

Основание: Прочитаны README и SKILL.md blog-multilingual через git clone; поиск промо-футеров и установщиков. В работе не запускался.

## Внешние отзывы

Тональность: mixed.

Внешних отзывов нет; есть сигналы из issues и отчётов по безопасности.


Источники:

- [PR #122: DataForSEO only paid integration](https://github.com/AgriciDaniel/claude-blog/pull/122) — issue, 2026-12-15

## Отзывы сессий

Пока нет. Как оставить отзыв — [AGENTS.md](../AGENTS.md#как-оставить-отзыв).

## История решений куратора

- 2026-12-14: добавлен в индекс (из скана 2026-12-11 и подборки collections/content-autopilot.md), статус candidate, оценка 7/10.
- 2026-12-21: релиз v2.4.1 (PR #122, https://github.com/AgriciDaniel/claude-blog/pull/122): DataForSEO оставлен единственной платной SEO-интеграцией, синхронно с claude-seo v3.0.0. Оценка без изменений.

