---
name: "learn-my-taste"
description: "Turns the user's corrections on videos, posts and designs into saved rules so they are not repeated. Use on 'اتعلم من ملاحظاتي', 'سجل ذوقي', 'ماتكررش الغلطة دي', 'learn my taste', or after several rounds of edits."
---

# Learn my taste: الملاحظة تتقال مرة واحدة

Every correction the user makes is something the work should have known. If it is not written down, the next session makes the same mistake. This skill collects the corrections from a piece of work, turns each one into a clear rule, and saves the ones the user approves.

Reply in the user's language. It only writes rules. It does not redo the video, post or page.

## Rules

1. **Only the user's taste.** Each rule comes from something they said, changed, picked or rejected. Never add one because it is good practice.
2. **Never invent the reason.** If they gave none, write your best guess, mark it "تخمين", and ask.
3. **Propose, then wait.** Save only what they approve. A wrong rule repeats in every future piece.
4. **Praise counts too.** "تمام كده" on an unusual choice is a rule to keep it.
5. **Silence is not approval.** Never record a choice as theirs because they did not object.

## 1. Collect

Read the whole conversation, and any earlier thread or project notes they point to. Look for:

| Signal | Example | What to record |
|---|---|---|
| Direct correction | "الخط ده تقيل على العين" | the rule, and the reason they gave |
| Repeated nudge | "أهدى"، "لسه سريع"، "تمام" | the value where they settled, not the steps |
| Their own edit | they rewrote your caption | what changed between your text and theirs |
| Choice or rejection | picked B, deleted a scene | what not to do; ask why if unclear |
| Approval of something unusual | "المؤثرات كويسة جدا" | keep it at this level |

Keep their exact words and the date for each. Skip bugs, wrong facts, and details that belong to this one piece only.

## 2. Decide how wide the rule is

Ask: would a fresh session making a **different** piece get this wrong?

- No: skip it.
- Yes: write it at the level of the kind of thing, not the single item and not everything.

| Level | Example | Verdict |
|---|---|---|
| One item | "ريل الصلاحية مايبقاش برتقالي" | too narrow |
| A kind of thing | "ريلز فيسبوك: ممنوع خلفية برتقالي صريحة مالية الشاشة مع كلام كبير غامق" | write this |
| Everything | "ممنوع البرتقالي" | too wide |

Make it measurable: seconds, sizes, colour codes, word counts, "always" or "never". Take the numbers from the approved file when you can, and say so when you estimate.

Test it: would someone who reads only this rule make what the user wanted? If not, add the missing value or exception.

## 3. Check what is already saved

Look in project memory, the skill used for the work, and any brand or design file.

- Same rule already there: it did not work, so rewrite it stricter instead of adding a second one.
- It contradicts an older rule: show both with their dates. Recommend the newer one and let the user choose.

## 4. Choose where it goes

| The rule is about | Save it in |
|---|---|
| One kind of work that has a skill (videos, captions, pages) | that skill, as a proposed edit |
| This project only | project memory, in the document for that subject |
| One website or app | its `DESIGN.md`, with a line in `CLAUDE.md` or `AGENTS.md` that points to it |
| Everything they do | ask where they keep their general instructions |

If the rule can be checked by a command (video length, loudness, a banned colour, word count), add the check beside it. A check runs every time, and a sentence can be missed.

Where no memory or skill tool is available, give the approved rules as one short text to paste.

## 5. Show the list and stop

| # | قلت إيه | القاعدة | السبب | هتتحفظ فين |
|---|---|---|---|---|
| 1 | their words | the rule | theirs, or "تخمين" | place |

Under the table, only when there is something to say:
- **محتاج ردك:** guessed reasons and unclear cases, one line each with your recommendation.
- **تعارض:** the old rule, the new one, and which you would keep.
- **سيبته:** what you skipped and why.

End with: "قول «احفظ الكل» أو «احفظ 1 و3»."

If there were no taste corrections, say so in one line and stop.

## 6. Save

Save the approved rules only, each in this form, then say where they went:

```
- [القاعدة]
  السبب: [السبب]
  (التاريخ، "كلام المستخدم")
```

**"نضّف القواعد"** means: read the saved rules, propose merging duplicates, settling contradictions and tightening vague ones, then wait for approval in the same way.

---
The idea of turning corrections into rules is inspired by `learn-taste` in emilkowalski/skills (MIT). This text is written for content, video and design work.