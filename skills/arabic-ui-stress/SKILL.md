---
name: "arabic-ui-stress"
description: "Tests a page, dashboard or app screen with realistic hard Arabic data and RTL, then lists what breaks and the fix. Use on 'اختبر الواجهة', 'جرّب أسوأ بيانات', 'الموقع بيكسر مع العربي', 'RTL test', or before delivery."
---

# Arabic UI stress: الواجهة قدام بيانات حقيقية صعبة

Demo data is kind: short names, full fields, round numbers. Real customers are not. This skill feeds a screen the hardest data a real Arabic-speaking user could produce, shows what breaks, and gives the fix for each.

Reply in the user's language. It does not redesign the screen or judge its taste. Use `impeccable` or `unslop-anything` for that if they are installed.

## Rules

1. **Realistic only.** Every value is one a real user could enter, or the longest the system accepts. A string of 500 identical letters proves nothing.
2. **Change the data, not the design.** Put it in through the fixture, mock, props or a local test copy.
3. **Never touch live data.** No test records in a production database, and no real customers' details in the test set.
4. **Report before fixing**, unless the user asked for the fixes too.
5. **Say what you saw and what you inferred.** If you could not render the screen, say the findings come from reading the code.

## 1. List what the screen shows

For each value: where it comes from, its limit, and whether it can be empty. Include what people forget: counts, dates, badges, button labels, avatars, error messages and the length of the list. "No limit found" is a finding.

## 2. Build the hard data

Use every row that applies. Spread them over the first few records instead of loading one record with all of them.

| Field | Try | What it catches |
|---|---|---|
| Name | `عبد الرحمن محمد عبد العزيز الشرقاوي`, `مي`, `Nour الدين` | overflow, one short word, mixed direction |
| Initials | a name starting with `عبد` or `ال` | meaningless avatar letters |
| Email | `customer.service.department@very-long-company-name.example.com` | no place to break the line, wrong side in RTL |
| Phone | `+20 100 000 0000` inside Arabic text | plus sign and digit groups change place |
| Amount | `1,250,000.50 ج.م`, `0`, `-350` | currency and minus sign on the wrong side |
| Digits | `١٢٣٤` typed into a number field, and `1234` | rejected input, search that misses |
| Counts | 0, 1, 2, 3, 11, 100 | Arabic plurals: مفيش، طلب واحد، طلبين، 3 طلبات، 11 طلب |
| Date and time | a month name, `12:30 ص`, a range | order of a range reversed |
| Order code | `INV-2026/0045` in an Arabic sentence | the parts swap places |
| Address | three lines with a landmark | card height, cut text |
| Search | `أحمد` / `احمد`, `فاطمة` / `فاطمه`, `علي` / `على`, with and without tashkeel | results that miss the person |
| Text | tashkeel, `لا`, a long word with ـــ | letters cut at top or bottom, letters separated |
| Button | the longest real label, in Arabic and English | fixed-width buttons |
| Missing | no photo, no phone, no notes | empty lines, `null`, a stray dash |
| List | empty, one item, 1,000 items | no empty state, slow scrolling |

## 3. View it

Show the normal data and the hard data at the real container width, then at 360px and at a wide desktop. Repeat with text at 200%, and in dark mode if the product has one. Take a screenshot of each when a browser is available.

If you add a switch between the two sets, keep it in development only.

## 4. Common causes and fixes

| You see | Usual fix |
|---|---|
| Page or component not mirrored | `dir="rtl"` and `lang="ar"` on the root |
| Padding or icon on the wrong side | logical properties: `margin-inline-start`, `inset-inline-end`, `text-align: start` |
| Phone, code or email jumbled in Arabic text | wrap it in `<bdi>` or `<span dir="ltr">` |
| User text with the wrong direction | `dir="auto"` on that element |
| Back or next arrow points the wrong way | mirror direction arrows only, never logos, clocks or play buttons |
| Letters separated or stretched | no `letter-spacing` on Arabic |
| Tops or bottoms of letters cut | larger `line-height` (start at 1.6), no tight `overflow: hidden` |
| Different font for Arabic | a font with Arabic glyphs in the stack, and check the bold weight exists |
| Text pushes the button off the row | `min-width: 0` on the text, `flex-shrink: 0` on the button and avatar |
| Long email leaves the card | `overflow-wrap: anywhere` |
| Wrong plural | `Intl.PluralRules('ar')`, with the wording for each form written by hand in the product's dialect |
| Raw or uneven numbers | `Intl.NumberFormat`, one choice of digits for the whole product |
| Search misses names | normalise أ إ آ ا, ى ي, ة ه, tashkeel and ٠-٩ on both sides, in search only and never in the stored name |

Wrap names and titles. Shorten secondary text and give a way to read all of it. Never cut amounts, dates or phone numbers.

## 5. Report

| # | الخطورة | المكان | البيانات | حصل إيه | الحل |
|---|---|---|---|---|---|

Order by severity: **مكسور** (cannot read or press it, or it shows wrong data), **شكله وحش** (readable but clearly wrong), **هش** (fine now, one step from breaking). Give file and line when you have the code.

Then, briefly: decisions that need the user, with your recommendation, and what held up well. End with: "قول «صلّح الكل» أو «صلّح 1 و3»."

After fixing, view the hard data **and** the normal data again, and confirm each fix.

---
The worst-case-data idea is inspired by `break-ui` in emilkowalski/skills (MIT). The Arabic and RTL cases and this text are our own.