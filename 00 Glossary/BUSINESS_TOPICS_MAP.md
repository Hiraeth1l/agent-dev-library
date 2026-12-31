# Business topics: start here

20 business questions and the library items that answer them best. Paths are relative to the library root. They are listed in reading order: stop when your question is answered.

How to use it:
1. Find the row. Open the first item only, then the next if you still need it.
2. `G/...` items are our own short guides: steps, tables, a source link for each law, date and limit. Start with them when a row has one.
3. Each guide has a `Checked:` date. Laws, prices and limits change: open the linked source again before relying on one, always if the date is over 90 days old.
4. `Unconfirmed:` in a guide means no primary source was found or could be opened. Never state it as fact.
5. "Still missing" is what the library does not cover: research it live and say so.

Map checked 2026-12-22.

Short names used below:
- `G` = `00 Glossary/business-guides`
- `MS` = `10 Marketing & Growth/AI Skills/coreyhaines31 - marketingskills/skills`
- `KW` = `10 Marketing & Growth/AI Skills/anthropics - knowledge-work-plugins`
- `ADS` = `10 Marketing & Growth/AI Skills/AgriciDaniel - claude-ads/plugins/paid-ads/skills`
- `CS` = `01 AI Skills & Agents/alirezarezvani - claude-skills`
- `AA` = `01 AI Skills & Agents/msitarzewski - agency-agents`
- `ECC` = `01 AI Skills & Agents/affaan-m - everything-claude-code/skills`
- `CT` = `01 AI Skills & Agents/davila7 - claude-code-templates/cli-tool/components/skills`
- `AO` = `01 AI Skills & Agents/addyosmani - agent-skills/skills`
- `WA` = `01 AI Skills & Agents/wshobson - agents/plugins`
- `OV` = `01 AI Skills & Agents/Official Vendors`
- `LAW` = `09 Popular Stacks/Security & Compliance`
- `CP` = `10 Marketing & Growth/Growth Tools/pymc-labs - CausalPy/causalpy/skills`

