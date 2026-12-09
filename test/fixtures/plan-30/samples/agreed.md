---
date: 2026-12-09
request: Should recipes use metric everywhere?
output-types: best-practice
scope: narrow
caller: you
---

## Part 1 (narrow): Whether recipes should use metric everywhere
**TL;DR** Nearly everyone agrees: store metric amounts, and show each reader the units they are used to. No real second camp was found.

### best-practice

#### Nearly everyone agrees
**Store metric, show what each reader is used to**
```drawing before-after
before: 240 g stored as "1 cup"
after: 240 g stored, shown as "1 cup" in the US
```
- How it works: Every amount is stored in grams and millilitres, and shown in cups or ounces to people who use those.
- Why they do it: One true amount means scaling and converting never drift (F1, F2).
- Good when · bad when: Good always, for a recipe app. Bad for "a pinch" and "1 egg", which do not convert, so they are kept as written.
- What the other camp says: There is no real other camp. The only pushback is that cups are friendlier, which is about showing cups, not storing them.
- How common: Most large recipe sites (F2).
- How good its reasons are: Strong. Weighing gives the same result every time, which measured tests show (F1).
- Read first: [Serious Eats: Why you should weigh your ingredients](https://www.seriouseats.com/why-you-should-weigh-your-ingredients) · practitioner · 2024-04

**F1** · high: Weighing ingredients gives the same result every time, while cups vary.
  _Why high: two independent sources with measured tests._
  - [Serious Eats: Why you should weigh your ingredients](https://www.seriouseats.com/why-you-should-weigh-your-ingredients) · practitioner · 2024-04
  - [King Arthur Baking: Ingredient weight chart](https://www.kingarthurbaking.com/learn/ingredient-weight-chart) · practitioner · 2025-01
**F2** · medium: Large recipe sites store one unit and convert on display.
  _Why medium: practitioner sources only._
  - [NYT Cooking: Measurement settings](https://help.nytimes.com/hc/en-us/articles/cooking-units) · practitioner · 2024-07
  - [BBC Good Food: Conversion guide](https://www.bbcgoodfood.com/howto/guide/kitchen-conversion-guide) · practitioner · 2023-11

Where it looked for people who disagree: recipe-site forums, two US cooking magazines, and developer threads.

#### Official rules (kept apart from advice)
**F3** · high: The International System of Units, 9th edition: the kilogram and the litre-based units are the official ones (SHOULD, for trade).
  _Why high: the standard itself._
  - [BIPM: The SI Brochure](https://www.bipm.org/en/publications/si-brochure) · primary · 2019-05 ⚠ stale

**What this means for your decision**: Store grams and millilitres, and convert when you show them. It rests on F1 and F2.
