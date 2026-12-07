## Part 1 (narrow): HTTPS or plain HTTP for a web app
**TL;DR** There is one school, and it is consensus: serve every page over HTTPS, with TLS 1.2 or newer. No competing camp was found.

### standards
Kind: CONSENSUS · Level: decision

#### Schools of thought: One school, consensus
| School | Who | Holds when | Status | Confidence | Sources · newest |
|---|---|---|---|---|---|
| HTTPS everywhere (F1) | browser makers, OWASP, hosting teams | always | Dominant | high | 3 · 2026-04 |

**HTTPS everywhere** · F1 · Dominant · high
Every source says a web app should send all its traffic over HTTPS. Browser makers, OWASP and hosting teams agree because anyone on the same network can read or change plain HTTP, such as a login form on café Wi-Fi. It holds always, including for pages with no login. Searched for a competing camp in standards bodies, browser docs, OWASP and practitioner blogs: none found.
_Why high: three independent sources agree, two of them primary, none stale._
- [Browser docs on secure pages](https://example.com/browser-docs) · primary (official docs) · 2026-04
- [OWASP transport guidance](https://example.com/owasp) · primary (official docs) · 2025-08
- [Moving every site to HTTPS](https://example.com/https-blog) · practitioner (eng blog) · 2025-01

#### Formal standards
| Standard | Body | Type | MUST | SHOULD |
|---|---|---|---|---|
| RFC 9325 (F2) | IETF, BCP 195 | formal | MUST support TLS 1.2; MUST NOT negotiate TLS 1.0 or 1.1 | SHOULD support TLS 1.3 |

**RFC 9325 (IETF, BCP 195), formal** · F2 · medium
This is the IETF's formal advice on using TLS safely. Two parts are requirements: servers MUST support TLS 1.2, and MUST NOT negotiate TLS 1.0 or 1.1. One part is a recommendation: they SHOULD support TLS 1.3.
_Why medium: one primary source. It is still in force, so its age doesn't count against it._
- [RFC 9325](https://www.rfc-editor.org/rfc/rfc9325) · primary (standard body) · 2022-11

Covered? partly: F2 covers which TLS versions to use. Whether to use HTTPS at all rests on F1.

#### What would change this
- A newer IETF document that replaces RFC 9325 would change the TLS versions, not the advice to use HTTPS.

**What this means for your decision**: Use HTTPS on every page, because every source found agrees. It rests on F1; F2 is single-source context only.

_Camp Challenger found no missed camp_
