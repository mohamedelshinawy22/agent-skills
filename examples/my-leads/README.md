# Skill بترتّب عملاءك الجداد

ملفات فيديو «Skill بتدوّر لك على عملاء» من قناة سطر كود. الشركات بيانات متألّفة، بدّلها بشركات حقيقية.

## جرّبها

محتاج Python 3 بس، من غير أي مكتبات:

```bash
python3 .claude/skills/find-leads/scripts/score.py companies.csv
python3 .claude/skills/find-leads/scripts/follow.py 2027-01-10
```

وبعدها افتح Claude Code من الفولدر ده واكتب: أكلّم مين النهارده؟ في Codex: `$find-leads`.

## ظبّطها على شغلك

غيّر `ideal.md` و`rules.csv` و`message.md`، وحط شركاتك في `companies.csv`. لو بتستخدم Claude Code وCodex مع بعض، غيّر في النسختين: `.claude/skills` و`.agents/skills`.

الـ Skill مابتبعتش رسايل. اقرا كل رسالة وابعتها بنفسك.
