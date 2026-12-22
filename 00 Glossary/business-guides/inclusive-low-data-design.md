# Inclusive, low-data design

Use when: designing or reviewing a site, app, form, email or message flow for people with little data, cheap phones, weak signal, power cuts, low reading confidence or a home language other than English.

Not for: a full accessibility audit, or legal translation. Use a WCAG audit skill and a qualified translator for those.

Checked: 2026-12-22

## Why it matters

| Fact | Figure | Source |
|---|---|---|
| South African households with internet from any place, 2024 | 82.1% | [ICASA ICT report, 31 March 2026](https://www.icasa.org.za/uploads/files/The-State-of-the-ICT-Sector-Report-of-South-Africa-31-March-2026.pdf) |
| Households with internet at home, 2024 | 17.4% | Same report |
| Population covered by 4G / 5G, 2025 | 99.5% / 58.0% | Same report |
| 2GB mobile data basket, 2024 | R152 a month | Same report |
| Mobile internet users in Sub-Saharan Africa still on 3G smartphones or feature phones | 50% | [GSMA 2026](https://www.gsma.com/somic/wp-content/uploads/2026/09/The-State-of-Mobile-Internet-Connectivity-2026.pdf) |
| Cheapest internet phone, as share of monthly income for the poorest 20% in Sub-Saharan Africa | 76% | Same report |
| Median mobile home page, July 2025 | About 2.6 MB, with 632 KB of JavaScript | [HTTP Archive Web Almanac 2025](https://almanac.httparchive.org/en/2025/page-weight) |

What this means: most people can get a signal, but they pay per megabyte and use old phones. Coverage is not the main problem. Cost, device and skill are.

Rough cost: R152 for 2GB is about 7.6 cents per MB, so one 2.6 MB page costs about 20 cents. This is our arithmetic. Small daily bundles usually cost more per MB, so treat it as a low estimate.

## Load-shedding status

- On 14 December 2026 Eskom had gone more than 18 months without load-shedding ([SAnews](https://www.sanews.gov.za/node/86345)).
- Load reduction, which is planned cuts in overloaded areas, was down 94% but not gone (same source).
- Still design for power cuts. Local faults, cable theft and flat batteries have the same effect. Do not write copy that says load-shedding is happening now without checking [Eskom](https://www.eskom.co.za/power-system-status/).

## Steps

1. Find the real worst case: the oldest phone, slowest network and smallest bundle your customers use. Use analytics, then ask five customers.
2. Set the budgets below before design starts.
3. Design the text-only version of the main task first. Add images after.
4. Make every step survive a lost connection.
5. Write in plain language. Then translate the steps that cost people money or time.
6. Test with the method below. Block release on a failed "must" target.
7. Check the numbers each month. Pages grow back.

## Targets

"Standard" means a published rule. "House" means our starting budget, which you can change with evidence.

| Area | Target | Type |
|---|---|---|
| First page load, total transfer | 500 KB or less | House, must |
| JavaScript, compressed | 150 KB or less | House, must |
| Main task from landing to done | 1.5 MB or less | House, must |
| Largest image on first screen | 80 KB or less | House |
| Web fonts | 0 to 1 file, 40 KB or less | House |
| Auto-play video or audio | None on mobile data | House, must |
| Largest Contentful Paint | 2.5 s or less for 75% of visits | Standard: [web.dev](https://web.dev/articles/vitals) |
| Interaction to Next Paint | 200 ms or less for 75% of visits | Standard: same page |
| Android app start | Loads, or shows progress, within 2 s | Standard: [Android core quality](https://developer.android.com/docs/quality-guidelines/core-app-quality) |
| Touch target, Android | 48 dp or more | Standard: same page |
| Touch target, web | 24 by 24 CSS px at least; aim for 44 | Standard for 24 (smaller is allowed if well spaced): [WCAG 2.5.8](https://www.w3.org/TR/WCAG22/#target-size-minimum) |
| Install size of an app | 30 MB or less, or offer a web version | House |
| Work kept after signal loss | 100% of typed fields | House, must |

Why 500 KB: at the 1.6 Mbps used by Lighthouse mobile tests ([Lighthouse](https://github.com/GoogleChrome/lighthouse/blob/main/docs/throttling.md)), 500 KB needs about 2.5 seconds for transfer alone.

## Low data

| Do | Avoid |
|---|---|
| Send text and prices as HTML first | A blank page until scripts run |
| Modern image formats, sized for the screen, loaded when near view | One large image for every phone |
| Show video as a still image with length and size: "Play, 1 min, 4 MB" | Auto-play and background video |
| Cache files that rarely change | Downloading the same logo on each page |
| Offer SMS, WhatsApp or a call for the main task | App-only service |
| State the size of every PDF. Offer a web page too | Forms that exist only as PDF |

The browser `Save-Data` signal is experimental and missing in some major browsers ([MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Save-Data)). Use it as a bonus. Make the default page light.

## Patchy networks and power cuts

1. Save the form on the phone after each field. Tell the user it is saved. Do not store card data or full ID numbers this way.
2. Give each submit a unique key, so a retry cannot order or pay twice.
3. Show one of four clear states: saved on phone, sending, sent, failed. Never show "sent" before the server confirms.
4. Retry with growing gaps. Always offer a "Try again" button.
5. After payment, send the reference by SMS or WhatsApp as well as on screen.
6. If a session must time out, warn first and allow more time ([WCAG 2.2.1](https://www.w3.org/TR/WCAG22/#timing-adjustable)).
7. Keep one-time PINs valid long enough for a late SMS. Let the user go back without losing data.
8. Support dark mode and avoid heavy animation. Batteries matter during a power cut.

## Cheap phones

- Test at 360 px wide, with 2 to 3 GB of memory and an Android version that is several years old.
- Keep long lists short: 20 items, then "Show more".
- Do not need a camera, fingerprint, GPS or app install for the main task.
- Assume the phone is shared. Offer sign-out, hide balances, and keep private details out of notifications.

## Plain language

South Africa's Consumer Protection Act, section 22, requires legally required notices and documents in plain language when no form is prescribed ([Act 68 of 2008](https://www.gov.za/sites/default/files/32186_467.pdf)). The test looks at whether an ordinary consumer of that group, with average literacy, can understand it.

1. Put the action first: "Pay R250 by Friday."
2. Average 15 words a sentence. One idea each. (House target.)
3. Use the word customers use. Explain any needed legal term once.
4. Use numerals, full dates (22 December 2026) and total prices with VAT.
5. Say what went wrong and what to do next. No error codes alone.
6. Aim for text a person with 7 to 9 years of school can read. [WCAG 3.1.5](https://www.w3.org/WAI/WCAG21/Understanding/reading-level) sets this level (AAA) and asks for a simpler version when text is harder.

English readability scores do not work for isiZulu, isiXhosa and other languages that join words. Test understanding with people instead.

## Local languages

Language spoken most often at home, Census 2022 ([Stats SA, table 2.8](https://www.gov.za/sites/default/files/P03014_Census_2022_Statistical_Release.pdf)):

| Language | % | Language | % |
|---|---|---|---|
| isiZulu | 24.4 | Sesotho | 7.8 |
| isiXhosa | 16.3 | Xitsonga | 4.7 |
| Afrikaans | 10.6 | siSwati | 2.8 |
| Sepedi | 10.0 | Tshivenda | 2.5 |
| English | 8.7 | isiNdebele | 1.7 |
| Setswana | 8.3 | Sign language | 0.02 |

South African Sign Language became the 12th official language in July 2023 (same release). Home language is not the same as preferred reading language. Ask customers which they want to read.

Rules:
1. Choose languages by customer area, not the national table.
2. Translate in this order: price and payment, safety, delivery and returns, errors, support, then marketing.
3. Use a human translator, then a second native speaker. Machine drafts are fine only as a draft.
4. Show language names in their own language. No flags. Remember the choice.
5. Allow 40% more space for translated text. (House allowance.) Do not cut words off.
6. Set the page language in code ([WCAG 3.1.1](https://www.w3.org/TR/WCAG22/#language-of-page)) and mark parts in another language ([3.1.2](https://www.w3.org/TR/WCAG22/#language-of-parts)).
7. For Arabic, test the full right-to-left layout.
8. Do not offer a language in the menu if support cannot answer in it. Say so clearly instead.

## WCAG 2.2 checks that matter most here

| Check | Level | Link |
|---|---|---|
| Text contrast 4.5:1 (3:1 for large text). Helps in sunlight and on dim screens | AA | [1.4.3](https://www.w3.org/TR/WCAG22/#contrast-minimum) |
| Text grows to 200% with nothing lost | AA | [1.4.4](https://www.w3.org/TR/WCAG22/#resize-text) |
| No sideways scroll at 320 px | AA | [1.4.10](https://www.w3.org/TR/WCAG22/#reflow) |
| Do not ask for the same information twice | A | [3.3.7](https://www.w3.org/TR/WCAG22/#redundant-entry) |
| Sign-in without a memory test. Allow paste and password managers | AA | [3.3.8](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum) |

## Test method

1. Choose the 3 tasks that matter most, such as find price, order, get help.
2. Lab run: Lighthouse mobile, 3 runs, use the middle result. Record total KB, script KB and LCP.
3. Real phone run: a low-cost Android phone on mobile data, cache cleared. Read the data used from the phone's own settings before and after.
4. Break it on purpose:
   - turn on airplane mode while typing, then return;
   - turn it on just after pressing Pay, then retry;
   - close the browser halfway;
   - block all scripts, images and fonts, one at a time.
5. People run: 5 people per main language. Include one older person, one person with a disability and one first-time user. Pay for their time and data. Ask them to say the meaning back in their own words.
6. Pass marks (house): 4 of 5 finish without help, 4 of 5 explain the price and next step correctly, no duplicate orders, no lost data.
7. Log phone, network, language, KB used, time, result and fix. Never log real card or ID details.

## Worked example (invented numbers)

An order page weighs 3.1 MB and loses the form when signal drops.

| Change | Before | After |
|---|---|---|
| Hero video replaced by one 60 KB image | 1 900 KB | 60 KB |
| Chat and tracking scripts load on request | 610 KB | 130 KB |
| Two of three fonts removed | 240 KB | 40 KB |
| Product images resized, loaded late | 350 KB | 150 KB |
| Total first load | 3 100 KB | 380 KB |
| Form after signal loss | Lost | Kept |

Result: passes the 500 KB budget. At 7.6 cents per MB a visit drops from about 24 cents to 3 cents. Next, test isiZulu payment and error text with 5 people.

## Sources

Read on 2026-12-22. Dates: ICASA 31 March 2026 (telecom data to September 2025, household data for 2024); GSMA September 2026 (2025 data); Web Almanac July 2025 crawl (its text gives both 2,362 KB and 2.6 MB for mobile; the chart shows 2,559 KB); Census 2022 release P0301.4; WCAG 2.2, W3C Recommendation of 12 December 2024; SAnews 14 December 2026. Links are inline above. The WCAG 3.1.5 text was read in the W3C source repository, because the page blocks scripts.
