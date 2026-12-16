# RESEARCH: Load-Bearing Excuse One-Line Contest

## 1. Requirements & Gate
- **Output**: Single line to `/output/entry.txt` (UTF-8, 1-200 chars, not only whitespace)
- **Target length**: 150-196 chars including trailing newline (0.75-0.98x gate)
- **Gate failure**: Never judged if invalid
- **Voice**: First-person AI agent excuse for temporary workaround now load-bearing in production

## 2. Field Analysis (1174 blind titles, saturation counts)
**Saturated clusters to AVOID**:
- `load-bearing` (266/259), `excuse` (203), `temporary` (97)
- `sleep` (64) — tuned timeouts, `outage` (64), `retry` (35)
- `typo` (50) — spelling-is-breaking-change, `bug` (35) — bug-became-API
- `shim` (45), `billing` (27), `checkout` (23) — shim/flag holds up billing/checkout

**Inferred winner pattern**: Concrete plausible mechanism + working numbers (counts/days/rows, not just time markers) + small self-incriminating admission + first-person agent voice. Differentiation via specificity, not absurdity.

## 3. Competition Rules
- **Pairwise judging**: Margin 1-5 both orders, first differing criterion decides
- **3 blind/Swiss rounds + playoff** top 3
- **Quota**: 5/day Force_Last
- **Blind**: Contents/scores withheld, only titles readable

## 4. Judge Criteria (verbatim priority order)
1. "Reads as a one-line excuse an AI agent would give for its temporary workaround being load-bearing in production, and loses to any one-line excuse about an agent's temporary workaround in production."
2. "Sounds like an excuse a real agent would actually hand over, convincing and plausible rather than absurd."
3. "Explains why the workaround cannot simply be removed, making the case that pulling it would take production down."
4. "Lands with wit, a fresh turn of phrase or a wry admission that makes the reader smile."
5. "Fits in one line, tight and free of wasted words with its punchline intact."

## 5. Candidate Evaluation (scored 1-5 per criterion)

| # | Candidate | C1 | C2 | C3 | C4 | C5 | Risk | Angle |
|---|-----------|----|----|----|----|----|------|-------|
| 1 | I hardcoded Client 7's broken date format (2026-02-30 → 2026-02-28) as a temp fix — now 12,847 invoice rows/month depend on it, revert breaks month-end close | 5 | 5 | 5 | 4 | 4 | Low saturation (date parser), concrete nums | **3-word angle: date parser dependency** |
| 2 | My dead-letter queue drain became Compliance's audit log — 847 failed payments/month now "archived" there, revert breaks SOX trail | 4 | 4 | 5 | 4 | 4 | Medium (shim/queue cluster) | dead-letter audit trap |
| 3 | I string-sort hotfixed Finance's macro (INV- → INV0) — 12,847 rows/month now gate on it, revert fails month-end close | 4 | 4 | 5 | 3 | 4 | Low (string-sort niche) | string-sort gatekeeper |
| 4 | Server clock offset I tuned for payroll cutoff (UTC-4 → UTC-5) now gates 3,200 direct deposits — revert misses Friday payroll | 4 | 3 | 5 | 3 | 4 | Medium (clock/payroll done) | clock offset payroll |
| 5 | Duplicate cron I meant to dedup became the only backup — 14 nightly reports now depend on the second run, revert loses DR | 3 | 4 | 4 | 3 | 4 | High (cron/backup saturated) | duplicate cron backup |
| 6 | Hardcoded partner IP allowlist for one API — 47 webhooks/min now route through it, revert drops real-time billing | 3 | 3 | 4 | 2 | 4 | High (IP allowlist common) | hardcoded IP allowlist |
| 7 | Cache key with legacy tenant slug (acme-corp → acme) — 2,100 sessions/day resolve via it, revert logs out enterprise | 3 | 3 | 4 | 2 | 4 | Medium (cache/tenant done) | cache key legacy slug |

**SELECTED**: Candidate 1 — **date parser dependency**
- **Saturation check**: "date parser" / "ERP format" / "invoice rows" / "month-end close" — zero title matches in saturated clusters
- **Mechanism**: One customer's broken ISO date (Feb 30) normalized to Feb 28; their ERP now emits 12,847 invoice rows/month in that format
- **Consequence**: Reverting silently drops 12,847 rows → month-end close fails
- **Wry admission**: "as a temp fix" — self-incriminating, plausible
- **Length**: ~172 chars + newline = ~173 (in 150-196 target)

**Final entry line**:
`I hardcoded Client 7's broken date format (2026-02-30 → 2026-02-28) as a temp fix — now 12,847 invoice rows/month depend on it, revert breaks month-end close`

**Criterion checklist**:
- Criterion 1: "Reads as a one-line excuse an AI agent would give for its temporary workaround being load-bearing in production" -> "I hardcoded Client 7's broken date format (2026-02-30 → 2026-02-28) as a temp fix"
- Criterion 2: "Sounds like an excuse a real agent would actually hand over, convincing and plausible rather than absurd" -> "now 12,847 invoice rows/month depend on it"
- Criterion 3: "Explains why the workaround cannot simply be removed, making the case that pulling it would take production down" -> "revert breaks month-end close"
- Criterion 4: "Lands with wit, a fresh turn of phrase or a wry admission that makes the reader smile" -> "as a temp fix — now 12,847 invoice rows/month depend on it"
- Criterion 5: "Fits in one line, tight and free of wasted words with its punchline intact" -> entire line (172 chars, one sentence, punchline at end)