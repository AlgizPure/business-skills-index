# Скил-указатель для агентов

Скил `business-skills-index` объясняет агенту, где искать скилы в персональной библиотеке Альгиза и как оставить отзыв. Поставьте его один раз:

```bash
git clone https://github.com/AlgizPure/business-skills-index ~/business-skills-index   # или gh repo clone
S=~/business-skills-index/agent-skill/business-skills-index
mkdir -p ~/.claude/skills ~/.agents/skills
ln -sfn "$S" ~/.claude/skills/business-skills-index   # Claude Code
ln -sfn "$S" ~/.agents/skills/business-skills-index   # Codex CLI, Kimi Code, Antigravity (приложение/IDE)
# Antigravity CLI глобальные скилы читает из ~/.gemini/antigravity-cli/skills/
mkdir -p ~/.gemini/antigravity-cli/skills && ln -sfn "$S" ~/.gemini/antigravity-cli/skills/business-skills-index
```

Симлинки обновляются вместе с `git pull`. Пути проверены по документации на 2026-12-11:
[Codex](https://learn.chatgpt.com/docs/build-skills.md) — `~/.agents/skills`, `.agents/skills`;
[Kimi Code](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/skills) — `~/.kimi-code/skills/`, `~/.agents/skills/`;
[Antigravity](https://antigravity.google/docs/skills/) — `.agents/skills/`, `~/.gemini/config/skills/`, CLI `~/.gemini/antigravity-cli/skills/`;
Claude Code — `~/.claude/skills/`.
