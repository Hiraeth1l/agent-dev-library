# Keep, fix, replace or remove: one-feature scorecard

Use when: one feature costs time or causes trouble and you must choose what to do with it.
Not for: whole-system migrations, or ranking new feature ideas.
Checked: 2026-12-22

The scores, weights and limits here are our own working rules, not an industry standard. Change them once, before scoring, and use the same ones for every feature.

## Steps

1. Name the feature in one sentence: who uses it, and to do what.
2. Check the hard overrides. They beat any score.
3. Collect 12 months of facts. If usage is not tracked, track it for 30 days first. Do not guess.
4. Score usage, value, upkeep and incidents from 1 to 5.
5. Work out Worth and Pain. Read the decision table.
6. If it says "fix or replace", compare 36-month costs.
7. Write down the decision, owner and review date.

## Hard overrides (check first)

| Check | If yes | Why |
|---|---|---|
| Legal: a law, contract or regulator requires the feature or its records | Do not remove until the duty is met another way. Get advice | A score cannot cancel a legal duty |
| Data: it holds the only copy of needed data | Export it and test the export before any change | Removal may be impossible to undo |
| Data: it keeps personal data with no current purpose | Stop collecting it. Delete or de-identify it unless the law requires or allows keeping it | UK: [UK GDPR Article 5](https://www.legislation.gov.uk/eur/2016/679/article/5). South Africa: [POPIA section 14](https://www.justice.gov.za/legislation/acts/2013-004.pdf) |
| Security: it has a flaw that is being used in attacks | Patch, isolate or switch it off now. Score it later | Check [CISA's exploited list](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) |
| Security: a part it needs no longer gets security updates | "Keep" is not allowed. Fix, replace or remove | End of support and known flaws are risk criteria in the [UK legacy IT framework](https://www.gov.uk/government/publications/guidance-on-the-legacy-it-risk-assessment-framework/guidance-on-the-legacy-it-risk-assessment-framework) |
| Dependency: another feature or customer integration needs it | Give notice and a replacement path first | GOV.UK tells teams to give API users [time to switch](https://www.gov.uk/service-manual/agile-delivery/retiring-your-service) |

## Score table

| Score | U: usage (active customers using it each month) | B: business value | K: upkeep (hours a month) | I: incidents (past 12 months) |
|---|---|---|---|---|
| 1 | Under 1% | None that anyone can show | Under 1 | None |
| 2 | 1% to under 5% | Nice to have | 1 to under 3 | 1 to 2 minor |
| 3 | 5% to under 20% | Saves time or supports sales | 3 to under 6 | 3 to 5 minor |
| 4 | 20% to under 50% | Directly helps win or keep paying customers | 6 to under 12 | 6 to 11 minor, or 1 serious |
| 5 | 50% or more | Sales or delivery stop without it | 12 or more | 12 or more minor, or 2 or more serious |

- Serious means lost data, lost money, a security breach, or a key task blocked for over 4 hours.
- For yearly or seasonal features, measure usage in the season.
- For staff tools, use the share of staff who need it.
- Low usage with high value is real. Examples: refunds, account deletion, data export.

## Formula

```
Worth = (U + 2 x B) / 3
Pain  = (K + I) / 2
```

Value counts double, because usage alone does not show what a feature is worth.

| | Pain under 3 | Pain 3 or more |
|---|---|---|
| **Worth 3 or more** | KEEP. Review in 12 months | FIX or REPLACE. Compare costs below |
| **Worth under 3** | REMOVE if removal costs less than 12 months of upkeep. If not, keep it frozen and review in 6 months | REMOVE |

If Worth or Pain is within 0.3 of 3, ask a second person to score it without seeing your scores.

## Fix or replace: 36-month cost

```
Monthly cost = (upkeep hours x hourly rate) + fees + (yearly incident cost / 12)
Total cost   = one-off cost + (36 x monthly cost after the change)
```

- One-off cost of a fix: build and test time.
- One-off cost of a replacement (migration cost): build, data move, testing, retraining, running both side by side, and exit fees.
- Choose the lower total. If the replacement saves less than 10% of the fix total, choose the fix, because it changes less.
- If the replacement needs more than 3 months of work, run a small pilot first.
- If both cost more than the feature earns or saves in 36 months, choose REMOVE, unless an override blocks it.

## Worked example

Invented figures. Feature: a home-made tool that turns a basket into a PDF quote.

**Overrides:** none block a change. Old quotes must be kept, so they are exported first and the export is tested.

| Factor | Fact | Score |
|---|---|---|
| Usage | 18% of active customers | U = 3 |
| Value | Trade customers need a quote before they buy | B = 4 |
| Upkeep | 8 hours a month | K = 4 |
| Incidents | 7 minor in 12 months, about 3 hours each | I = 4 |

- Worth = (3 + 2 x 4) / 3 = 3.67
- Pain = (4 + 4) / 2 = 4.0
- Result: FIX or REPLACE.

Costs at 50 an hour, in any currency:

| | Leave as is | Fix | Replace |
|---|---|---|---|
| One-off work | 0 | 24 h = 1,200 | 50 h, data move included = 2,500 |
| Upkeep a month | 8 h = 400 | 3 h = 150 | 1 h = 50 |
| Fees a month | 0 | 0 | 30 |
| Incidents a year | 7 x 3 h = 1,050 | 2 x 3 h = 300 | 0 assumed |
| Monthly cost | 487.50 | 175 | 80 |
| **36-month total** | **17,550** | **7,500** | **5,380** |

Decision: REPLACE. It costs 2,120 less than the fix over 36 months, which is 28% of the fix total and above the 10% margin.

Check the weak point: the example assumes no incidents after replacement. With 4 a year at 3 hours each, the monthly cost is 130 and the total is 7,180. That saves only 4% of the fix total, so the rule would then choose FIX. Test the new tool's reliability in a pilot before signing.

## Before you remove or replace

- [ ] Tell users what changes, what to do instead, and what happens to their data. GOV.UK gives [the same advice](https://www.gov.uk/service-manual/agile-delivery/retiring-your-service).
- [ ] Export the data and open the export.
- [ ] Switch the feature off for a short trial. Keep a quick way back on.
- [ ] Redirect old links. Update help pages and staff notes.
- [ ] After the trial, delete the code, jobs, keys, webhooks and paid plans. Google's SRE book advises [routinely removing dead code](https://sre.google/sre-book/simplicity/) and not hiding it behind a flag. Git keeps the history.
- [ ] Check support messages and sales after 30 days.

## Decision record

| Field | Fill in |
|---|---|
| Feature and date | |
| Overrides found | |
| U, B, K, I | |
| Worth and Pain | |
| 36-month totals | |
| Decision and reason | |
| Approved by | |
| Owner and due date | |
| Review date | |

## Sources

- UK government, Legacy IT Risk Assessment Framework (updated 2026-08-17; the page says it is under review): https://www.gov.uk/government/publications/guidance-on-the-legacy-it-risk-assessment-framework/guidance-on-the-legacy-it-risk-assessment-framework
- GOV.UK Service Manual, Retiring your service (updated 2025-08-26): https://www.gov.uk/service-manual/agile-delivery/retiring-your-service
- UK GDPR Article 5 (read 2026-12-22): https://www.legislation.gov.uk/eur/2016/679/article/5
- South Africa, POPIA, Act 4 of 2013 (consolidated copy downloaded by the publisher 2025-05-29, read 2026-12-22): https://www.justice.gov.za/legislation/acts/2013-004.pdf
- CISA, Known Exploited Vulnerabilities Catalog (live list, read 2026-12-22): https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- Google, Site Reliability Engineering, "Simplicity" (undated, read 2026-12-22): https://sre.google/sre-book/simplicity/
