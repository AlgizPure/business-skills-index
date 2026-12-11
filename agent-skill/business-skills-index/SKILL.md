---
name: business-skills-index
description: Use when a task involves business analysis, strategy, idea validation, marketing, SEO, ads, sales/outbound, finance, accounting, legal, e-commerce or running a business and you want a vetted agent skill for it; also use after applying any third-party skill to log how it went. Looks up the private AlgizPure/business-skills-index rating and records session feedback.
---

# Business skills index

Private index of vetted business skills with ratings and field feedback from other sessions.

## Find a skill

```bash
gh repo clone AlgizPure/business-skills-index ~/business-skills-index 2>/dev/null || git -C ~/business-skills-index pull --rebase -q
cd ~/business-skills-index
python3 scripts/bsi.py search <keyword>      # e.g. pricing, cold email, seo, pitch
python3 scripts/bsi.py top 10 --cat <category>   # categories: python3 scripts/bsi.py cats
python3 scripts/bsi.py show <owner/repo>     # card: purpose, install, risks, feedback
```

Prefer tier S/A with status in-use or trial. Read "Зависимости и риски" before installing; install only the specific sub-skill you need; ask the owner before installing anything with risk flags.

## After using a skill — always log feedback

```bash
cd ~/business-skills-index
python3 scripts/bsi.py feedback --skill <owner/repo> --sub-skill <name> --agent <claude-code|codex|antigravity|kimi|...> \
  --model <model> --project <heard-and-booked|deep-and-bold|clinics|consulting|owner-diary|legal-ai|general> \
  --session "<session url or id>" --task "<one line>" --outcome <worked|partial|failed|not-run> --score <1-5>
# edit the created file: what worked / what failed / advice (facts: commands, files, errors)
python3 scripts/build.py --check && git add feedback && git commit -m "feedback: <repo> — <outcome>" && git pull --rebase && git push
```

Full rules: AGENTS.md in the repo. Never edit catalog/, cards/, RATING.md or other generated files.