| # | Question | Read, in order | Still missing |
|---|---|---|---|
| 1 | Revenue opportunities: new ways to make money | `G/revenue-opportunities.md` (find, score and cheaply test income ideas)<br>`KW/product-management/skills/product-brainstorming` (ideas)<br>`AA/specialized/business-strategist.md` (revenue model, unit economics)<br>`CS/product-team/skills/product-discovery` (cheap tests) | - |
| 2 | Customer psychology: hesitation, motivation, trust | `MS/customer-research` (real evidence first)<br>`MS/marketing-psychology`<br>`MS/offers` | - |
| 3 | Pricing: underpricing, packages, bundles, subscriptions | `G/pricing-and-bundles.md` (underpriced items, margin maths, bundles, repeat plans)<br>`AA/specialized/specialized-pricing-analyst.md` (shops and physical products)<br>`MS/pricing`<br>`CS/commercial/skills/pricing-strategist` (both SaaS-leaning) | - |
| 4 | Retention: why customers leave, repeat business | `G/repeat-business-and-loyalty.md` (customer scoring with SQL, reorder timing, loyalty costs)<br>`KW/small-business/skills/reactivate` (shops and services)<br>`MS/sms/references/sequence-templates.md` (reorder and win-back timing only; do not use its review-for-discount text)<br>`MS/churn-prevention` (subscriptions) | - |
| 5 | Market gaps: needs competitors miss | `MS/customer-research`<br>`CS/product-team/skills/competitive-teardown`<br>`WA/startup-business-analyst/skills/competitive-landscape` | - |
| 6 | Business automation: repetitive work | `CS/business-operations/skills/process-mapper` (map)<br>`AA/testing/testing-workflow-optimizer.md` (cost and payback; replace its example percentages with real figures)<br>`AA/specialized/automation-governance-architect.md` (should it be automated)<br>`ECC/automation-audit-ops` (automations you already have) | - |
| 7 | Technical debt | `CS/engineering/skills/tech-debt-tracker`<br>`CT/development/technical-debt-auditor`<br>`04 Reference Lists/endoflife-date - endoflife.date/products` (support end dates) | - |
| 8 | Build versus replace: fix, replace or remove | `G/keep-fix-replace-remove.md` (scorecard for one feature)<br>`AO/deprecation-and-migration`<br>`CS/c-level-advisor/skills/cto-advisor` (build or buy, 3-year cost)<br>`01 AI Skills & Agents/anthropics - claude-plugins-official/plugins/code-modernization/commands/modernize-assess.md` (whole systems; read only, the plugin has hooks that send usage counts) | - |
| 9 | Disaster recovery | `G/managed-stack-recovery.md` (what Supabase, Vercel, Cloudflare and GitHub back up, restore drill)<br>`CT/development/it-operations/reference/backup-recovery.md`<br>`AA/engineering/engineering-database-reliability-engineer.md` (restore tests)<br>`WA/incident-response/skills/incident-runbook-templates` | Other providers: check the vendor docs |
| 10 | Accessibility and inclusivity | `G/inclusive-low-data-design.md` (low data, cheap phones, plain and local language)<br>`AO/accessibility-engineering`<br>`WA/ui-design/skills/accessibility-compliance`<br>`ECC/flutter-dart-code-review` (section 7, Flutter) | - |
| 11 | Legal and regulatory readiness | `G/uk-eu-consumer-law.md` (selling online to UK and EU consumers)<br>`LAW/VenusOne-Lee - popia-compliance` (South Africa: POPIA, ECTA, CPA)<br>`LAW/anthropics - claude-for-legal/product-legal/skills/launch-review` and `marketing-claims-review` (method only, US defaults)<br>`CS/ra-qm-team/skills/gdpr-dsgvo-expert` (GDPR)<br>`MS/prospecting/references/compliance.md` (outreach rules, UK PECR) | National rules in each EU country; other regions; VAT and customs beyond the UK pointer in the guide. None of this is legal advice |
| 12 | Brand reputation: reviews, sentiment, complaints | `G/reputation-sources.md` (where to look by region, sampling, reply rules; its access and storage rules override the items below)<br>`KW/small-business/skills/review-reputation`<br>`MS/social/references/listening.md`<br>`MS/customer-research` | Always-on monitoring |
| 13 | Ad efficiency: wasted spend | `ADS/ads-audit`<br>`ADS/ads-budget`<br>`ADS/ads-math`<br>`OV/google - skills/skills/ads/google-ads-api-account-diagnostics` | Needs account access or exports |
| 14 | AI opportunities: where AI really pays | `CS/business-operations/skills/process-mapper` (map)<br>`01 AI Skills & Agents/anthropics - financial-services/plugins/vertical-plugins/private-equity/skills/ai-readiness` (rank)<br>`CS/c-level-advisor/skills/chief-ai-officer-advisor` (cost) | - |
| 15 | International expansion | `G/africa-middle-east-expansion.md` (from South Africa to nearby markets and the Gulf)<br>UK and EU consumer law: see topic 11<br>`CS/c-level-advisor/skills/intl-expansion`<br>`ECC/customs-trade-compliance` (duties, Incoterms)<br>`10 Marketing & Growth/AI Skills/AgriciDaniel - claude-seo/skills/seo-hreflang`<br>`CS/engineering/skills/i18n-localization` | Markets outside the guide; items it marks Unconfirmed |
| 16 | App store optimisation | `MS/aso`<br>`CS/marketing-skill/skills/app-store-optimization` (second opinion)<br>`OV/expo - skills/plugins/expo/skills/eas-app-stores` (publishing) | Search volumes need a paid tool |
| 17 | Business continuity: single suppliers, platforms, people | `G/business-continuity-plan.md` (fill-in plan template)<br>`KW/operations/skills/risk-assessment`<br>`KW/operations/skills/vendor-review`<br>`CS/business-operations/skills/knowledge-ops` (less reliance on one person)<br>`CT/development/it-operations/reference/backup-recovery.md` | - |
| 18 | Data intelligence: missing or wrong numbers | `OV/openai - plugins/plugins/data-analytics/skills/design-kpis`, `analyze-data-quality` and `metric-diagnostics`<br>`ECC/metric-reconciliation`<br>`MS/analytics` | - |
| 19 | Trends and opportunities | `G/trend-watch.md` (dated watch list format)<br>`01 AI Skills & Agents/mvanhorn - last30days-skill/skills/last30days` (has 2 agent hook files: read them before installing)<br>`OV/firecrawl - skills/skills/alexandria/creator-outlier-research`<br>`OV/firecrawl - skills/skills/alexandria/trend-jacking-content-brief` (both need Firecrawl) | - |
| 20 | Did past improvements work | `CP/choosing-causalpy-methods`, `running-causalpy-experiments` and `running-placebo-analysis` (changed for everyone, no control group; needs Python and dated history from before the change)<br>`MS/ab-testing` (only some people got the change)<br>`CS/c-level-agents/skills/post-mortem` (lessons)<br>`MS/attribution/references/measurement-paradigms.md` and `MS/ai-seo/references/ai-attribution.md` (ad and AI search channels only) | - |

## Also
- Sending marketing messages (South Africa, UK): `G/direct-marketing-law.md`
- Public-domain accident reports and footage: `G/accident-footage-sources.md`
- South African payment providers: `G/payment-docs-south-africa.md`
- Key scanning, workflow checks, app tests, Windows publishing: `G/dev-tools-added-2026-12.md`
