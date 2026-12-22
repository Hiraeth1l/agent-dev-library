# Business continuity plan: small business template

Use when: a business depends on a few suppliers, platforms or people and needs a plan for losing one of them.
Not for: technical restore steps (use managed-stack-recovery.md), emergency evacuation, or ISO certification.
Checked: 2026-12-22

Not legal advice. Example rows are invented. Replace them.

## Words to know

| Term | Plain meaning | Source |
|---|---|---|
| Business continuity | Being able to keep delivering at a pre-agreed level, within acceptable timeframes, during a disruption | [BSI on ISO 22301](https://www.bsigroup.com/en-GB/products-and-services/standards/iso-22301-business-continuity-management/) |
| Business impact analysis (BIA) | A list of key activities, what a stoppage does to them, and what they need to restart | [UK government toolkit](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/137994/Business_Continuity_Managment_Toolkit.pdf), p. 6 |
| Maximum tolerable downtime (MTD) | How long an activity can stop before it causes significant harm. The UK toolkit calls it MTPD and ties it to the survival of the business | [NIST glossary](https://csrc.nist.gov/glossary/term/maximum_tolerable_downtime); UK toolkit, p. 6 |
| Recovery time objective (RTO) | The time by which you aim to be running again. Set it shorter than the MTD, with a margin | UK toolkit, p. 6 |
| Recovery point objective (RPO) | How much recent data you can afford to lose, measured in time | Used in vendor docs, for example [Supabase](https://supabase.com/docs/guides/platform/backups) |

## Steps

1. Name one plan owner and one deputy.
2. List what you sell and the activities behind it.
3. Fill in the dependency list. Mark every single point of failure.
4. Fill in the impact table. Set the MTD first, then the RTO.
5. Fill in the key-person table.
6. Write one response card for each dependency whose loss would break an MTD.
7. Put the plan where you can reach it without your main systems. Queensland's government suggests [a paper copy on site or a cloud copy](https://www.business.qld.gov.au/running-business/risk/continuity-plan).
8. Test it, log the gaps, fix them, and set the next test date.

An agent can draft steps 2 to 6 from invoices, bank feeds and account lists. The owner must confirm every MTD.

## 1. Plan details

| Field | Fill in |
|---|---|
| Plan owner and deputy | |
| Who can start the plan | |
| Version and date | |
| Where copies are kept | |
| Next test and next review | |

## 2. Dependency list

Include anything whose loss would stop a sale, a delivery, a payment or a customer reply.

| Type | Dependency | Used for | Only one? | Who holds access | Contract or notice period | Fallback ready? |
|---|---|---|---|---|---|---|
| Supplier | Main stock supplier (example) | 70% of orders | Yes | Buyer | 30 days | No |
| Platform | Payment provider (example) | Online sales | Yes | Owner | None | Second provider approved |
| Account | Domain registrar (example) | Website and email | Yes | Owner only | Yearly renewal | No |
| Person | Bookkeeper (example) | Payroll, tax | Yes | - | 1 month | No |
| Premises or utility | | | | | | |

Often missed: domain names, sign-in email, the phone that receives codes, app store accounts, ad accounts, social pages, messaging numbers, and the card that pays for it all.

For every account, record:
- the legal owner (business or person)
- a second administrator
- where recovery codes are kept, never the codes themselves
- how to export the data, and the date of the last export

## 3. Business impact table

Score impact from 0 (none) to 4 (business may not survive). The UK toolkit uses the same four time bands (p. 6). Choose a limit; the examples use 3. The MTD must end no later than the first band whose score reaches it.

| Activity | First 24 h | 24 to 48 h | Up to 1 week | Up to 2 weeks | MTD | RTO | RPO | Needs |
|---|---|---|---|---|---|---|---|---|
| Take online orders (example) | 2 | 3 | 4 | 4 | 48 h | 24 h | 1 h | Website, payments, stock data |
| Pay staff (example) | 0 | 1 | 3 | 4 | 5 days | 3 days | 1 day | Bookkeeper, bank access |
| Answer customers (example) | 1 | 2 | 3 | 4 | 3 days | 1 day | 1 day | Email, phone |

Rules:
- Count lost sales, extra costs, penalties and lost customers. Ready.gov lists [effects to consider](https://www.ready.gov/business/planning/impact-analysis).
- Check timing. A stoppage in peak season costs more ([Ready.gov](https://www.ready.gov/business/planning/impact-analysis)). Record a peak MTD if it differs.
- An activity cannot recover before the things it needs. Each dependency's RTO must be shorter than the activity's RTO.
- Restore the activities with the greatest impact first ([Ready.gov](https://www.ready.gov/business/planning/impact-analysis)).

## 4. Key-person risk

Score each question 0 (no) or 1 (yes).

| Question | Person A | Person B |
|---|---|---|
| Only they can do a task with an MTD under 1 week | | |
| Only they hold an account, key, signature or licence | | |
| The task has no written steps | | |
| Nobody else has done the task in the past 6 months | | |
| Key customers or suppliers deal only with them | | |
| **Total** | | |

| Total | Action (our suggested limits) |
|---|---|
| 0 to 1 | Review once a year |
| 2 to 3 | Write the steps and train a deputy within 60 days |
| 4 to 5 | Add a second account holder this week. Write the steps and do a handover test within 30 days |

The UK toolkit suggests multi-skill and cross-training as staff strategies ([toolkit](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/137994/Business_Continuity_Managment_Toolkit.pdf), strategy section). For the owner, also ask a lawyer or bank who may sign and pay if the owner cannot.

## 5. Response card

Make one card per serious dependency. Keep it to one page.

| Field | Example |
|---|---|
| Dependency | Payment provider |
| Trigger (a fact, not a feeling) | Checkout fails for 30 minutes, or the account is suspended |
| Who decides, and deputy | Owner; operations lead |
| First hour | Check the status page. Pause ads. Put a notice on the checkout page |
| Fallback | Switch to the second provider; offer bank transfer |
| Fallback limits | No saved cards. Fees may differ |
| Time to switch | 2 hours, tested on (date) |
| Who to tell, and how | Staff by phone; customers by website notice |
| Back to normal when | 24 hours of clean payments, and all orders matched |
| Card owner | Operations lead |

Common fallbacks:

| Loss | Fallback to prepare |
|---|---|
| Supplier | Second approved supplier, safety stock, agreed substitute product |
| Platform or account | Second administrator, regular export, alternative provider already set up |
| Person | Written steps, trained deputy, on-call contractor |
| Data | Separate backup with a tested restore |
| Premises or power | Remote work, mobile data, alternative pick-up point |

## 6. Personal data

Losing or being unable to reach personal data can also be a legal matter.
- UK: organisations must use measures suited to the risk. These include, as appropriate, the ability to restore access to personal data in a timely way ([UK GDPR Article 32](https://www.legislation.gov.uk/eur/2016/679/article/32)).
- South Africa: reasonable measures must prevent loss of, damage to or unauthorised destruction of personal information ([POPIA section 19](https://www.justice.gov.za/legislation/acts/2013-004.pdf)).
- UK breach report: tell the regulator without undue delay and, where feasible, within 72 hours of becoming aware, unless a risk to people is unlikely ([UK GDPR Article 33](https://www.legislation.gov.uk/eur/2016/679/article/33)).
- South Africa breach report: if there are reasonable grounds to believe an unauthorised person accessed or acquired the data, tell the Regulator and the people affected as soon as reasonably possible ([POPIA section 22](https://www.justice.gov.za/legislation/acts/2013-004.pdf)). Report through the [eServices portal](https://inforegulator.org.za/2025/08/19/fact-sheet-handling-of-security-compromises/).
- Elsewhere: check the local regulator. Put each contact and deadline in the plan.

## 7. Test schedule

The UK toolkit suggests exercising plans at least once a year, and says a table-top exercise is likely the most efficient option for small and medium organisations ([toolkit](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/137994/Business_Continuity_Managment_Toolkit.pdf), exercising section). The faster rhythm below is our suggestion.

| Test | How often | Pass means | Owner | Last done | Result |
|---|---|---|---|---|---|
| Call the contact list | Every 6 months | Everyone reached | | | |
| Second administrator signs in to each key account | Every 3 months | No help from the main holder | | | |
| Restore data from backup | Every 3 months | Inside RTO and RPO | | | |
| Deputy does a key person's task | Every 6 months | Done from written steps only | | | |
| Switch to a fallback supplier or platform | Yearly | One real, small order completed | | | |
| Table-top: talk through one bad day | Yearly | Decisions made, gaps logged | | | |

Also test after a new supplier, a new system, a key staff change or a real incident. The UK toolkit names organisational, staff and environment changes, and lessons learned, as reasons to update the plan.

After each test, record: date, scenario, what failed, fix, owner, due date.

## Finished when

- [ ] Every activity has an MTD, RTO and RPO approved by the owner.
- [ ] Every "only one" dependency has a fallback, or a signed note accepting the risk.
- [ ] No key account has a single administrator.
- [ ] Every card has a trigger, a decision maker and a deputy.
- [ ] One restore and one table-top test have been done, with dates.

## Limits of this template

- The ISO 22301 text is paid and was not read. This template uses its general ideas through BSI and government guidance. It does not show compliance.
- ISO 22301:2019 with Amendment 1:2024 is the current edition. ISO marks it "to be revised" and lists a committee draft as its replacement ([ISO](https://committee.iso.org/standard/75106.html), read 2026-12-22).
- The UK toolkit is old. It cites BS 25999 from 2006. Its method still fits, but some links and contacts in it may not work.

## Sources

- UK government, Business Continuity Management Toolkit (undated; cites BS 25999-1:2006): https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/137994/Business_Continuity_Managment_Toolkit.pdf
- Ready.gov, Business Impact Analysis (updated 2026-03-25): https://www.ready.gov/business/planning/impact-analysis
- Queensland Government, continuity planning (updated 2026-07-29): https://www.business.qld.gov.au/running-business/risk/continuity-plan
- NIST glossary, from SP 800-34 Rev. 1 (2010): https://csrc.nist.gov/glossary/term/maximum_tolerable_downtime
- BSI, ISO 22301 overview (undated, read 2026-12-22): https://www.bsigroup.com/en-GB/products-and-services/standards/iso-22301-business-continuity-management/
- UK GDPR Articles 32 and 33 (read 2026-12-22): https://www.legislation.gov.uk/eur/2016/679/article/32 and https://www.legislation.gov.uk/eur/2016/679/article/33
- South Africa, POPIA, Act 4 of 2013 (consolidated copy downloaded by the publisher 2025-05-29, read 2026-12-22): https://www.justice.gov.za/legislation/acts/2013-004.pdf
- Supabase, Database Backups (2026-11-12): https://supabase.com/docs/guides/platform/backups
