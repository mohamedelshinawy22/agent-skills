# اعمل Skill بتاعتك

ملفات فيديو «اعمل Skill بتاعتك لـ Claude Code وCodex» من قناة سطر كود. الأسعار والعملاء بيانات تجريبية، بدّلها ببياناتك.

## فيها إيه

- `price-quote`: رسالة العميل تبقى عرض سعر، بأسعارك انت.
  - `SKILL.md`: الخطوات والقواعد
  - `prices.csv`: قايمة الأسعار
  - `scripts/quote.py`: الحساب، ومعاه أقصى خصم (`MAX_DISCOUNT`)
  - `template.html`: شكل العرض
- `client-reply`: رد على العملاء بأسلوبك، والردود اللي بيتعلّم منها في `examples.md`.

نسخة `.claude/skills` لـ Claude Code، ونفسها في `.agents/skills` لـ Codex. الفولدرين بيبدأوا بنقطة، فممكن جهازك يخبّيهم.

## جرّب السكريبت لوحده

محتاج Python 3 بس، من غير أي مكتبات:

```bash
python3 .claude/skills/price-quote/scripts/quote.py "محل وردة" logo:1 post:12 reel:4
python3 .claude/skills/price-quote/scripts/quote.py "محل وردة" logo:1 post:12 reel:4 discount:10
```

العرض بيتحفظ في فولدر `quotes`. افتحه في المتصفح واطبعه PDF.

## شغّلها

افتح Claude Code من الفولدر ده، والزق رسالة العميل، أو ناديها بالاسم: `/price-quote`. في Codex: `$price-quote`.

عايزها في كل مشاريعك؟ انسخ فولدر الـ Skill في `~/.claude/skills`، أو `~/.agents/skills` لـ Codex.

لو غيّرت سعر، غيّره في النسختين.
