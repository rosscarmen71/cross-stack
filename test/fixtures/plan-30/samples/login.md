---
date: 2026-12-09
request: How should people log in to my recipe app? My idea is passwords with at least 6 characters.
output-types: best-practice, answer
scope: narrow
caller: you
---

## Part 1 (narrow): How people should log in to a recipe app
**TL;DR** Passkeys, with an emailed sign-in link as a backup, are what I would follow, though passwords are still more common. If you keep passwords, the official minimum is 8 characters, not 6.

### best-practice

Overall: Passwords are a fair choice, but raise the minimum from 6 to 8 characters, and consider passkeys first.

#### What it would follow
Passkeys, with an emailed sign-in link as a backup. There is no password to steal, reuse or forget, and the big platform makers now push them (F1, F2). Passwords are still more common, since most apps ask for one (F5). Being common is not a good enough reason on its own, so I would follow the recommended way.

#### What is mostly agreed
**F3** · high: Never store a password as it was typed. Store a hash, a scrambled version that cannot be turned back.
  _Why high: a primary source and a practitioner source agree._
  - [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) · primary · 2025-03
  - [Troy Hunt: Passwords evolved](https://www.troyhunt.com/passwords-evolved-authentication-guidance-for-the-modern-era/) · practitioner · 2017-07 ⚠ stale
  Your idea: "passwords" → Matches. Storing them hashed is what [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) describes.
**F4** · high: Slow down wrong guesses. After a few wrong tries, make people wait before the next one.
  _Why high: two independent primary sources agree._
  - [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html) · primary · 2024-08
  - [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) · primary · 2025-01

#### Where people disagree: Passkeys or passwords?
**Camp 1: Passkeys first**
```drawing steps
Tap "Sign in" -> Fingerprint -> Signed in
```
- How it works: The phone or laptop keeps a secret key. The app checks it whenever you unlock with your fingerprint or face, so nothing is typed.
- Why they do it: Most account break-ins start with a stolen or reused password, and with no password there is nothing to steal (F1, F2).
- Good when · bad when: Good when people use their own phones. Bad on shared kitchen tablets and old devices without a fingerprint sensor.
- What the other camp says: People do not understand passkeys yet, and get stuck when they change phones.
- How common: Growing, but still a minority of apps (F5).
- How good its reasons are: Strong. Two platform makers and a standards group back it with measured break-in numbers (F1, F2).
- Read first: [passkeys.dev: Get started](https://passkeys.dev/docs/intro/what-are-passkeys/) · primary · 2025-02, then [Google: Passkeys for developers](https://developers.google.com/identity/passkeys) · primary · 2024-10

**Camp 2: Passwords, done well**
```drawing steps
Type email -> Type password -> Signed in
```
- How it works: People choose a password. The app keeps only a hash of it and compares against that.
- Why they do it: Everyone knows how it works, it works on every device, and password managers fill it in (F5).
- Good when · bad when: Good on shared devices and for people who are not at ease with new technology. Bad because people reuse passwords, which leak from other sites.
- What the other camp says: Every password is one leak away from being someone else's.
- How common: Most apps today (F5).
- How good its reasons are: Fair. The reasons are real, but they rest on habit more than on measured results.
- Read first: [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) · primary · 2025-01

  Your idea: "passwords" → People disagree. It is closest to Camp 2. Passwords done well are a fair choice, especially on a shared kitchen tablet.

**F1** · high: Passkeys remove the password that phishing and reuse attacks steal.
  _Why high: two independent primary sources agree._
  - [passkeys.dev: Get started](https://passkeys.dev/docs/intro/what-are-passkeys/) · primary · 2025-02
  - [Google: Passkeys for developers](https://developers.google.com/identity/passkeys) · primary · 2024-10
**F2** · medium: Platform makers now offer passkeys by default on new phones.
  _Why medium: the maker's own statement, confirmed by one other maker._
  - [Apple: Supporting passkeys](https://developer.apple.com/documentation/authenticationservices/supporting-passkeys) · primary · 2023-06
  - [Google: Passkeys for developers](https://developers.google.com/identity/passkeys) · primary · 2024-10
**F5** · medium: Most apps still sign people in with a password.
  _Why medium: practitioner surveys only._
  - [Stack Overflow thread: Are passkeys ready?](https://stackoverflow.com/questions/74932093) · forum · 2024-05

Where it looked for people who disagree: security forums, two developer surveys, and the help pages of five recipe apps.

#### Official rules (kept apart from advice)
**F6** · high: NIST SP 800-63B, revision 4: if you use passwords, require at least 8 characters (SHOULD), allow at least 64, and do not force odd character mixes.
  _Why high: the standard itself._
  - [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html) · primary · 2024-08
  Your idea: "at least 6 characters" → Change it. It is below the official minimum of 8, and the reason behind it, that short passwords are guessed quickly, is true for your app too.

**What this means for your decision**: Build passkeys with an emailed link as backup, or keep passwords with a minimum of 8 characters. It rests on F1, F2 and F6.

## Part 2 (narrow): How long people should stay signed in
**TL;DR** Either 30 days or until they sign out is fine for a recipe app. Picking either changes little.

### best-practice

#### What it would follow
Keep people signed in until they sign out, since a recipe app holds nothing sensitive (F7).

#### What is mostly agreed
**F7** · medium: Low-risk apps can keep people signed in for a long time.
  _Why medium: one primary source._
  - [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) · primary · 2025-02

Smaller disagreement, one line: 30 days or until they sign out. Either is fine for a recipe app, because nothing in it is sensitive. [The two camps, in short](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
Where it looked for people who disagree: the OWASP pages and three developer forums.

#### Official rules (kept apart from advice)
No official rule covers how long a recipe app keeps people signed in.

**What this means for your decision**: Keep people signed in until they sign out. It rests on F7.

## Part 3 (narrow): What to do after wrong passwords
**TL;DR** Make people wait a little longer after each wrong try. Never lock the account for good.

### answer

**Answer:** Slow down wrong guesses by adding a wait after each failed try. Do not lock the account for good.

Evidence:
**F8** · high: The standard asks apps to limit failed tries, not to lock accounts for good.
  _Why high: the standard and a primary guide agree._
  - [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html) · primary · 2024-08
  - [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) · primary · 2025-01

Confidence: high. It would change if the app held payment details.

**What this means for your decision**: Add a growing wait after wrong tries. It rests on F8.
